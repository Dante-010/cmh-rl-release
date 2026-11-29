"""Module for community detection algorithms"""
from enum import Enum
from typing import List


class DetectionAlgorithmsNames(Enum):
    """Crisp and overlapping community detection algorithm names."""
    LOUV    = "louvain"
    WALK    = "walktrap"
    GRE     = "greedy"
    INF     = "infomap"
    LAB     = "label_propagation"
    EIG     = "eigenvector"
    BTW     = "edge_betweenness"
    SPIN    = "spinglass"
    OPT     = "optimal"
    SCD     = "scalable_community_detection"
    BIGCLAM = "bigclam"
    SLPA    = "slpa"
    DEMON   = "demon"

from cdlib import algorithms
import cdlib

import os
import random
import networkx as nx
import igraph as ig
import matplotlib.pyplot as plt

plt.style.use("default")

# Louvain (community_multilevel) and label_propagation are stochastic, and
# igraph's C core has its OWN random number generator — separate from
# Python's `random`/`numpy.random`. Seeding those in the calling script
# (train.py etc.) does NOTHING to igraph's internal draws unless igraph is
# told to draw from Python's `random` module instead of its own default
# Mersenne Twister (seeded from OS entropy at import time). This redirects it
# once, at import time, for every script that imports this module — so a
# later `random.seed(seed)` in the entry-point script also fixes Louvain's
# and label_propagation's partition. Without this, two runs of the same
# `--seed` on a Louvain cell were NOT reproducible, silently.
try:
    ig.set_random_number_generator(random)
except AttributeError:  # pragma: no cover - defensive, older igraph builds
    import warnings
    warnings.warn(
        "igraph.set_random_number_generator is unavailable in this igraph "
        "build; Louvain/label_propagation runs will NOT be reproducible "
        "across processes even with a fixed --seed.", RuntimeWarning)


class CommunityDetectionAlgorithm(object):
    def __init__(self, alg_name: str) -> None:
        self.alg_name = alg_name

    # ── overlapping algorithm names ───────────────────────────────────────────
    _OVERLAPPING = {"bigclam", "slpa", "demon"}

    @property
    def is_overlapping(self) -> bool:
        return self.alg_name in self._OVERLAPPING

    def compute_community(self, graph: ig.Graph, args: dict = None) -> cdlib.NodeClustering:
        """
        Accepts an ig.Graph.  Crisp algorithms call igraph directly (fast).
        Overlapping algorithms convert to networkx and use cdlib.
        """
        da = DetectionAlgorithmsNames

        # ── Crisp algorithms (igraph native) ──────────────────────────────────
        if self.alg_name == da.LOUV.value:
            cluster = graph.community_multilevel(**(args or {}))
        elif self.alg_name == da.WALK.value:
            cluster = graph.community_walktrap(**(args or {})).as_clustering()
        elif self.alg_name == da.GRE.value:
            cluster = graph.community_fastgreedy(**(args or {})).as_clustering()
        elif self.alg_name == da.LAB.value:
            cluster = graph.community_label_propagation(**(args or {}))
        # Held-out detectors for the generalist (never in a training pool,
        # 2026-10-17): Infomap optimises the map equation, not modularity;
        # leading eigenvector is modularity's spectral relaxation, deterministic.
        elif self.alg_name == da.INF.value:
            cluster = graph.community_infomap(**(args or {}))
        elif self.alg_name == da.EIG.value:
            # igraph's default ARPACK iteration cap fails to converge on pow
            # ("No eigenvalues to sufficient accuracy"); 100k converges there.
            opts = ig.ARPACKOptions()
            opts.maxiter = 100000
            cluster = graph.community_leading_eigenvector(arpack_options=opts,
                                                          **(args or {}))

        # ── Overlapping algorithms (cdlib, requires networkx) ─────────────────
        elif self.alg_name == da.BIGCLAM.value:
            nx_g = self._to_networkx(graph)
            return algorithms.big_clam(nx_g, **(args or {}))
        elif self.alg_name == da.SLPA.value:
            nx_g = self._to_networkx(graph)
            return algorithms.slpa(nx_g, **(args or {}))
        elif self.alg_name == da.DEMON.value:
            nx_g = self._to_networkx(graph)
            # epsilon 0.5, not 0.25. Measured on the small real graphs, 0.25
            # merges nearly everything into one or two giant communities —
            # words: 1 community of 79; celegans: 2 of ~275 out of 297 — which
            # makes "hide from your community" vacuous. At 0.5 the output is
            # usable: football 12 communities (sizes 20/19/19/18) with 60 of 115
            # nodes in more than one; polb 4 communities with 20 multi-members.
            kwargs = {"epsilon": 0.5}
            kwargs.update(args or {})
            return algorithms.demon(nx_g, **kwargs)

        else:
            raise ValueError(f"Unknown algorithm: '{self.alg_name}'")

        return self.vertexcluster_to_list(cluster)

    def vertexcluster_to_list(self, cluster: ig.VertexClustering) -> cdlib.NodeClustering:
        return cdlib.NodeClustering([list(c) for c in cluster], cluster.graph)

    @staticmethod
    def _to_networkx(graph: ig.Graph) -> nx.Graph:
        """Lightweight igraph → networkx conversion for cdlib overlapping algorithms."""
        nx_g = nx.Graph()
        nx_g.add_nodes_from(range(graph.vcount()))
        nx_g.add_edges_from(graph.get_edgelist())
        return nx_g

    def plot_graph(self) -> plt:
        """Plot the graph using iGraph

        Returns
        ---------
        plot: plt
            The plot of the graph

        """
        # fig, ax = plt.subplots(figsize=(10, 10))
        plot = ig.plot(
            self.ig_graph,
            mark_groups=True,
            vertex_size=20,
            edge_color="black",
            vertex_label=[v.index for v in self.ig_graph.vs],
            bbox=(0, 0, 500, 500),
            # target=ax,
        )
        return plot

    def compute_louv(self, graph: ig.Graph, args_louv: dict) -> List[List[int]]:
        """
        Compute the Louvain community detection algorithm

        Parameters
        ----------
        graph : ig.Graph
            The graph to be clustered
        args_louv : dict
            The arguments for the Louvain algorithm

        Returns
        ----------
        List[List[int]]
            list of list of vertices in each cluster
        """
        if args_louv is None:
            louv = graph.community_multilevel()
        else:
            louv = graph.community_multilevel(**args_louv)
        return self.vertexcluster_to_list(louv)

    def compute_walk(self, graph: ig.Graph, args_walk: dict) -> List[List[int]]:
        """
        Compute the Walktrap community detection algorithm

        Parameters
        ----------
        graph : ig.Graph
            The graph to be clustered
        args_walk : dict
            The arguments for the Walktrap algorithm

        Returns
        ----------
        List[List[int]]
            list of list of vertices in each cluster
        """
        if args_walk is None:
            walk = graph.community_walktrap()
        else:
            walk = graph.community_walktrap(**args_walk)
        # Need to be converted to VertexClustering object
        return self.vertexcluster_to_list(walk.as_clustering())

    def compute_gre(self, graph: ig.Graph, args_gre: dict) -> List[List[int]]:
        """
        Compute the Greedy community detection algorithm

        Parameters
        ----------
        graph : ig.Graph
            The graph to be clustered
        args_greed : dict
            The arguments for the Greedy algorithm

        Returns
        ----------
        List[List[int]]
            list of list of vertices in each cluster
        """
        if args_gre is None:
            greed = graph.community_fastgreedy()
        else:
            greed = graph.community_fastgreedy(**args_gre)
        # Need to be converted to VertexClustering object
        return self.vertexcluster_to_list(greed.as_clustering())

    def compute_inf(self, graph: ig.Graph, args_infomap: dict) -> List[List[int]]:
        """
        Compute the Infomap community detection algorithm

        Parameters
        ----------
        graph : ig.Graph
            The graph to be clustered
        args_infomap : dict
            The arguments for the Infomap algorithm

        Returns
        ----------
        List[List[int]]
            list of list of vertices in each cluster
        """
        if args_infomap is None:
            infomap = graph.community_infomap()
        else:
            infomap = graph.community_infomap(**args_infomap)
        return self.vertexcluster_to_list(infomap)

    def compute_lab(self, graph: ig.Graph, args_lab: dict) -> List[List[int]]:
        """
        Compute the Label Propagation community detection algorithm

        Parameters
        ----------
        graph : ig.Graph
            The graph to be clustered
        args_lab : dict
            The arguments for the Label Propagation algorithm

        Returns
        ----------
        List[List[int]]
            list of list of vertices in each cluster
        """
        if args_lab is None:
            lab = graph.community_label_propagation()
        else:
            lab = graph.community_label_propagation(**args_lab)
        return self.vertexcluster_to_list(lab)

    def compute_eig(self, graph: ig.Graph, args_eig: dict) -> List[List[int]]:
        """
        Compute the Eigenvector community detection algorithm

        Parameters
        ----------
        graph : ig.Graph
            The graph to be clustered
        args_eig : dict
            The arguments for the Eigenvector algorithm

        Returns
        ----------
        List[List[int]]
            list of list of vertices in each cluster
        """
        if args_eig is None:
            eig = graph.community_leading_eigenvector()
        else:
            eig = graph.community_leading_eigenvector(**args_eig)
        return self.vertexcluster_to_list(eig)

    def compute_btw(self, graph: ig.Graph, args_btw: dict) -> List[List[int]]:
        """
        Compute the Edge Betweenness community detection algorithm

        Parameters
        ----------
        graph : ig.Graph
            The graph to be clustered
        args_btw : dict
            The arguments for the Betweenness algorithm

        Returns
        ----------
        List[List[int]]
            list of list of vertices in each cluster
        """
        if btw is None:
            btw = graph.community_edge_betweenness()
        else:
            btw = graph.community_edge_betweenness(**args_btw)
        # Need to be converted to VertexClustering object
        return self.vertexcluster_to_list(btw.as_clustering())

    def compute_spin(self, graph: ig.Graph, args_spin: dict) -> List[List[int]]:
        """
        Compute the Spin Glass community detection algorithm

        Parameters
        ----------
        graph : ig.Graph
            The graph to be clustered
        args_spin : dict
            The arguments for the Spin Glass algorithm

        Returns
        ----------
        List[List[int]]
            list of list of vertices in each cluster
        """
        if args_spin is None:
            spin = graph.community_spinglass()
        else:
            spin = graph.community_spinglass(**args_spin)
        return self.vertexcluster_to_list(spin)

    def compute_opt(self, graph: ig.Graph, args_opt: dict) -> List[List[int]]:
        """
        Compute the Optimal community detection algorithm

        Parameters
        ----------
        graph : ig.Graph
            The graph to be clustered
        args_opt : dict
            The arguments for the Optimal algorithm

        Returns
        ----------
        List[List[int]]
            list of list of vertices in each cluster
        """
        if args_opt is None:
            opt = graph.community_optimal_modularity()
        else:
            opt = graph.community_optimal_modularity(**args_opt)
        return self.vertexcluster_to_list(opt)

    def compute_scd(self, graph: ig.Graph) -> List[List[int]]:
        """
        Compute the Surprise community detection algorithm

        Parameters
        ----------
        graph : ig.Graph
            The graph to be clustered

        Returns
        ----------
        List[List[int]]
            list of list of vertices in each cluster
        """
        # Write the graph to a text file
        self.write_graph_to_file(graph, "output.txt")
        # Execute SCD algorithm from the git submodule
        os.system("./../src/SCD/build/scd -f output.txt")
        result_list = self.read_data_from_file("communities.dat")
        return result_list

    @staticmethod
    def write_graph_to_file(graph: ig.Graph, file_path: str) -> None:
        """
        Write the graph to a text file, where each line is an
        edge in the graph.

        Parameters
        ----------
        graph : ig.Graph
            Graph object to write to file
        file_path : str
            file path of the output file
        """
        with open(file_path, "w", encoding="utf-8") as file:
            for edge in graph.get_edgelist():
                # To ensure we don't duplicate edges (x, y) and (y, x)
                if edge[0] < edge[1]:
                    file.write(f"{edge[0]} {edge[1]}\n")

    @staticmethod
    def read_data_from_file(file_path: str) -> List[List[int]]:
        """
        Read data from file and return a list of lists, where each row list of
        nodes is a community.

        Parameters
        ----------
        file_path : str
            File path to the data file.

        Returns
        -------
        List[List[int]]
            List of lists, where each row list of nodes is a community.
        """
        data_list = []
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                numbers = [int(num) for num in line.strip().split()]
                data_list.append(numbers)
        return data_list


'''
class CommunityDetectionAlgorithm(object):
    """Class for the community detection algorithms using CDLIB"""
    def __init__(self, alg_name: str) -> None:
        """
        Initialize the DetectionAlgorithm object
        
        Parameters
        ----------
        alg_name : str
            The name of the algorithm
        """
        self.alg_name = alg_name
    
    def compute_community(self, graph: nx.Graph) -> cdlib.NodeClustering:
        """Compute the community partition of the graph

        Parameters
        ----------
        graph : nx.Graph
            Input graph

        Returns
        -------
        cdlib.NodeClustering
            Cdlib NodeClustering object
        """
        # Rename DetectionAlgorithms Enum to da for convenience
        da = DetectionAlgorithmsNames
        # Choose the algorithm
        if self.alg_name == da.LOUV.value:
            return algorithms.louvain(graph)
        elif self.alg_name == da.WALK.value:
            return algorithms.walktrap(graph)
        elif self.alg_name == da.GRE.value:
            return algorithms.greedy_modularity(graph)
        elif self.alg_name == da.INF.value:
            return algorithms.infomap(graph)
        elif self.alg_name == da.LAB.value:
            # ! Return a EdgeClustering object
            return algorithms.label_propagation(graph)
        elif self.alg_name == da.EIG.value:
            return algorithms.eigenvector(graph)
        # elif self.alg_name == da.BTW.value:
        #     return self.compute_btw(graph, args)
        elif self.alg_name == da.SPIN.value:
            return algorithms.spinglass(graph)
        # elif self.alg_name == da.OPT.value:
        #    return self.compute_opt(graph, args)
        # elif self.alg_name == da.SCD.value:
        #    return self.compute_scd(graph)
        else:
            raise ValueError('Invalid algorithm name')
'''


if __name__ == "__main__":
    # Create a graph
    g = nx.karate_club_graph()
    # Create an instance of the class, and choose the algorithm
    alg = CommunityDetectionAlgorithm(DetectionAlgorithmsNames.WALK.value)
    # Compute the communities
    comms = alg.compute_community(g)
    # Print the communities
    print(comms)
