#!/usr/bin/env bash
#
# run_all.sh — the whole thesis pipeline, in dependency order, unattended.
#
# Launch it, walk away, come back to outputs/training/runs/<timestamp>/ and a summary table.
# Every stage is RESUMABLE: the underlying scripts skip work whose output
# already exists, and each stage drops a .done marker, so re-running after a
# crash (or a laptop lid) picks up where it stopped rather than starting over.
#
#   bash experiments/run_all.sh                  # everything, in order
#   bash experiments/run_all.sh --jobs 4         # 4 training runs at a time
#   bash experiments/run_all.sh --stages triage,train-main
#   bash experiments/run_all.sh --from eval      # skip ahead (re-uses checkpoints)
#   bash experiments/run_all.sh --list           # show stages + time estimates
#   bash experiments/run_all.sh --dry-run        # print commands, run nothing
#   bash experiments/run_all.sh --cpu            # hide the GPU from every job (see below)
#
# A stage that FAILS is recorded and the run continues — one bad cell must not
# cost you the night.
#
# ── Measured cost per dataset (this machine, Louvain, node-scaled horizon) ───
#
#   dataset      N       E   horizon   s/ep   8000 eps   RSS
#   words      112     426     17.6    0.02      3 min   1.4 GB
#   polb       105     440     16.4    0.04      6 min   1.4 GB
#   celegans   297    2147     32.2    0.06      8 min   1.4 GB
#   football   115     608     21.1    0.07      9 min   1.4 GB
#   vote       889    2913     16.4    0.08     10 min   1.4 GB
#   p2p       6299   20775     17.2    0.27     36 min   2.2 GB
#   ca-grqc   4158   13421     19.7    0.51     69 min   2.2 GB
#   email      986   16049     60.5    0.63     84 min   1.8 GB
#   polblogs  1222   16716     50.5    1.09      2.4 h   2.2 GB
#   fb-ego    4039   88229     74.6   17.80     39.6 h   9.2 GB   <- NOT trainable
#
# Cost tracks E x horizon, not N: polblogs is 1222 nodes and costs 14x vote.
# fb-ego is excluded from every training stage on the measured numbers -- 40 h
# for one seed, and 9.2 GB RSS on a 15 GB machine. It is an EVALUATION target
# (zero-shot transfer), which is what it is there for.
#
# ── On parallelism ───────────────────────────────────────────────────────────
# The bottleneck is COMMUNITY DETECTION: CPU, single-threaded per process, so
# several trainings at once is a near-linear win up to the core count.
# The binding ceiling on this machine is RAM, not VRAM or cores: ~6 GB free,
# and a run holds 1.4 GB (small graphs) to 2.2 GB (email/polblogs/p2p). So
# --jobs 3 is the safe default, --jobs 4 is fine for the small-graph stages,
# and anything above that will swap. (VRAM is the looser constraint: ~1.2 GB
# per vote-scale run out of 8.5 GB, and the PPO update halves its minibatch
# and retries rather than dying if it runs out anyway.)
#
# GPU HANG, 2026-10-02: four concurrent ROCm training jobs (the A2C iteration
# runs, one tiny GPU update per episode) hung the RX 7600 after ~5 minutes and
# rebooted the machine. `--cpu` exports HIP_VISIBLE_DEVICES="" for every job,
# with OMP_NUM_THREADS=2 so --jobs 5 fits in 12 threads; runs are ~1.7x slower
# per episode and nothing else changes (torch falls back to the CPU device).
# The train-iterations stage always runs this way, whatever the flag says.
#
set -u -o pipefail

# Node/edge ids are ints (hash(n) == n in CPython, unaffected by hash
# randomization), so this is low-probability insurance rather than a known
# bug fix — but it's free, and it rules out one class of "why didn't this
# reproduce" if any code ever iterates a set/dict keyed by strings in a way
# that reaches a random-choice call.
export PYTHONHASHSEED=0

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 1
PY="$HOME/miniconda3/envs/rocm_env/bin/python"

JOBS=3
DRY=0
STAGES=""
FROM=""
RUN_DIR="outputs/training/runs/$(date +%Y%m%d_%H%M%S)"

# `train-capacity` is NOT in the default order since 2026-10-01: the appendix it fed
# (sec:ap-netsize) was removed from the thesis. It can still be run by name.
ALL_STAGES=(pilot triage train-main train-iterations train-generalist train-transfer
            train-objectives train-reward train-features train-encoders train-budget-demo
            train-overlapping train-fb75 eval heldout-detectors external published
            partial-info cost heuristics reports)

declare -A STAGE_DESC=(
  [pilot]="THROWAWAY end-to-end slice: one of every artifact, to eyeball        (~20 min)"
  [triage]="diagnose (zero-edit success rates) + budget feasibility table        (~40 min)"
  [train-main]="vote x 8 seeds + 2 replication graphs x {single,gated,remfirst} (~4 h)"
  [train-generalist]="GENERALIST: one policy over graphs x detectors, 2 seeds  <- headline (~8 h)"
  [train-transfer]="small + medium real graphs for the matched-pair story         (~2.5 h)"
  [train-objectives]="reward-objective ablation: sr / budget / f1 / side_effects  (~40 min)"
  [train-iterations]="sec:abl-iteraciones: single-agent / dual-agent rebuilt, CPU-only (~9 h)"
  [train-reward]="fig:reward-comparison: fixed-reward grid (44 runs) + polblogs screen (~6 h)"
  [train-capacity]="OPTIONAL, not in the thesis: encoder x layers x hidden sweep (~1.5 h)"
  [train-features]="feature ablations: added community features + each base one dropped (~3 h)"
  [train-encoders]="sec:abl-encoder: GATv2 vs GAT vs GCN, polblogs (4 seeds) + vote (6)   (~9 h)"
  [train-budget-demo]="5.3b: budget-trained vs unbounded-trained, same graph      (~2.5 h)"
  [train-overlapping]="app:overlapping: DEMON, one-membership and total problems (~1 h)"
  [train-fb75]="sec:res-fb75-home: in-domain fb-75/Louvain specialist, 1 seed, GPU (~12 h)"
  [heldout-detectors]="Infomap + leading eigenvector, never trained on: generalist vs specialists (~4 h CPU)"
  [eval]="test.py over checkpoints x datasets x algs, unbounded AND budgeted      (~2-3 h)"
  [external]="Original DRL / nabla-CMH baselines on OUR protocol, same seed       (~2 h)"
  [published]="replay the AUTHORS' OWN published episodes with our agent          (~1.5 h)"
  [partial-info]="sec:partial-info + the r-agreeing-runs stopping study         (~30 min)"
  [cost]="per-node c(u) + covariates: the whole SR-vs-budget curve from one run   (~1-2 h)"
  [heuristics]="goal-check + top-K + cost-schedule fidelity studies               (~1 h)"
  [reports]="every analysis/ table and figure                                     (~10 min)"
)

usage() { grep '^#' "$0" | sed 's/^# \{0,1\}//' | head -30; }

while [[ $# -gt 0 ]]; do
  case "$1" in
    --jobs)    JOBS="$2"; shift 2 ;;
    --stages)  STAGES="$2"; shift 2 ;;
    --from)    FROM="$2"; shift 2 ;;
    --run-dir) RUN_DIR="$2"; shift 2 ;;
    --dry-run) DRY=1; shift ;;
    --cpu)     export HIP_VISIBLE_DEVICES="" CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=2 MKL_NUM_THREADS=2; shift ;;
    --clean-pilot)
      # The pilot is deliberately throwaway; this removes every trace of it so
      # the real grid starts from nothing. Seed 90 is reserved for it.
      find outputs/training/gated_ppo outputs/evaluation/gated -path '*seed_90*' -prune -print -exec rm -rf {} + 2>/dev/null
      rm -rf outputs/evaluation/gated/*seed_90* outputs/analysis/pilot 2>/dev/null
      echo "pilot artifacts removed."; exit 0 ;;
    --list)    for s in "${ALL_STAGES[@]}"; do printf '  %-18s %s\n' "$s" "${STAGE_DESC[$s]}"; done; exit 0 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac
done

# A leftover smoke-test checkpoint is a silent trap: every training script
# resumes by SKIPPING runs whose training_results.json already exists, so a
# 500-episode throwaway at the same path would be mistaken for a finished run
# and never trained properly. Refuse to start until it is dealt with.
if [[ $DRY -eq 0 && -d outputs/training/gated_ppo ]]; then
  stale=$(find outputs/training/gated_ppo -name training_results.json -not -path '*seed_90*' 2>/dev/null | while read -r f; do
    n=$($PY -c "import json,sys;print(json.load(open(sys.argv[1]))['config']['total_episodes'])" "$f" 2>/dev/null || echo 0)
    [[ "$n" -lt 1000 ]] && echo "  $f  (only $n episodes)"
  done)
  if [[ -n "$stale" ]]; then
    echo "Refusing to start: short runs already on disk would be SKIPPED by --resume:"
    echo "$stale"
    echo
    echo "Delete them (rm -rf the seed dirs) or pass --no-resume to the train scripts."
    exit 3
  fi
fi

mkdir -p "$RUN_DIR"
SUMMARY="$RUN_DIR/summary.tsv"
: > "$SUMMARY"

# ── stage selection ──────────────────────────────────────────────────────────
selected=()
if [[ -n "$STAGES" ]]; then
  IFS=',' read -ra selected <<< "$STAGES"
else
  started=0
  for s in "${ALL_STAGES[@]}"; do
    [[ -z "$FROM" || "$s" == "$FROM" ]] && started=1
    [[ $started -eq 1 ]] && selected+=("$s")
  done
fi

# ── helpers ──────────────────────────────────────────────────────────────────
log()  { printf '\n\033[1m=== %s\033[0m  (%s)\n' "$*" "$(date +%H:%M:%S)"; }
note() { printf '    %s\n' "$*"; }

# run <label> <command...>   — logged, timed, never fatal
run() {
  local label="$1"; shift
  local logf="$RUN_DIR/${label}.log"
  if [[ $DRY -eq 1 ]]; then echo "    [dry] $*"; return 0; fi
  local t0; t0=$(date +%s)
  note "-> $label"
  if "$@" >>"$logf" 2>&1; then
    local dt=$(( $(date +%s) - t0 ))
    printf '%s\tok\t%ss\n' "$label" "$dt" >> "$SUMMARY"
    note "   ok (${dt}s)  $logf"
  else
    local dt=$(( $(date +%s) - t0 ))
    printf '%s\tFAILED\t%ss\n' "$label" "$dt" >> "$SUMMARY"
    note "   FAILED (${dt}s) -- see $logf"
  fi
}

# bg <label> <command...>    — same, but into the job pool
bg() {
  while [[ $(jobs -rp | wc -l) -ge $JOBS ]]; do wait -n 2>/dev/null || sleep 2; done
  run "$@" &
}
drain() { wait; }

done_marker() { echo "$RUN_DIR/.done_$1"; }
is_done()     { [[ -f "$(done_marker "$1")" ]]; }
mark_done()   { [[ $DRY -eq 0 ]] && touch "$(done_marker "$1")"; }

# ── stages ───────────────────────────────────────────────────────────────────

stage_pilot() {
  # A THROWAWAY vertical slice, not a result. It exists to answer one question
  # before the overnight grid is launched: does every link in the chain still
  # produce the artifact the next link expects, and does the SHAPE of the output
  # look right? Train -> test (unbounded + budgeted) -> per-node cost -> side
  # effects -> every report table, on the headline cell only, at ~1/5 of the
  # real episode count and 1/3 of the eval episodes.
  #
  # Seed 90 is RESERVED for the pilot: the real grid uses seeds 0/1/2, the
  # stale-checkpoint guard skips seed_90, and `--clean-pilot` deletes it. Its
  # numbers are UNDERTRAINED BY CONSTRUCTION -- read the shape, never the value.
  local S=90
  bg "pilot_train_single" $PY experiments/train.py --datasets vote --algs greedy \
    --seeds $S --archs single --episodes "$PILOT_EPISODES"
  bg "pilot_train_gated"  $PY experiments/train.py --datasets vote --algs greedy \
    --seeds $S --archs gated-dual --episodes "$PILOT_EPISODES"
  bg "pilot_train_forced" $PY experiments/train.py --datasets vote --algs greedy \
    --seeds $S --archs dual-forced --episodes "$PILOT_EPISODES"
  drain

  local models=(); local m
  for m in outputs/training/gated_ppo/vote/greedy/seed_${S}*/best.pth; do [[ -f "$m" ]] && models+=("$m"); done
  if [[ ${#models[@]} -eq 0 ]]; then
    [[ $DRY -eq 1 ]] && models=("<checkpoints>") || {
      note "pilot training produced no checkpoint -- stopping here, nothing downstream can run"
      return 1
    }
  fi

  # Unbounded (-> HE, per-step goal checks) and budgeted (-> SR) are DIFFERENT
  # regimes and the pilot runs both, because mixing them in one table is the
  # single easiest mistake to make later.
  run "pilot_test_unbounded" $PY experiments/test.py --models "${models[@]}" \
    --betas none --goal-check 1 --random-baseline --trivial-baseline \
    --eval-steps "$PILOT_EVAL_STEPS"
  run "pilot_test_budgeted" $PY experiments/test.py --models "${models[@]}" \
    --betas 1.0 --random-baseline --trivial-baseline --eval-steps "$PILOT_EVAL_STEPS"
  # One cross-dataset cell: the transfer path has its own failure modes (feature
  # scaling, a differently-sized graph) and they should surface here, not at 3am.
  run "pilot_test_transfer" $PY experiments/test.py --models "${models[0]}" \
    --datasets words --algs greedy --betas none --goal-check 1 \
    --random-baseline --eval-steps "$PILOT_EVAL_STEPS"

  run "pilot_cost" $PY experiments/cost_to_hide.py --models "${models[0]}" \
    --random-baseline --trivial-baseline --max-nodes "$PILOT_COST_NODES"
  run "pilot_side_effects" $PY experiments/side_effects.py --models "${models[0]}" \
    --eval-steps "$PILOT_EVAL_STEPS"

  # The two newest artifact types get a pilot slice too, for the same reason
  # everything else does: a broken link should surface here, not at 3 am.
  run "pilot_partial_info" $PY experiments/partial_info.py \
    --models "${models[0]}" --datasets vote --algs greedy --max-nodes 40
  run "pilot_published" $PY experiments/published_replay.py \
    --models "${models[0]}" --datasets kar --betas 1.0

  run "pilot_training_report" $PY analysis/reports/training_report.py --include-pilot
  run "pilot_testing_report"  $PY analysis/reports/testing_report.py --include-pilot
  run "pilot_hardness_report" $PY analysis/reports/hardness_report.py
}

stage_triage() {
  # Decide WHERE to train before spending hours training there. The rule:
  # if the one-step oracle's headroom is no better than the random floor, the
  # cell is unlearnable and the answer is to change the cell, not the model.
  # --beta none: the cell must be judged in the regime the agents actually train
  # in. The default beta=1 judges on SR, which saturates unbounded, so it
  # condemns cells that are perfectly learnable on cost (vote/louvain: SR
  # headroom +0.02, but a trained agent gets +0.105 of HE lift over the floor).
  for ds in vote words polb celegans; do
    for alg in louvain greedy; do
      bg "triage_${ds}_${alg}" $PY experiments/diagnose.py --dataset "$ds" \
        --alg "$alg" --beta none
      bg "triage_budgeted_${ds}_${alg}" $PY experiments/diagnose.py --dataset "$ds" \
        --alg "$alg" --beta 1.0
    done
  done
  drain
  # diagnose reports a "spurious success" rate: how often the DETECTOR alone
  # declares the target hidden with zero edits. Where that is high the cell is
  # ill-posed and no agent result from it means anything (measured:
  # words/louvain 0.64). sec:protocolo quotes those rates.
  # (The two hard_regime.py lines that used to follow were dropped 2026-10-02: no
  # claim in the thesis reads their output. Run the script by hand if needed.)
  #
  # --repeats 40, not 10: tab:budget-unreachable was generated at 40 (R20) because
  # football's beta=1 cell jitters between 0.0 % and 1.0 % at 10 Louvain draws, and
  # the prose quotes that cell. This also (re)writes tables/budget_unreachable.tex.
  run "budget_feasibility" $PY analysis/diagnostics/budget_feasibility.py --repeats 40
  # tab:datasets and tab:datasets-full, on the graphs as the experiments load them
  # (largest component); 20 Louvain runs per graph for Q. Needs amz.gml.
  run "dataset_tables" $PY analysis/tables/dataset_tables.py
}

stage_train_main() {
  # 3.A + 3.B in one grid: the gate ablation (free vs forced order) and the
  # Single-vs-Dual comparison share every other setting, so one resumable grid
  # covers both and the comparison isolates the architecture.
  #
  # SEEDS=8, not 3, and that is a measurement not a preference. At three seeds
  # the paired architecture deltas were gated-single +0.013 +/- 0.020 HE and
  # gated-remfirst +0.019 +/- 0.020 -- an effect SMALLER THAN THE SEED NOISE, so
  # three seeds cannot tell "the gate helps a little" from "the gate does
  # nothing". Since this comparison is a thesis highlight, it gets the seeds it
  # needs to be decidable in either direction; ~20 min a run makes that cheap.
  #
  # ARCHITECTURE, since 2026-09-08: `single` -- ONE actor, ONE critic, no mode
  # gate -- is the DEFAULT and is what every headline number in the thesis is
  # measured with, so it lands in the untagged run dir (seed_N). The two-head
  # variant is the ABLATION and carries the `_gated` tag; the forced-order
  # variant is `_remfirst` and has to be built on the gated network (`single`
  # has no gate to force, and the trainer rejects that combination).
  #
  # Two invocations rather than one grid, because `--archs single --mode-orders
  # remove_first` is exactly the rejected combination and itertools.product
  # would generate it.
  for seed in $MAIN_SEEDS; do
    for alg in louvain greedy; do
      bg "main_vote_${alg}_s${seed}" $PY experiments/train.py \
        --datasets vote --algs "$alg" --seeds "$seed" \
        --archs single gated-dual --episodes "$EPISODES"
      bg "main_vote_${alg}_remfirst_s${seed}" $PY experiments/train.py \
        --datasets vote --algs "$alg" --seeds "$seed" \
        --archs dual-forced --episodes "$EPISODES"
    done
  done
  drain

  # Replicate the gate/architecture result on two small deterministic cells.
  # These 18 runs are part of the 22-cell paired ablation reported in the thesis;
  # omitting them would silently turn the replication claim into a vote-only one.
  for ds in polb football; do
    for seed in 0 1 2; do
      bg "main_${ds}_greedy_s${seed}" $PY experiments/train.py \
        --datasets "$ds" --algs greedy --seeds "$seed" \
        --archs single gated-dual --episodes "$EPISODES"
      bg "main_${ds}_greedy_remfirst_s${seed}" $PY experiments/train.py \
        --datasets "$ds" --algs greedy --seeds "$seed" \
        --archs dual-forced --episodes "$EPISODES"
    done
  done
  drain
}

stage_train_iterations() {
  # sec:abl-iteraciones: the two EARLIER iterations of the agent, rebuilt inside
  # the current code (INTERNAL_DOCS §38): A2C with one update per episode, the
  # flat -0.05 step cost and the max-degree features; dual-agent is the gated
  # two-head net. Same 22 cells and seeds as train-main, so iteration_report.py
  # pairs them seed by seed with the untagged final-agent runs (tags itsingle /
  # itdual). ALWAYS CPU-only, whatever --cpu says: this is the grid that hung the
  # GPU. ~65 min a vote run at 5 parallel jobs.
  local cpu=(env HIP_VISIBLE_DEVICES= CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2 MKL_NUM_THREADS=2)
  local seed alg ds
  for seed in $MAIN_SEEDS; do
    for alg in greedy louvain; do
      bg "iter_vote_${alg}_s${seed}" "${cpu[@]}" $PY experiments/train.py \
        --datasets vote --algs "$alg" --seeds "$seed" \
        --iterations single-agent dual-agent --episodes "$EPISODES"
    done
  done
  for ds in polb football; do
    for seed in 0 1 2; do
      bg "iter_${ds}_greedy_s${seed}" "${cpu[@]}" $PY experiments/train.py \
        --datasets "$ds" --algs greedy --seeds "$seed" \
        --iterations single-agent dual-agent --episodes "$EPISODES"
    done
  done
  drain
}

stage_train_reward() {
  # fig:reward-comparison, both panels.
  #
  # (a) The full-grid comparison: the normalized-reward runs of train-main
  # against the SAME cells trained with the legacy flat -0.05 reward and the old
  # horizon cap of 200 -- exactly what the grid archived in
  # archives/fixed_reward_20260831/ was (its configs differ from today's only in
  # those two fields). analysis/reports/reward_comparison.py pairs by (cell, seed, arch,
  # order) and only the gated-dual runs pair, free and remove-first, so that is
  # what is re-created here: 22 cells x 2 = 44 runs, tags
  # `seed_N_gated-rwfixed-cap200` / `seed_N_remfirst-rwfixed-cap200`. Until these
  # exist the script falls back to the archive, and it never mixes the two.
  local seed alg ds
  for seed in $MAIN_SEEDS; do
    for alg in louvain greedy; do
      bg "rwfixed_vote_${alg}_s${seed}" $PY experiments/train.py \
        --datasets vote --algs "$alg" --seeds "$seed" --archs gated-dual dual-forced \
        --reward fixed --budget-cap 200 --episodes "$EPISODES"
    done
  done
  for ds in polb football; do
    for seed in 0 1 2; do
      bg "rwfixed_${ds}_greedy_s${seed}" $PY experiments/train.py \
        --datasets "$ds" --algs greedy --seeds "$seed" --archs gated-dual dual-forced \
        --reward fixed --budget-cap 200 --episodes "$EPISODES"
    done
  done
  drain
  # (b) The controlled screen: fixed vs normalized on polblogs/FastGreedy with the
  # cap held at 800, seeds 70 and 71, 1200 episodes -- the script's defaults ARE
  # the thesis run. It writes seed_{70,71}_sens-reward-* under outputs/training/gated_ppo,
  # which reward_comparison.py now reads before the archive.
  run "reward_sensitivity" $PY experiments/reward_sensitivity.py
  # ...and the horizon cap on the polblogs hubs it binds (read by
  # analysis/reports/reward_horizon_sensitivity.py, outputs/evaluation/sensitivity/horizon_cap).
  run "horizon_cap_sensitivity" $PY experiments/horizon_cap_sensitivity.py
}

stage_train_generalist() {
  # THE headline model, and the only one that genuinely needs a long run: one
  # policy over a POOL of (graph x detector) pairs with per-episode tau/beta
  # randomization, so the hypothesis it has to fit is far larger than any
  # single-graph agent's. Held-out graphs give the transfer number.
  #
  # --val-every-updates 38, NOT the default 8. Measured on the first attempt:
  # one validation pass over the 4x3 held-out envs is 5.3 min (720 episodes on
  # pow/p2p-scale graphs) while a TRAINING episode is 0.29 s. At the default
  # cadence that is 117 passes = 10.3 h of validation against 2.4 h of training
  # -- 80 % of the run spent measuring it. 38 gives ~25 passes, which is plenty
  # of curve, and brings a seed from ~12.7 h to ~4.6 h. The script now prints
  # the projected ratio at startup so this cannot happen silently again.
  for seed in 0 1; do
    bg "generalist_s${seed}" $PY experiments/train_generalist.py \
      --episodes "$GEN_EPISODES" --seed "$seed" --val-every-updates 38 \
      --train-graphs vote words polb football celegans nets erdos \
      --val-graphs pow p2p --detectors louvain greedy walktrap
  done
  drain
}

stage_train_transfer() {
  # The matched pairs (words/football same size different Q; vote/email same
  # size 5x denser). Training BOTH halves of a pair is what makes the axis
  # readable; the big halves (ca-grqc, fb-ego, p2p) stay evaluation-only
  # because training there costs hours per run for no extra argument.
  for ds in words football polb celegans; do
    bg "transfer_${ds}" $PY experiments/train.py --datasets "$ds" --algs louvain \
      --seeds 0 --episodes "$EPISODES"
  done
  drain
  # Medium graphs, two at a time: 2.2 GB RSS each and 0.6-1.1 s/episode.
  # ca-grqc / p2p / fb-ego stay EVALUATION-ONLY -- see the cost table above.
  JOBS=2
  for ds in email polblogs; do
    bg "transfer_${ds}" $PY experiments/train.py --datasets "$ds" --algs louvain \
      --seeds 0 --episodes "$MED_EPISODES"
  done
  drain
  JOBS=$JOBS_USER
}

stage_train_objectives() {
  run "objectives" $PY experiments/train_objectives.py \
    --objectives sr budget f1 side_effects --episodes "$EPISODES"
  # The same four objectives under FastGreedy: the side-effect ranking is a fine
  # comparison, and those are only meaningful on a deterministic detector.
  run "objectives_greedy" $PY experiments/train_objectives.py --datasets vote --algs greedy \
    --objectives sr budget f1 side_effects --episodes "$EPISODES"
}

stage_train_capacity() {
  # OPTIONAL since 2026-10-01, not in ALL_STAGES: the appendix this fed
  # (sec:ap-netsize, tab:netsize) was removed from the thesis -- two seeds on an
  # easy cell cannot support an encoder null. The powered version is specified in
  # docs/history/experiments.md §8. analysis/reports/netsize_report.py still reads these runs.
  bg "cap_layers" $PY experiments/train.py --datasets vote --algs greedy --seeds 0 1 \
    --num-layers 1 2 3 --episodes "$EPISODES"
  bg "cap_hidden" $PY experiments/train.py --datasets vote --algs greedy --seeds 0 1 \
    --hidden-sizes 64 128 256 --episodes "$EPISODES"
  bg "cap_encoder" $PY experiments/train.py --datasets vote --algs greedy --seeds 0 1 \
    --encoders gatv2 gcn sage --episodes "$EPISODES"
  drain
}

stage_train_features() {
  # Feature ADDITION: four bundles, two seeds. Since 2026-09-17 the thesis quotes it
  # in one sentence of sec:abl-features instead of a table, but the numbers are these.
  run "feature_ablation" $PY experiments/ablation_features.py --stage all --seeds 0 1
  # Base-feature ablation (sec:abl-features): each of the 8 base features zeroed
  # alone, plus the two redundant pairs, on three graphs x 3 seeds, compared seed
  # by seed with the untagged base runs of train-main. Numbering is the ENV column
  # order (see experiments/train.py --drop-features), not tab:features'.
  # FastGreedy on purpose: the effects are a few hundredths of HE, and Louvain's
  # per-call randomness is that large.
  run "feature_drop" $PY experiments/train.py --datasets vote polb football \
    --algs greedy --seeds 0 1 2 --drop-features 1 2 3 4 5 6 7 8 3,4 6,7 \
    --episodes "$EPISODES"
}

stage_train_encoders() {
  # sec:abl-encoder (2026-10-05): the encoder with everything else fixed. polblogs
  # is the dense cell where attention should matter, cut to fit in a day: 1536
  # episodes (a fixed training budget for every encoder; the HE curve is still
  # rising there), seeds 0-3, no GraphSAGE; validation every 512 episodes because one
  # pass there costs ~4 min. vote is the easy control at the usual episode count. GPU is fine for
  # these PPO runs at --jobs 2 (a polblogs job caches up to ~3.2 GB of VRAM; a third
  # GPU job is not safe on the 8.5 GB card). Never the A2C path in parallel.
  for pair in "0 1" "2 3"; do
    bg "enc_polblogs_${pair// /}" $PY experiments/train.py --datasets polblogs --algs greedy \
      --encoders gatv2 gat gcn --seeds $pair --episodes 1536 --val-every-updates 16
  done
  bg "enc_vote" $PY experiments/train.py --datasets vote --algs greedy \
    --encoders gatv2 gat gcn --seeds 0 1 2 3 4 5 --episodes "$EPISODES"
  # Balanced ADD/REMOVE prior (2026-10-17, one sentence after fig:add-fraction): the
  # untrained single head picks ADD ~97 % of the time only because ADD candidates
  # outnumber REMOVE ones. Same cell, budget and seeds as the GATv2 polblogs runs
  # above, which are its control (analysis/reports/mode_prior_report.py pairs them by seed).
  for pair in "0 1" "2 3"; do
    bg "priorbal_polblogs_${pair// /}" $PY experiments/train.py --datasets polblogs --algs greedy \
      --mode-prior balanced --seeds $pair --episodes 1536 --val-every-updates 16
  done
  drain
}

stage_train_fb75() {
  # sec:res-fb75-home / tab:entropia (2026-10-14): is fb-75 (mean degree 68) hard to
  # LEARN, or only hard to transfer to? One in-domain specialist, default recipe,
  # 2000 episodes (~18 s an episode). Validation resized to 200 nodes: at the default
  # 400 a pass is ~1 h. The evaluation is in stage_eval, tab:entropia in stage_reports.
  bg "fb75_specialist" $PY experiments/train.py --datasets fb-75 --algs louvain \
    --seeds 0 --episodes 2000 --val-max-nodes 200 --val-every-updates 8
  drain
}

stage_train_budget_demo() {
  # 5.3b: the empirical half of the budget argument. Same graph, same seeds,
  # two budget regimes; then BOTH are evaluated unbounded and HE is stratified
  # by intra-community degree. Prediction: they match on the low-intra-degree
  # nodes and the budget-trained one collapses on the high-intra-degree tail.
  # vote gets all three seeds (10 min a run). polblogs is the heavy-tailed graph
  # where the effect should be LARGEST, but it costs 1.09 s/episode -- three
  # seeds x two regimes at 8000 episodes would be 14 h on its own -- so it gets
  # one seed at a reduced episode count. The claim is a stratified HE gap, which
  # does not need three seeds on both graphs.
  for seed in 0 1 2; do
    bg "budgetdemo_vote_unbounded_s${seed}" $PY experiments/train.py \
      --datasets vote --algs louvain --seeds "$seed" --episodes "$EPISODES"
    bg "budgetdemo_vote_beta1_s${seed}" $PY experiments/train.py \
      --datasets vote --algs louvain --seeds "$seed" --beta 1.0 --episodes "$EPISODES"
    bg "budgetdemo_vote_greedy_beta1_s${seed}" $PY experiments/train.py \
      --datasets vote --algs greedy --seeds "$seed" --beta 1.0 --episodes "$EPISODES"
  done
  drain
  # tab:regimen needs more than one DETERMINISTIC cell: vote/greedy was the only
  # one, and a fine comparison is only meaningful there (sec:techo). polb and
  # football with FastGreedy are 3-4 min a run. Their untagged counterparts come
  # from train-main; test_budgeted evaluates both at tau=0.5/beta=1.
  for ds in polb football; do
    for seed in 0 1 2; do
      bg "budgetdemo_${ds}_greedy_beta1_s${seed}" $PY experiments/train.py \
        --datasets "$ds" --algs greedy --seeds "$seed" --beta 1.0 --episodes "$EPISODES"
    done
  done
  drain
  bg "budgetdemo_polblogs_unbounded" $PY experiments/train.py \
    --datasets polblogs --algs louvain --seeds 0 --episodes "$HEAVY_EPISODES"
  bg "budgetdemo_polblogs_beta1" $PY experiments/train.py \
    --datasets polblogs --algs louvain --seeds 0 --beta 1.0 --episodes "$HEAVY_EPISODES"
  drain
}

stage_train_overlapping() {
  # The overlapping goal is max over ALL communities containing u, so it is
  # STRICTLY harder than the crisp one (measured, random policy at tau=0.5:
  # football/demon SR 0.28 vs vote/greedy 0.84). The problem class is picked from
  # the detector name, so nothing else changes. Small graphs only: the cdlib
  # detectors are slow and this is a demonstration, not a headline result.
  # DEMON is the detector tab:overlapping reports: three seeds on two graphs.
  for ds in football polb; do
    for seed in 0 1 2; do
      bg "overlap_${ds}_demon_s${seed}" $PY experiments/train.py --datasets "$ds" \
        --algs demon --seeds "$seed" --episodes "$EPISODES"
    done
    # (A single-seed SLPA run per graph used to follow. SLPA appears nowhere in
    # the thesis since 2026-09-15, so it was dropped 2026-10-02.)
  done
  drain

  # The OTHER overlapping problem: escape EVERY membership, not just the one the
  # episode targets (--overlap-goal all, tag `ovall`, own run dir). Different goal
  # predicate AND a wider REMOVE support, so it cannot be obtained by re-scoring the
  # runs above -- pinned to C_i a policy is structurally barred from cutting the
  # edges anchoring u to its other communities. Fewer episodes on purpose: it is
  # ~4x slower per episode (harder goal => episodes run to the horizon => one DEMON
  # call per step) and its validation curve is flat well before 3000.
  for ds in football polb; do
    for seed in 0 1 2; do
      bg "overlap_all_${ds}_s${seed}" $PY experiments/train.py --datasets "$ds" \
        --algs demon --seeds "$seed" --overlap-goal all --episodes "$OVERLAP_ALL_EPISODES"
    done
  done
  drain

  # WIP, not yet measured anywhere (see PROGRESS.md): tab:overlapping's
  # "Trivial" column cuts edges only into C_i, the community the episode
  # targets -- same rule as the crisp case. Under overlap, eval_goal checks
  # the max similarity over ALL of u's current communities, so it is a fair
  # question whether that undersells the degenerate strategy. `trivial_all`
  # (src/agent/gated_ppo_trainer.py) cuts into every community u belongs to
  # instead; no retraining needed, it replays the already-trained checkpoint.
  # Own output dir so it never overwrites the main cost_to_hide grid.
  for ds in football polb; do
    ck="outputs/training/gated_ppo/$ds/demon/seed_0/best.pth"
    [[ -f "$ck" || $DRY -eq 1 ]] || continue
    run "overlap_trivial_all_${ds}" $PY experiments/cost_to_hide.py --models "$ck" \
      --datasets "$ds" --algs demon --trivial-baseline --trivial-all-baseline \
      --max-nodes 200 --seed "$SEED" --out-tag overlap
  done
}

stage_eval() {
  # Unbounded cells -> report HE. Budgeted cells -> report SR, and ONLY those
  # are comparable with the external baselines. Never mix the two in a table.
  # --goal-check 1 (per-step) on the UNBOUNDED cells: those are the ones HE is
  # read from, and the default "log" schedule inflates the step count it is
  # derived from (success at step 3 is only noticed at step 4). The bias cancels
  # in a comparison but not in an absolute number.
  run "test_unbounded" $PY experiments/test.py --betas none --goal-check 1 \
    --random-baseline --trivial-baseline --eval-steps "$EVAL_STEPS"
  run "test_budgeted" $PY experiments/test.py --betas 1.0 \
    --random-baseline --trivial-baseline --eval-steps "$EVAL_STEPS"
  run "test_taus" $PY experiments/test.py --taus 0.3 0.5 0.8 --betas none \
    --goal-check 1 --random-baseline --eval-steps "$EVAL_STEPS"
  # Zero-shot transfer: evaluate on graphs no agent was trained on.
  #
  # BOUNDED, and it has to be. This line used to pass no --models, so test.py
  # auto-discovered ALL checkpoints (108 after the re-run) and crossed them with
  # 7 destinations = 756 cells. MEASURED on fb-ego (4039 nodes, 88k edges): one
  # 300-episode cell is **3.8 h** -- the restricted-random baseline spends the
  # full 400-step horizon on hub targets at ~0.3 s a Louvain call -- so the
  # fb-ego column alone would have been **415 h**. That is why the previous
  # grid's outputs/evaluation/gated has ZERO fb-ego cells and only 9 ca-grqc: it never got
  # through them, and the stage looked "done" anyway.
  #
  # The transfer TABLE does not need 108 policies. It is "the vote-trained
  # specialist, evaluated without retraining", plus the generalist for the
  # specialist-vs-generalist comparison. So: name the models, and scale the
  # episode count to the destination's cost.
  local tm=(); local m
  for m in outputs/training/gated_ppo/vote/louvain/seed_{0,1,2,3,4,5,6,7}/best.pth \
           outputs/training/gated_ppo/vote/greedy/seed_{0,1,2}/best.pth \
           outputs/training/gated_ppo/generalist/seed_{0,1}/best.pth; do
    [[ -f "$m" ]] && tm+=("$m")
  done
  [[ ${#tm[@]} -eq 0 ]] && tm=("<checkpoints>")
  # Cheap destinations (<= 3k edges): full episode count.
  run "test_transfer" $PY experiments/test.py --models "${tm[@]}" \
    --betas none --eval-steps "$EVAL_STEPS" --goal-check 1 \
    --datasets words football vote celegans polb --algs louvain \
    --random-baseline --trivial-baseline
  # Medium destinations (13k-21k edges): fewer episodes, same models.
  run "test_transfer_med" $PY experiments/test.py --models "${tm[@]}" \
    --betas none --eval-steps "$MED_EVAL_STEPS" --goal-check 1 \
    --datasets email ca-grqc p2p --algs louvain \
    --random-baseline --trivial-baseline
  # fb-ego: 88k edges and a 400-step horizon. THREE policies, 60 episodes --
  # enough for the "does it collapse off-domain?" question this row answers,
  # and ~2 h instead of ~415.
  run "test_transfer_fbego" $PY experiments/test.py \
    --models "${tm[0]}" "${tm[-1]}" \
    --betas none --eval-steps "$BIG_EVAL_STEPS" --goal-check 1 \
    --datasets fb-ego --algs louvain --random-baseline --trivial-baseline
  # THE EXTERNAL-COMPARISON GRAPHS. With --datasets unset, test.py evaluates each
  # model only on ITS OWN training graph, and no agent is trained on kar, pow or
  # fb-75 -- so those three had almost no agent coverage, which is exactly why
  # tab:vs-externos stopped at vote (889 nodes) while the external methods
  # themselves run happily on pow (4941) and fb-75 (6386). The external columns
  # were there; the agent column was not. Evaluate the transferred policies on
  # them explicitly, over the same tau x beta grid the external stage uses, so
  # the comparison table can carry those rows.
  local xm=(); local m
  for m in outputs/training/gated_ppo/vote/greedy/seed_0/best.pth \
           outputs/training/gated_ppo/vote/greedy/seed_1/best.pth \
           outputs/training/gated_ppo/vote/greedy/seed_2/best.pth \
           outputs/training/gated_ppo/generalist/seed_0/best.pth; do
    [[ -f "$m" ]] && xm+=("$m")
  done
  [[ ${#xm[@]} -eq 0 ]] && xm=("<checkpoints>")
  run "test_external_graphs" $PY experiments/test.py --models "${xm[@]}" \
    --datasets kar pow --algs greedy --taus 0.3 0.5 0.8 --betas 0.5 1.0 2.0 \
    --random-baseline --trivial-baseline --eval-steps "$EVAL_STEPS"
  run "test_external_graphs_unbounded" $PY experiments/test.py --models "${xm[@]}" \
    --datasets kar pow --algs greedy --betas none --goal-check 1 \
    --random-baseline --trivial-baseline --eval-steps "$EVAL_STEPS"
  # ...and the OTHER TWO graphs of that same grid. tab:grilla averages over
  # {kar, words, vote, pow} and blanks a column that is missing any of them, so
  # `vote` and `words` need the full tau x beta grid too -- `test_budgeted`
  # only produces tau=0.5/beta=1 and `test_taus` only produces beta=none.
  # Without these two lines every Agente/Aleatoria/Trivial cell of
  # `tables/grilla.tex` comes out "---" while the external columns fill in,
  # which is exactly how it shipped before 2026-09-10.
  local vm=(); for m in outputs/training/gated_ppo/vote/greedy/seed_*/best.pth; do
    [[ "$m" == *seed_90* ]] && continue
    [[ "$m" =~ seed_[0-9]+/best.pth$ ]] && vm+=("$m")
  done
  [[ ${#vm[@]} -eq 0 ]] && vm=("<checkpoints>")
  run "test_grid_vote" $PY experiments/test.py --models "${vm[@]}" \
    --datasets vote --algs greedy --taus 0.3 0.5 0.8 --betas 0.5 1.0 2.0 \
    --random-baseline --trivial-baseline --eval-steps "$EVAL_STEPS"
  run "test_grid_words" $PY experiments/test.py --models "${xm[@]}" \
    --datasets words --algs greedy --taus 0.3 0.5 0.8 --betas 0.5 1.0 2.0 \
    --random-baseline --trivial-baseline --eval-steps "$EVAL_STEPS"
  # CROSS-DETECTOR transfer, which no other line produces: with --algs unset,
  # test.py evaluates each model only against the detector it trained on, so
  # tab:transfer-detector had no `walktrap` column at all -- and walktrap is the
  # only detector NO agent ever trained against, which is the column that
  # carries the claim. 26 ms a call on vote (vs 4.8 greedy, 1.6 louvain), so it
  # is the expensive one of the three and still cheap at this size.
  local wm=(); local a sd
  for a in greedy louvain; do for sd in 0 1 2 3 4 5 6 7; do
    [[ -f "outputs/training/gated_ppo/vote/$a/seed_$sd/best.pth" ]] \
      && wm+=("outputs/training/gated_ppo/vote/$a/seed_$sd/best.pth")
  done; done
  [[ ${#wm[@]} -eq 0 ]] && wm=("<checkpoints>")
  run "test_walktrap" $PY experiments/test.py --models "${wm[@]}" \
    --datasets vote --algs walktrap --taus 0.5 --betas none --goal-check 1 \
    --random-baseline --trivial-baseline --eval-steps "$EVAL_STEPS"
  # ...and the other off-diagonal of the same matrix. `test_unbounded` gives the
  # greedy->louvain direction for free (each model on its own graph), but NOT
  # louvain->greedy, so tab:transfer-detector had a hole in a 2x3 matrix.
  local lm=(); for sd in 0 1 2 3 4 5 6 7; do
    [[ -f "outputs/training/gated_ppo/vote/louvain/seed_$sd/best.pth" ]] \
      && lm+=("outputs/training/gated_ppo/vote/louvain/seed_$sd/best.pth")
  done
  [[ ${#lm[@]} -eq 0 ]] && lm=("<checkpoints>")
  run "test_louvain_to_greedy" $PY experiments/test.py --models "${lm[@]}" \
    --datasets vote --algs greedy --taus 0.5 --betas none --goal-check 1 \
    --random-baseline --trivial-baseline --eval-steps "$EVAL_STEPS"
  # ...and the same matrix from two more SOURCE graphs, so "transfer between
  # detectors barely happens" is not a vote-only statement. polb and football
  # have FastGreedy specialists (3 seeds, train-main) and one Louvain specialist
  # each (train-transfer).
  local dm=(); for ds in polb football; do
    for sd in 0 1 2; do [[ -f "outputs/training/gated_ppo/$ds/greedy/seed_$sd/best.pth" ]] \
      && dm+=("outputs/training/gated_ppo/$ds/greedy/seed_$sd/best.pth"); done
    [[ -f "outputs/training/gated_ppo/$ds/louvain/seed_0/best.pth" ]] \
      && dm+=("outputs/training/gated_ppo/$ds/louvain/seed_0/best.pth")
  done
  [[ ${#dm[@]} -eq 0 ]] && dm=("<checkpoints>")
  run "test_detector_transfer_small" $PY experiments/test.py --models "${dm[@]}" \
    --algs greedy louvain walktrap --taus 0.5 --betas none --goal-check 1 \
    --random-baseline --trivial-baseline --eval-steps "$EVAL_STEPS"
  # LFR destinations for the dataset-transfer trend: in real graphs destination
  # size and baseline strength move together (fig:transfer-dataset), so add
  # graphs where only one moves -- the mu sweep (N=500 fixed, structure varies)
  # and the size sweep (mu=0.3 fixed). --export-gml writes the existing LFR
  # manifest graphs to dataset/data/lfr-*.gml, which is where test.py reads.
  run "lfr_export" $PY experiments/generate_datasets.py --export-gml --sweeps mu size
  local lfr="lfr-mu0.1 lfr-mu0.2 lfr-mu0.3 lfr-mu0.4 lfr-mu0.5 lfr-mu0.6 lfr-mu0.7 lfr-n100 lfr-n250 lfr-n500 lfr-n1000 lfr-n2000"
  local a
  for a in louvain greedy; do
    local lm2=(); for sd in 0 1 2 3 4 5 6 7; do
      [[ -f "outputs/training/gated_ppo/vote/$a/seed_$sd/best.pth" ]] \
        && lm2+=("outputs/training/gated_ppo/vote/$a/seed_$sd/best.pth"); done
    [[ ${#lm2[@]} -eq 0 ]] && lm2=("<checkpoints>")
    run "test_transfer_lfr_${a}" $PY experiments/test.py --models "${lm2[@]}" \
      --datasets $lfr --algs "$a" --taus 0.5 --betas none --goal-check 1 \
      --random-baseline --trivial-baseline --eval-steps "$MED_EVAL_STEPS"
  done
  # fb-75 is 217k edges: one FastGreedy detection is 1.45 s and the budget at
  # beta=1 is 68 steps, so it gets fewer episodes and only the canonical budget.
  # Louvain first (0.32 s a detection) -- if the greedy line has to be dropped,
  # the size axis survives.
  run "test_fb75_louvain" $PY experiments/test.py --models "${xm[@]}" \
    --datasets fb-75 --algs louvain --betas none 1.0 --goal-check 1 \
    --random-baseline --trivial-baseline --eval-steps "$EXT_BIG_EVAL_STEPS"
  run "test_fb75_greedy" $PY experiments/test.py --models "${xm[0]}" \
    --datasets fb-75 --algs greedy --betas 1.0 \
    --random-baseline --trivial-baseline --eval-steps "$EXT_BIG_EVAL_STEPS"
  # ...and the same policy unbounded, the last n/d of tab:principal (2026-10-16).
  # 100 episodes: HE needs more targets than the 15-episode timing row above.
  run "test_fb75_greedy_unbounded" $PY experiments/test.py --models "${xm[0]}" \
    --datasets fb-75 --algs greedy --taus 0.5 --betas none --goal-check 1 \
    --random-baseline --trivial-baseline --eval-steps 100 --seed 42
  # The in-domain fb-75 specialist (train-fb75), like the other fb-75 rows.
  if [[ -f outputs/training/gated_ppo/fb-75/louvain/seed_0/best.pth || $DRY -eq 1 ]]; then
    run "test_fb75_specialist" $PY experiments/test.py \
      --models outputs/training/gated_ppo/fb-75/louvain/seed_0/best.pth \
      --datasets fb-75 --algs louvain --taus 0.5 --betas none 1.0 --goal-check 1 \
      --random-baseline --trivial-baseline --eval-steps 100 --seed 42
  fi

  # sec:res-fullbudget (overshoot): the same vote/FastGreedy agents forced to spend
  # the whole budget and checked once at the end, against test_budgeted's
  # stop-at-success cells. No line produced this before 2026-09-17, so the
  # section quoted numbers from the previous grid.
  local fbm=(); for sd in 0 1 2; do
    [[ -f "outputs/training/gated_ppo/vote/greedy/seed_$sd/best.pth" ]] \
      && fbm+=("outputs/training/gated_ppo/vote/greedy/seed_$sd/best.pth"); done
  [[ ${#fbm[@]} -eq 0 ]] && fbm=("<checkpoints>")
  run "test_full_budget" $PY experiments/test.py --models "${fbm[@]}" \
    --taus 0.5 --betas 1.0 --full-budget --random-baseline --trivial-baseline \
    --eval-steps "$EVAL_STEPS"

  # The goal-check schedule is itself a heuristic under study: the SAME cells on
  # the default log schedule are what analysis/diagnostics/goal_check_impact.py compares to.
  run "test_unbounded_log" $PY experiments/test.py --betas none \
    --random-baseline --trivial-baseline --eval-steps "$EVAL_STEPS"
  # sec:overlapping-transfer: the football agents trained with FastGreedy, and the
  # ones trained under DEMON, both evaluated UNDER DEMON. Nothing produced these
  # cells before 2026-09-17, so that table had no generator and no data on disk.
  local ovm=(); local a sd
  for a in greedy demon; do for sd in 0 1 2; do
    [[ -f "outputs/training/gated_ppo/football/$a/seed_$sd/best.pth" ]] \
      && ovm+=("outputs/training/gated_ppo/football/$a/seed_$sd/best.pth"); done; done
  [[ ${#ovm[@]} -eq 0 ]] && ovm=("<checkpoints>")
  run "test_overlapping_transfer" $PY experiments/test.py --models "${ovm[@]}" \
    --datasets football --algs demon --taus 0.5 --betas none --goal-check 1 \
    --random-baseline --trivial-baseline --eval-steps 150

  run "side_effects" $PY experiments/side_effects.py --goal-check final
  # fig:side-effects reports the protocol the objective agents were TRAINED
  # under (unbounded, per-step checks), on both detectors. make_figures prefers
  # the deterministic vote/greedy cell.
  local om=(); local o
  for a in louvain greedy; do for o in sr budget f1 side_effects; do
    [[ -f "outputs/training/gated_ppo/vote/$a/seed_0_obj-$o/best.pth" ]] \
      && om+=("outputs/training/gated_ppo/vote/$a/seed_0_obj-$o/best.pth"); done; done
  [[ ${#om[@]} -eq 0 ]] && om=("<checkpoints>")
  run "side_effects_objectives" $PY experiments/side_effects.py --models "${om[@]}" \
    --datasets vote --betas none --goal-check 1 --eval-steps 100
}

stage_heldout_detectors() {
  # sec:res-2x2 (2026-10-17): detectors NO policy was trained with. CPU only (the
  # cells are small and the GPU is not the bottleneck); results under
  # outputs/evaluation/heldout_detector so no other generator pools them. Read by
  # analysis/reports/heldout_detector_report.py. Leading eigenvector does not converge
  # (ARPACK) on email, vote, ca-grqc and p2p: those cells come out missing.
  local HD=(--out-root outputs/evaluation/heldout_detector --algs infomap eigenvector --taus 0.5
            --betas none --goal-check 1 --seed 42 --random-baseline --trivial-baseline)
  local gen=(outputs/training/gated_ppo/generalist/seed_0/best.pth outputs/training/gated_ppo/generalist/seed_1/best.pth)
  local ds
  # 1. graph seen by both, detector new: each graph's Louvain specialist at home...
  for ds in words football polb celegans; do
    bg "hd_spec_$ds" env HIP_VISIBLE_DEVICES= CUDA_VISIBLE_DEVICES= $PY experiments/test.py \
      --models outputs/training/gated_ppo/$ds/louvain/seed_0/best.pth --datasets $ds "${HD[@]}" --eval-steps "$EVAL_STEPS"
  done
  bg "hd_spec_vote" env HIP_VISIBLE_DEVICES= CUDA_VISIBLE_DEVICES= $PY experiments/test.py \
    --models outputs/training/gated_ppo/vote/louvain/seed_{0,1,2,3,4,5,6,7}/best.pth --datasets vote \
    "${HD[@]}" --eval-steps "$EVAL_STEPS"
  for ds in email polblogs; do
    bg "hd_spec_$ds" env HIP_VISIBLE_DEVICES= CUDA_VISIBLE_DEVICES= $PY experiments/test.py \
      --models outputs/training/gated_ppo/$ds/louvain/seed_0/best.pth --datasets $ds "${HD[@]}" --eval-steps "$MED_EVAL_STEPS"
  done
  # ...against the generalist on the same graphs.
  bg "hd_gen_small" env HIP_VISIBLE_DEVICES= CUDA_VISIBLE_DEVICES= $PY experiments/test.py \
    --models "${gen[@]}" --datasets words football vote polb celegans "${HD[@]}" --eval-steps "$EVAL_STEPS"
  bg "hd_gen_med" env HIP_VISIBLE_DEVICES= CUDA_VISIBLE_DEVICES= $PY experiments/test.py \
    --models "${gen[@]}" --datasets email polblogs ca-grqc p2p "${HD[@]}" --eval-steps "$MED_EVAL_STEPS"
  # 2. graph AND detector new for both: the vote/Louvain specialists on graphs
  # neither trained on (p2p is the generalist's validation graph, flagged).
  local sd
  for sd in 0 1 2; do
    bg "hd_vote_away_s$sd" env HIP_VISIBLE_DEVICES= CUDA_VISIBLE_DEVICES= $PY experiments/test.py \
      --models outputs/training/gated_ppo/vote/louvain/seed_$sd/best.pth \
      --datasets email polblogs ca-grqc p2p "${HD[@]}" --eval-steps "$MED_EVAL_STEPS"
  done
  drain
}

stage_external() {
  # The vendored stack only knows {fb-75, kar, pow, vote, words} -- polb and
  # football raise there -- so a comparison grid can only be built over graphs
  # EVERY column can cover.
  run "external" $PY experiments/external.py --datasets kar words vote \
    --taus 0.3 0.5 0.8 --betas 0.5 1.0 2.0 --eval-steps "$EVAL_STEPS"
  # pow (4941 nodes) and fb-75 (6386 nodes, 217k edges) extend the size axis
  # past vote's 889, which is where the amortization claim in sec:res-agent
  # currently stops. tau=0.5 only: that is the point nabla-CMH ships
  # hyperparameters for, and cells without them are SKIPPED, not run on ours.
  run "external_pow" $PY experiments/external.py --datasets pow \
    --betas 0.5 1.0 2.0 --eval-steps "$EVAL_STEPS"
  # fb-75, and it has to be TINY. MEASURED 2026-09-09: the original DRL agent
  # costs **5.5 MINUTES PER EPISODE** there -- 40 episodes took 3 h 40 m -- so
  # the 100-episode, 3-method line this used to be was ~27 h for one table row,
  # and it was still on its first cell when the machine lost power.
  #
  # What this row is FOR is the amortization claim (Section sec:res-agent): a
  # per-episode WALL-CLOCK number at a graph size past vote's 889. Timing is
  # low-variance, so a handful of episodes measures it as well as a hundred; SR
  # from 15 episodes would not be worth reporting, and the thesis quotes
  # PUBLISHED SR for these methods anyway. So: one method, few episodes, and say
  # in the table that this cell is a timing measurement.
  #
  # FastGreedy on fb-75 is 1.45 s a detection against Louvain's 0.32 s -- 4.5x
  # this cost for nothing the Louvain row does not already give. Dropped.
  run "external_fb75_louvain" $PY experiments/external.py --datasets fb-75 \
    --algs louvain --betas 1.0 --methods drl-agent \
    --eval-steps "$EXT_BIG_EVAL_STEPS"
}

stage_published() {
  # The OTHER half of the external comparison, and the stronger half: instead of
  # re-running their code (which we cannot make reproduce their paper), replay
  # OUR agent on THEIR OWN published episodes -- the target-node lists that both
  # upstream repositories ship inside their result files -- under THEIR budget
  # convention. Paired episode by episode against numbers their authors stand
  # behind, so sec:res-agent's replication warning stops being a limit on what
  # the comparison can claim.
  #
  # One agent per destination is enough: the published side is fixed, and the
  # seeds are averaged by analysis/reports/published_comparison.py when more exist.
  local models=(); local m
  for m in outputs/training/gated_ppo/vote/greedy/seed_0/best.pth \
           outputs/training/gated_ppo/vote/greedy/seed_1/best.pth \
           outputs/training/gated_ppo/words/louvain/seed_0/best.pth \
           outputs/training/gated_ppo/generalist/seed_0/best.pth; do
    [[ -f "$m" ]] && models+=("$m")
  done
  if [[ ${#models[@]} -eq 0 && $DRY -eq 0 ]]; then
    note "no checkpoints yet -- run train-main first"; return
  fi
  [[ ${#models[@]} -eq 0 ]] && models=("<checkpoints>")
  run "published_small" $PY experiments/published_replay.py \
    --models "${models[@]}" --datasets kar words vote pow \
    --betas 0.5 1.0 2.0 --seed "$SEED"
  # fb-75: one budget only, and only from the two policies that have a claim to
  # it (the generalist and one vote specialist). 217k edges makes every episode
  # expensive and the point is a single row, not a sweep.
  run "published_fb75" $PY experiments/published_replay.py \
    --models "${models[0]}" --datasets fb-75 --algs louvain --betas 1.0 \
    --seed "$SEED"
}

stage_partial_info() {
  # WIP, reduced scope (2026-09-18): can the agent still hide a node with no
  # access to the detection algorithm, given it still sees the whole graph?
  # Evaluation-only, on checkpoints that already exist -- no retraining, no new
  # reward, no new architecture. The earlier, wider version of this probe
  # (partial graph visibility, limited-query access) was retired along with
  # sec:partial-info's old figure -- see the thesis's Trabajo Futuro section.
  local models=(); local m
  for m in outputs/training/gated_ppo/vote/greedy/seed_0/best.pth \
           outputs/training/gated_ppo/polb/greedy/seed_0/best.pth; do
    [[ -f "$m" ]] && models+=("$m")
  done
  if [[ ${#models[@]} -eq 0 && $DRY -eq 0 ]]; then
    note "no checkpoints yet -- run train-main first"; return
  fi
  [[ ${#models[@]} -eq 0 ]] && models=("<checkpoints>")
  run "partial_info_vote_greedy" $PY experiments/partial_info.py \
    --models "${models[@]}" --datasets vote --algs greedy \
    --max-nodes "$PARTIAL_NODES" --seed "$SEED"

  # sec:res-heuristics, unaffected by the above: how many AGREEING detection
  # runs to wait for before stopping. Under Louvain one positive run can be
  # luck, so r > 1 trades edits for robustness; under FastGreedy every r gives
  # the same answer, which is the control. Own output file (--out-tag), so it
  # cannot overwrite the grid above.
  for spec in "vote louvain 200 detector detector:2 detector:3" \
              "polblogs louvain 100 detector detector:2 detector:3" \
              "vote greedy 200 detector detector:2"; do
    set -- $spec; local sds=$1 salg=$2 snodes=$3; shift 3
    local sck="outputs/training/gated_ppo/$sds/$salg/seed_0/best.pth"
    [[ -f "$sck" || $DRY -eq 1 ]] || continue
    run "stop_confirm_${sds}_${salg}" $PY experiments/partial_info.py --models "$sck" \
      --datasets "$sds" --algs "$salg" --stopping "$@" \
      --max-nodes "$snodes" --out-tag stopk --seed "$SEED"
  done
}

stage_cost() {
  # One unbounded pass per node gives c(u), and from c(u) the ENTIRE
  # SR-vs-budget curve under any budget rule -- that is the budget section.
  run "cost_to_hide" $PY experiments/cost_to_hide.py \
    --random-baseline --trivial-baseline --max-nodes 400
  # sec:he, "Muestrear por estratos de grado": the polblogs example of a
  # degree-stratified sample (60 nodes covering degrees 1 to 196). Own --out-tag
  # so it never replaces the uniform 400-node cell the other tables read.
  local pck="outputs/training/gated_ppo/polblogs/louvain/seed_0/best.pth"
  run "cost_to_hide_stratified_polblogs" $PY experiments/cost_to_hide.py --models "$pck" \
    --datasets polblogs --algs louvain --max-nodes 60 --stratify degree \
    --trivial-baseline --seed "$SEED" --out-tag stratified
  # The metric needs both a measured floor and a measured ceiling. Recompute
  # the deterministic/stochastic ceiling diagnostics with the new checkpoints.
  #
  # --model is NOT optional here, even though the scripts run without it.
  # Without it (a) `tab:techo`'s agent rows -- HE, "nodes where the agent is
  # optimal", "extra edits" -- have no generator at all, and (b) the ceiling is
  # UNGUARDED: a beam that fails on a node certifies HE 0 there, below a cost a
  # real policy already achieves. Measured on vote/FastGreedy the beam missed 19
  # of 120 nodes the agent hides. `guarded: false` in the JSON is the tell.
  for alg in greedy louvain; do
    local ck="outputs/training/gated_ppo/vote/$alg/seed_0/best.pth"
    run "cost_ceiling_${alg}" $PY analysis/diagnostics/cost_ceiling.py \
      --dataset vote --alg "$alg" --max-cost 3 --model "$ck"
    run "oracle_stability_${alg}" $PY analysis/diagnostics/oracle_stability.py \
      --dataset vote --alg "$alg" --max-cost 3 --repeats 10 --model "$ck"
  done
  # The same ceiling on the other two deterministic small graphs, so tab:techo
  # is not a vote-only statement. FastGreedy is deterministic, so no stability
  # pass is needed there.
  local ds
  for ds in polb football; do
    run "cost_ceiling_${ds}_greedy" $PY analysis/diagnostics/cost_ceiling.py \
      --dataset "$ds" --alg greedy --max-cost 3 \
      --model "outputs/training/gated_ppo/$ds/greedy/seed_0/best.pth"
  done
  # football/louvain is the cell where the TRIVIAL baseline beats the agent on
  # HE (0.299 vs 0.287 in the old grid). The ceiling answers whether that is the
  # agent underperforming or the cell having nothing left to win -- which is a
  # different sentence in sec:techo, and the two cannot be told apart without
  # this. Minutes of compute on a 115-node graph.
  local fck="outputs/training/gated_ppo/football/louvain/seed_0/best.pth"
  run "cost_ceiling_football" $PY analysis/diagnostics/cost_ceiling.py \
    --dataset football --alg louvain --max-cost 3 --model "$fck"
  run "oracle_stability_football" $PY analysis/diagnostics/oracle_stability.py \
    --dataset football --alg louvain --max-cost 3 --repeats 10 --model "$fck"
}

stage_heuristics() {
  # Each heuristic trades accuracy for compute; a heuristic without a measured
  # fidelity number is not usable. One study per heuristic.
  local ck="outputs/training/gated_ppo/vote/louvain/seed_0/best.pth"
  [[ -f "$ck" ]] || { note "no checkpoint at $ck -- run train-main first"; return; }
  # tab:gc is vote/FastGreedy seed 0 over 200 targets (this line used the Louvain
  # checkpoint and 100 episodes, so it did not regenerate the table the thesis
  # prints). polblogs is the dense graph where detection dominates the step.
  run "goal_check_impact" $PY analysis/diagnostics/goal_check_impact.py \
    --model outputs/training/gated_ppo/vote/greedy/seed_0/best.pth \
    --schedules 1 log 2 4 8 final --eval-steps 200
  run "goal_check_impact_polblogs" $PY analysis/diagnostics/goal_check_impact.py \
    --model outputs/training/gated_ppo/polblogs/louvain/seed_0/best.pth \
    --schedules 1 log 2 4 8 final --eval-steps 100
  # fb-75: 217k edges, 0.32 s a Louvain call, budget 68 -- the regime the
  # heuristic exists for, and the only cell where skipping detections is
  # measurably cheaper (log 3.9 s/episode vs 6.3 per-step). Few episodes: this
  # is a TIMING measurement, not an SR one. Transferred policy (none trained there).
  run "goal_check_impact_fb75" $PY analysis/diagnostics/goal_check_impact.py \
    --model outputs/training/gated_ppo/generalist/seed_0/best.pth --dataset fb-75 --alg louvain \
    --schedules 1 log 4 final --eval-steps "$EXT_BIG_EVAL_STEPS"
  run "cost_schedule_impact" $PY analysis/diagnostics/cost_schedule_impact.py --model "$ck" \
    --max-nodes 200
  run "cost_schedule_impact_dense" $PY analysis/diagnostics/cost_schedule_impact.py --model "$ck" \
    --dataset polblogs --max-nodes 100
  # tab:topk. There is no --local checkpoint in the grid, so the canonical
  # full-graph policy is run through the subgraph pipeline (--as-local: same
  # weights, different environment). The old line globbed for a *local* run
  # that only exists in the archive, so it silently regenerated nothing.
  # On vote/FastGreedy: deterministic, so disagreement is the subgraph cut alone.
  run "topk_impact" $PY analysis/diagnostics/topk_impact.py \
    --model outputs/training/gated_ppo/vote/greedy/seed_0/best.pth --as-local \
    --top-ks 1 5 10 20 40 --zero-edit
  # ...and on amz (335k nodes), the scale the heuristic exists for. Louvain,
  # tau=0.5: amz was the large graph where detection alone hides the fewest
  # targets (17 %, against 37-87 % on astr/ca-hepth/erdos/p2p/ca-grqc, 30-node
  # screen, 2026-09-17). ~3 s a node. The random-anchor control is what shows
  # that the POLICY's choice of nodes matters, not just the subgraph size.
  run "topk_impact_amz" $PY analysis/diagnostics/topk_impact.py --model "$ck" --as-local \
    --dataset amz --alg louvain --max-nodes 200 --top-ks 1 5 10 20 40 80 160 --zero-edit
  run "topk_impact_amz_random" $PY analysis/diagnostics/topk_impact.py --model "$ck" --as-local \
    --dataset amz --alg louvain --max-nodes 200 --top-ks 5 20 80 --anchors random
  # sec:scalability (2026-10-17): trivial and random on amz's FULL graph, a global
  # detection after every edit, on the same 200 targets as the sweep. ~8.6 s a node.
  run "topk_impact_amz_baselines" $PY analysis/diagnostics/topk_impact.py --model "$ck" --as-local \
    --dataset amz --alg louvain --max-nodes 200 --baselines
  # sec:res-heuristics (2026-10-29): the same policy WITHOUT the heuristic, full-graph
  # detection after every edit, same 200 targets: what the heuristic buys.
  run "topk_impact_amz_fullgraph" $PY analysis/diagnostics/topk_impact.py --model "$ck" \
    --dataset amz --alg louvain --max-nodes 200 --full-graph
  # tab:costo-deteccion: one full detection (FastGreedy, Louvain) and one network
  # evaluation over the whole graph, on vote, fb-75 and amz. A timing: run it on an
  # otherwise idle machine, one thread (detection is single-threaded anyway).
  run "detection_timing" env OMP_NUM_THREADS=1 $PY analysis/diagnostics/detection_timing.py
}

stage_reports() {
  run "training_report"    $PY analysis/reports/training_report.py
  run "testing_report"     $PY analysis/reports/testing_report.py
  run "hardness_report"    $PY analysis/reports/hardness_report.py
  run "objectives_report"  $PY analysis/reports/objectives_report.py
  run "statistical_tests"  $PY analysis/reports/statistical_testing.py --results-dir outputs/evaluation/gated
  run "dataset_info"       $PY analysis/diagnostics/get_dataset_info.py
  run "transfer_report"    $PY analysis/reports/transfer_report.py
  run "budget_plots"       $PY analysis/figures/plot_budget.py
  run "budget_training"    $PY analysis/reports/budget_training_impact.py
  run "infeasibility"      $PY analysis/reports/infeasibility_check.py
  # tab:firma. ties_cut replays the cost_to_hide node samples (CPU, resumable,
  # minutes), so both must come after stage_cost.
  run "ties_cut"           env HIP_VISIBLE_DEVICES= CUDA_VISIBLE_DEVICES= $PY experiments/ties_cut.py
  run "signature_check"    $PY analysis/reports/signature_check.py
  # tab:costo-crudo, from the same cost_to_hide cells and the same canonical filter.
  run "raw_cost_table"     $PY analysis/tables/raw_cost_table.py
  run "architecture"       $PY analysis/reports/arch_ablation.py
  # The CLEAN half of the architecture cost. arch_ablation.py can only pair
  # whole-run wall-clock, which is confounded by the job pool and by detection;
  # this times both networks in isolation on the same fixed input.
  run "arch_timing"        $PY analysis/diagnostics/arch_timing.py --repeats 100
  # sec:abl-iteraciones (train-iterations must have run). Its held-out HE block reads the
  # beta_none/gc_1 cells test_unbounded writes for the itsingle/itdual checkpoints.
  run "iteration_report"   $PY analysis/reports/iteration_report.py
  run "feature_drop"       $PY analysis/reports/feature_drop_report.py
  run "encoder_report"     $PY analysis/reports/encoder_report.py
  run "reward_comparison"  $PY analysis/reports/reward_comparison.py
  run "reward_horizon"     $PY analysis/reports/reward_horizon_sensitivity.py
  run "published_cmp"      $PY analysis/reports/published_comparison.py
  run "partial_info"       $PY analysis/reports/partial_info_report.py
  # tab:gc and tab:topk, parsed from the Markdown stage_heuristics wrote.
  run "heuristics_tables"  $PY analysis/tables/heuristics_tables.py
  # tab:lfr (app:datasets), from dataset/generated_lfr/manifest.json.
  run "lfr_table"          $PY analysis/tables/lfr_table.py
  # app:head-redundancy / tab:cabezas: the seven gated-dual checkpoints the table
  # lists, then the table. No retraining and no detection; forward passes only.
  local hm
  for hm in vote/greedy/seed_0_gated vote/greedy/seed_1_gated vote/greedy/seed_2_gated \
            vote/louvain/seed_0_gated vote/louvain/seed_1_gated \
            polb/greedy/seed_0_gated football/greedy/seed_0_gated; do
    [[ -f "outputs/training/gated_ppo/$hm/best.pth" || $DRY -eq 1 ]] || continue
    run "head_redundancy_${hm//\//_}" $PY analysis/diagnostics/head_redundancy.py \
      --model "outputs/training/gated_ppo/$hm/best.pth"
  done
  run "head_redundancy_table" $PY analysis/tables/head_redundancy_table.py
  # tab:entropia: the nine canonical cells plus the fb-75 specialist (train-fb75).
  local er="" c
  for c in polb:greedy football:greedy words:louvain vote:greedy vote:louvain celegans:louvain \
           email:louvain polblogs:greedy polblogs:louvain; do
    er="$er $c:outputs/training/gated_ppo/${c%%:*}/${c##*:}/seed_0/best.pth"; done
  run "policy_entropy" env HIP_VISIBLE_DEVICES= CUDA_VISIBLE_DEVICES= $PY analysis/diagnostics/policy_entropy.py \
    --tex --max-nodes 100 --runs $er fb-75:louvain:outputs/training/gated_ppo/fb-75/louvain/seed_0/best.pth
  # Prose numbers (no table): agent vs trivial per block (also called by paper_tables
  # and cap6_figures for their marks), edit-count elasticity (sec:hardness), mixing
  # (sec:pisos), held-out detectors (sec:res-2x2), balanced prior (sec:abl-gate).
  run "paired_tests"       $PY analysis/reports/paired_tests.py
  run "cost_scaling"       $PY analysis/reports/cost_scaling.py
  run "mixing_report"      $PY analysis/diagnostics/mixing_report.py
  run "heldout_detector"   $PY analysis/reports/heldout_detector_report.py
  run "mode_prior"         $PY analysis/reports/mode_prior_report.py
  # The two measured tables whose inputs are expensive to redo (amz): rewritten
  # from the JSON that stage_triage / stage_heuristics left in outputs/analysis.
  run "dataset_tables"     $PY analysis/tables/dataset_tables.py --tables-only
  run "detection_timing"   $PY analysis/diagnostics/detection_timing.py --tables-only
  run "paper_tables"       $PY analysis/tables/paper_tables.py
  run "cap6_figures"       $PY analysis/figures/cap6_figures.py
  run "thesis_figures"     $PY analysis/figures/make_figures.py \
    --only communities curves floors problem side_effects
  # (hardness and sr_nmi were dropped from that list 2026-10-02: neither figure is
  # included in the thesis.)
}

# ── episode budgets ──────────────────────────────────────────────────────────
# Calibrated on this machine. Small graphs converge long before 8000 episodes
# (vote/louvain reaches its plateau by ~500), so the extra episodes buy nothing
# there -- the number that matters is whether the VALIDATION CURVE has flattened,
# not the wall-clock. Where the hypothesis is genuinely large -- the generalist,
# over graphs x detectors x tau -- the long run is warranted and is set higher.
# Set from the measured cost table above, not by taste.
EPISODES="${EPISODES:-8000}"             # small graphs: 3-10 min a run
MED_EPISODES="${MED_EPISODES:-4000}"     # email/polblogs: 0.6-1.1 s an episode
HEAVY_EPISODES="${HEAVY_EPISODES:-3000}" # polblogs in the budget demo
GEN_EPISODES="${GEN_EPISODES:-8000}"     # MEASURED, not assumed. 30000 was tried:
                                         # seed 0 went held-out HE 0.592 (ep 1216)
                                         # -> 0.603 (ep 30000), seed 1 PEAKED at
                                         # ep 6080 and drifted down. ~95 % of the
                                         # run bought nothing. A larger hypothesis
                                         # space (graphs x detectors x tau) did not
                                         # mean a longer learning curve.
EVAL_STEPS="${EVAL_STEPS:-300}"
# fb-75 is 217k edges: one FastGreedy detection is 1.45 s there, so the external
# grid gets a smaller episode count on it than on the small graphs. It buys the
# SIZE axis, not a precise estimate.
EXT_BIG_EVAL_STEPS="${EXT_BIG_EVAL_STEPS:-15}"
# Partial-information probe: 200 nodes at per-node sd ~0.33 is a +/-0.046
# half-width on HE, which is well inside the effect this probe is looking for
# (losing access to the detection algorithm roughly halves HE).
PARTIAL_NODES="${PARTIAL_NODES:-200}"
# Total-overlap goal: ~4x the per-episode cost of the default overlapping goal, and
# flat long before this. 8000 x 2 graphs x 3 seeds would be 4-5 h for no extra signal.
OVERLAP_ALL_EPISODES="${OVERLAP_ALL_EPISODES:-3000}"
# Transfer destinations are priced by DETECTION cost x horizon, not by node
# count. Measured per 300-episode cell: vote-scale seconds, ca-grqc/p2p/email
# minutes, fb-ego 3.8 HOURS. The episode count scales down to match so that one
# expensive destination cannot eat the run.
MED_EVAL_STEPS="${MED_EVAL_STEPS:-150}"
BIG_EVAL_STEPS="${BIG_EVAL_STEPS:-60}"
SEED="${SEED:-42}"
MAIN_SEEDS="${MAIN_SEEDS:-0 1 2 3 4 5 6 7}"
# Pilot sizes: small enough to watch, large enough that a broken pipe shows up.
PILOT_EPISODES="${PILOT_EPISODES:-1500}"
PILOT_EVAL_STEPS="${PILOT_EVAL_STEPS:-100}"
PILOT_COST_NODES="${PILOT_COST_NODES:-60}"
JOBS_USER="$JOBS"

# ── go ───────────────────────────────────────────────────────────────────────
echo "run dir : $RUN_DIR"
echo "jobs    : $JOBS"
echo "stages  : ${selected[*]}"
echo "episodes: single=$EPISODES medium=$MED_EPISODES generalist=$GEN_EPISODES eval=$EVAL_STEPS"
START=$(date +%s)

for s in "${selected[@]}"; do
  if is_done "$s"; then log "SKIP $s (already done in this run dir)"; continue; fi
  log "$s -- ${STAGE_DESC[$s]:-}"
  case "$s" in
    pilot)             stage_pilot ;;
    triage)            stage_triage ;;
    train-main)        stage_train_main ;;
    train-iterations)  stage_train_iterations ;;
    train-reward)      stage_train_reward ;;
    train-generalist)  stage_train_generalist ;;
    train-transfer)    stage_train_transfer ;;
    train-objectives)  stage_train_objectives ;;
    train-capacity)    stage_train_capacity ;;   # optional, by name only
    train-features)    stage_train_features ;;
    train-encoders)    stage_train_encoders ;;
    train-budget-demo) stage_train_budget_demo ;;
    train-overlapping) stage_train_overlapping ;;
    train-fb75)        stage_train_fb75 ;;
    eval)              stage_eval ;;
    heldout-detectors) stage_heldout_detectors ;;
    external)          stage_external ;;
    published)         stage_published ;;
    partial-info)      stage_partial_info ;;
    cost)              stage_cost ;;
    heuristics)        stage_heuristics ;;
    reports)           stage_reports ;;
    *) echo "unknown stage: $s" >&2 ;;
  esac
  mark_done "$s"
done

TOTAL=$(( $(date +%s) - START ))
log "finished in $((TOTAL/3600))h $(((TOTAL%3600)/60))m"
if [[ -s "$SUMMARY" ]]; then
  printf '\n%-38s %-8s %s\n' TASK STATUS TIME
  awk -F'\t' '{printf "%-38s %-8s %s\n", $1, $2, $3}' "$SUMMARY"
  fails=$(awk -F'\t' '$2=="FAILED"' "$SUMMARY" | wc -l)
  printf '\n%s task(s) failed.\n' "$fails"
fi
echo
echo "Logs: $RUN_DIR/   Tables: outputs/analysis/   Ask Claude to review the results."
