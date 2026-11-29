"""
GatedDualActorCritic — simplified dual-actor network with a learned mode gate.

Changes vs DualActorCritic
--------------------------
1. Learned mode gate: a small head on [target_emb ‖ mean_graph_emb ‖ context]
   outputs 2 logits (ADD / REMOVE). The policy is factored as
       π(mode, node | s) = π_gate(mode | s) · π_mode(node | s)
   so the agent *chooses* whether to add or remove each step, instead of the
   environment forcing REMOVE-first. This is the decision the dual-actor
   architecture was built for.

2. Single critic (was two). V(s) is a state function; which mode is active is
   inferable from the node features, and splitting the critic halved the data
   each one saw.

3. Smaller encoder: 2 GATv2 layers (was 3), default hidden 128 (was 256),
   no edge_dim (edge weights were the constant 1.0 — those attention
   parameters trained on a constant), dropout 0 by default (dropout at
   action-sampling time corrupts the log-probs the PPO ratio is built from).

4. Mean pooling in the critic (was attention pooling) — one less mechanism,
   no measured benefit at this graph scale.

The discriminative features (Jaccard, common neighbours, external density) are
already precomputed inputs; the GNN only needs light context aggregation, and
2 hops covers "my neighbours' community composition".

Mode index convention: MODE_ADD = 0, MODE_REMOVE = 1 (positions in the gate's
logit vector; distinct from the env constants ADD=1 / REMOVE=2).
"""

import torch
import torch.nn as nn
from torch_geometric.nn import GATConv, GATv2Conv, GCNConv, SAGEConv, global_mean_pool

from src.agent.actor_critic.actor import ActorNetwork

MODE_ADD    = 0
MODE_REMOVE = 1

# Architecture variants (the Single vs Dual comparison; docs/methods/README.md §8). All
# three share reward, features and PPO recipe, so a difference between them
# isolates the ARCHITECTURE.
#
#   "gated-dual"   π(mode,node) = π_gate(mode)·π_mode(node) — the contribution
#   "dual-forced"  same network, but the env forces REMOVE until exhausted
#                  (mode_order="remove_first"); the gate never gets a choice
#   "single"       ONE node head, no gate: π(node) is a single softmax over the
#                  union of candidates. This loses nothing in expressiveness —
#                  the ADD and REMOVE candidate sets are disjoint (outside vs
#                  inside C_i) so the action type is a deterministic function of
#                  the chosen node (see GraphEnvironment.apply_action) — but it
#                  ties "which operation" to "which node" in one distribution.
ARCHITECTURES = ("gated-dual", "dual-forced", "single")

# Message-passing layer. GATv2 is the default; GAT (v1, static attention), GCN
# and SAGE are the ablation.
ENCODERS = ("gatv2", "gat", "gcn", "sage")


class GatedGNNEncoder(nn.Module):
    """GATv2Conv → LayerNorm → ELU (× num_layers), residual from layer 2 on."""

    def __init__(self, state_dim: int, hidden_size: int, num_layers: int = 2,
                 heads: int = 4, dropout: float = 0.0, edge_dim: int = None,
                 encoder: str = "gatv2"):
        super().__init__()
        if encoder not in ENCODERS:
            raise ValueError(f"encoder must be one of {ENCODERS}, got {encoder!r}")
        self.num_layers = num_layers
        self.encoder_kind = encoder
        # Only the attention encoders consume edge attributes; GCN/SAGE ignore
        # them, so the intra-community edge flag is unavailable in those ablations.
        self.uses_edge_attr = encoder in ("gatv2", "gat") and edge_dim is not None
        self.convs = nn.ModuleList()
        self.norms = nn.ModuleList()

        def make(in_dim):
            if encoder == "gatv2":
                return GATv2Conv(in_dim, hidden_size // heads, heads=heads,
                                 dropout=dropout, edge_dim=edge_dim)
            if encoder == "gat":
                return GATConv(in_dim, hidden_size // heads, heads=heads,
                               dropout=dropout, edge_dim=edge_dim)
            if encoder == "gcn":
                return GCNConv(in_dim, hidden_size)
            return SAGEConv(in_dim, hidden_size)

        self.convs.append(make(state_dim))
        self.norms.append(nn.LayerNorm(hidden_size))
        for _ in range(num_layers - 1):
            self.convs.append(make(hidden_size))
            self.norms.append(nn.LayerNorm(hidden_size))

        self.activation = nn.ELU()

    def forward(self, x: torch.Tensor, edge_index: torch.Tensor,
                edge_attr: torch.Tensor = None) -> torch.Tensor:
        for i, (conv, norm) in enumerate(zip(self.convs, self.norms)):
            h = conv(x, edge_index, edge_attr) if self.uses_edge_attr \
                else conv(x, edge_index)
            h = norm(h)
            if i < self.num_layers - 1:
                h = self.activation(h)
            x = h + x if i >= 1 else h
        return x


class GatedDualActorCritic(nn.Module):

    def __init__(self, state_dim: int, hidden_size: int = 128, num_layers: int = 2,
                 heads: int = 4, dropout: float = 0.0, context_dim: int = 3,
                 edge_dim: int = None, arch: str = "gated-dual",
                 encoder: str = "gatv2"):
        super().__init__()
        if arch not in ARCHITECTURES:
            raise ValueError(f"arch must be one of {ARCHITECTURES}, got {arch!r}")
        self.context_dim = context_dim
        self.arch = arch
        # "dual-forced" is the same network as "gated-dual" — the difference is
        # the env's action ordering (mode_order="remove_first"), applied by the
        # trainer's masks, so only "single" changes the module layout here.
        self.single = arch == "single"
        self.encoder = GatedGNNEncoder(state_dim, hidden_size, num_layers, heads,
                                       dropout, edge_dim=edge_dim, encoder=encoder)

        self.actor_add = ActorNetwork(hidden_size=hidden_size, dropout=dropout)
        # single: ONE head scores every candidate; the two names alias the same
        # module so every call site stays unchanged and the parameter count is
        # honestly one actor's worth (it feeds the network-size appendix).
        self.actor_remove = self.actor_add if self.single else \
            ActorNetwork(hidden_size=hidden_size, dropout=dropout)

        gate_in = hidden_size * 2 + context_dim
        self.mode_gate = None if self.single else nn.Sequential(
            nn.Linear(gate_in, hidden_size // 2),
            nn.ELU(),
            nn.Linear(hidden_size // 2, 2),
        )
        self.critic = nn.Sequential(
            nn.Linear(gate_in, hidden_size),
            nn.ELU(),
            nn.Linear(hidden_size, 1),
        )

    def num_parameters(self) -> int:
        return sum(p.numel() for p in self.parameters() if p.requires_grad)

    def forward(self, x, edge_index, target_node: int, context=None,
                edge_attr=None):
        """
        Returns
        -------
        mode_logits   : [2]  gate logits, index MODE_ADD / MODE_REMOVE
                             (None for arch="single" — there is no gate)
        add_logits    : [N]  per-node ADD scores
        remove_logits : [N]  per-node REMOVE scores
        value         : []   state value

        edge_attr: optional [E, edge_dim] (e.g. the intra-community flag from
        GraphEnvironmentV2Features); requires edge_dim set at construction.
        """
        h = self.encoder(x, edge_index, edge_attr)

        graph_emb  = h.mean(dim=0)
        target_emb = h[target_node]
        if context is None:
            context = torch.zeros(self.context_dim, device=h.device)
        state_emb = torch.cat([target_emb, graph_emb, context.to(h.device)], dim=0)

        mode_logits   = None if self.single else self.mode_gate(state_emb)
        add_logits    = self.actor_add(h, target_node)
        remove_logits = add_logits if self.single else self.actor_remove(h, target_node)
        value         = self.critic(state_emb).squeeze()

        return mode_logits, add_logits, remove_logits, value

    def forward_batch(self, x, edge_index, batch, target_index, context,
                      edge_attr=None, num_graphs: int = None):
        """Batched twin of forward() over a PyG Batch of B independent graphs.

        One encoder pass for the whole minibatch instead of B passes; the PPO
        update is otherwise identical (see GatedPPOTrainer._update).

        x, edge_index, edge_attr : the Batch's concatenated tensors
        batch        : [sum_N] graph id per node
        target_index : [B] GLOBAL index of each graph's target node
        context      : [B, context_dim] (or None)

        Returns mode_logits [B,2], add_logits [sum_N], remove_logits [sum_N],
        value [B]. The per-node logits stay FLAT — the caller densifies them
        with torch_geometric.utils.to_dense_batch, because only it knows the
        action masks that go with them.
        """
        h = self.encoder(x, edge_index, edge_attr)
        b = num_graphs if num_graphs is not None else int(batch.max()) + 1

        graph_emb = global_mean_pool(h, batch, size=b)          # [B, H]
        target_emb = h[target_index]                            # [B, H]
        if context is None:
            context = torch.zeros(b, self.context_dim, device=h.device)
        state_emb = torch.cat([target_emb, graph_emb, context.to(h.device)], dim=1)

        mode_logits   = None if self.single else self.mode_gate(state_emb)  # [B,2]
        add_logits    = self.actor_add.forward_batch(h, target_index, batch)
        remove_logits = add_logits if self.single else \
            self.actor_remove.forward_batch(h, target_index, batch)
        value         = self.critic(state_emb).squeeze(-1)      # [B]

        return mode_logits, add_logits, remove_logits, value
