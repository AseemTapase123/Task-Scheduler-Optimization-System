"""
Module: task_model
Defines the core data model representing an individual task unit within the system.
"""

class Task:
    def __init__(self, task_id: str, priority: int, deadline: int, burst_time: int, profit: int):
        """
        Initializes a Task instance.
        
        :param task_id: Unique string identifier for the task.
        :param priority: Integer tier (lower values signify higher importance, e.g., 1 is critical).
        :param deadline: The absolute time step by which this task must finish execution.
        :param burst_time: Continuous CPU time units required to run the job to completion.
        :param profit: Financial or strategic value gained if completed before the deadline.
        """
        self.task_id = task_id
        self.priority = int(priority)
        self.deadline = int(deadline)
        self.burst_time = int(burst_time)
        self.profit = int(profit)
        
    def validate(self) -> bool:
        """
        Runs programmatic sanity validation checks against the structural attributes.
        :return: True if attributes are logical, False otherwise.
        """
        if self.deadline <= 0 or self.burst_time <= 0 or self.profit < 0:
            return False
        return True

    def __repr__(self):
        return f"[Task {self.task_id} | P: {self.priority} | DL: {self.deadline} | BT: {self.burst_time} | Profit: ${self.profit}]"