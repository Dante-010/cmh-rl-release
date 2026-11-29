"""Graph environments, separated by behavior.

base: shared graph loading/state and legacy action ordering.
full: corrected full-graph environment (GraphEnvironmentV2).
local: subgraph episodes and global verification (GraphEnvironmentV3).
community_features: optional community-aware feature ablations.

All four are used; class names are retained for experiment/checkpoint compatibility.
"""
