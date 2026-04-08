from dataclasses import dataclass, field
import time


@dataclass
class SearchStats:
    nodes_explored: int = 0
    pruned_branches: int = 0
    max_depth_reached: int = 0
    evaluation_score: float = 0.0
    computation_time: float = 0.0
    algorithm: str = ""
    depth_limit: int = 0
    principal_variation: list = field(default_factory=list)

    _start_time: float = field(default_factory=time.time, repr=False)

    def start_timer(self):
        self._start_time = time.time()

    def stop_timer(self):
        self.computation_time = time.time() - self._start_time

    def reset(self):
        self.nodes_explored = 0
        self.pruned_branches = 0
        self.max_depth_reached = 0
        self.evaluation_score = 0.0
        self.computation_time = 0.0
        self.principal_variation = []
