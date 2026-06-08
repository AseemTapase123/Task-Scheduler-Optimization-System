"""
Module: priority_queue
Implements a clean Max-Heap wrapper abstraction utilizing Python's native heapq module.
"""
import heapq
from src.task_model import Task

class MaxPriorityQueue:
    def __init__(self):
        """
        Initializes an empty list structure to back the binary heap layout.
        """
        self._heap = []

    def push(self, task: Task):
        """
        Inserts a Task object safely into the heap structure.
        We push a tuple where the primary sort key is negated profit (-task.profit).
        This forces Python's default Min-Heap to behave like a Max-Heap.
        """
        # Primary key: negated profit. Secondary tie-breaker: deadline (earlier is preferred).
        heapq.heappush(self._heap, (-task.profit, task.deadline, task.task_id, task))

    def pop(self) -> Task:
        """
        Extracts and returns the task element holding highest structural profit priority value.
        :return: Task instance with max profit.
        """
        if self.is_empty():
            raise IndexError("Invocation error: Attempted pop operation on an empty MaxPriorityQueue.")
        negated_profit, deadline, t_id, task_obj = heapq.heappop(self._heap)
        return task_obj

    def is_empty(self) -> bool:
        """
        Evaluates queue empty metrics.
        :return: Boolean flag indicating heap status.
        """
        return len(self._heap) == 0

    def size(self) -> int:
        """
        Calculates active item count.
        :return: Count of elements currently in the heap.
        """
        return len(self._heap)