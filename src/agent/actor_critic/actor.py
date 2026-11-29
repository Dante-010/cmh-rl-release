from torch import nn
import torch

class ActorNetwork(nn.Module):
    def __init__(self, hidden_size: int, dropout: float, mlp_hidden_size: int = None):
        super().__init__()
        mlp_hidden_size = mlp_hidden_size if mlp_hidden_size else hidden_size
        
        # Split the linear layer to handle inputs separately (Efficiency optimization)
        self.lin_node = nn.Linear(hidden_size, mlp_hidden_size)
        self.lin_target = nn.Linear(hidden_size, mlp_hidden_size, bias=False) # Bias handled by lin_node
        
        self.scorer_head = nn.Sequential(
            nn.ELU(),
            nn.Dropout(dropout),
            nn.Linear(mlp_hidden_size, 1)
        )

    def forward(self, node_embs: torch.Tensor, target_node: int):
        # node_embs: [N, H]
        target_emb = node_embs[target_node] # [H]
        
        # 1. Project both separately
        h_nodes = self.lin_node(node_embs)   # [N, H_mlp]
        h_target = self.lin_target(target_emb) # [H_mlp]
        
        # 2. Broadcast sum (equivalent to concatenating and passing through linear)
        # This acts like: Linear(cat(u, v)) = W_1*u + W_2*v + b
        combined = h_nodes + h_target.unsqueeze(0) # [N, H_mlp]
        
        # 3. Score. Out-of-place, like forward_batch: an in-place write on a
        # tensor that carries grad_fn is only safe because this path always runs
        # under torch.no_grad() during rollout collection, and that is an
        # invariant nobody should have to know to reuse this method.
        logits = self.scorer_head(combined).squeeze(-1) # [N]
        return logits.index_fill(
            0, torch.tensor([target_node], device=logits.device), float("-inf"))

    def forward_batch(self, node_embs: torch.Tensor, target_index: torch.Tensor,
                      batch: torch.Tensor):
        """Batched twin of forward().

        node_embs    : [sum_N, H]  node embeddings of a PyG Batch
        target_index : [B]         GLOBAL index of each graph's target node
        batch        : [sum_N]     graph id of every node

        Returns [sum_N] logits, target positions set to -inf (as in forward()).
        Out-of-place so autograd sees no in-place write on a batched tensor.
        """
        h_nodes = self.lin_node(node_embs)                       # [sum_N, H_mlp]
        h_target = self.lin_target(node_embs[target_index])      # [B, H_mlp]
        combined = h_nodes + h_target[batch]                     # [sum_N, H_mlp]
        logits = self.scorer_head(combined).squeeze(-1)          # [sum_N]
        return logits.index_fill(0, target_index, float("-inf"))
