"""
Module: scheduler_engine
Implements the core Greedy Algorithmic scheduling runtime logic.
"""
from typing import List, Dict, Any, Tuple
from src.task_model import Task
from src.priority_queue import MaxPriorityQueue

class TaskSchedulerEngine:
    def __init__(self, tasks: List[Task]):
        """
        Initializes the optimization engine with a list of tasks.
        """
        self.all_tasks = [t for t in tasks if t.validate()]
        self.scheduled_sequence: List[Tuple[Task, int, int]] = [] # Stores (Task, StartTime, EndTime)
        self.missed_tasks: List[Task] = []
        
    def execute_greedy_scheduling(self) -> Dict[str, Any]:
        """
        Executes a deadline-aware greedy scheduling algorithm.
        Sorts the base pool by deadline, then utilizes a Max-Heap to dynamically
        select the most profitable tasks at each time step.
        """
        # 1. Sort all incoming tasks based on their deadlines (Earliest Deadline First foundation)
        sorted_tasks = sorted(self.all_tasks, key=lambda x: x.deadline)
        
        max_heap = MaxPriorityQueue()
        current_time = 0
        task_idx = 0
        total_tasks = len(sorted_tasks)
        
        # Keep processing as long as there are tasks to schedule or tasks pending in the heap
        while task_idx < total_tasks or not max_heap.is_empty():
            # Ingest all available tasks that have arrived or can be run at the current time
            while task_idx < total_tasks and sorted_tasks[task_idx].deadline >= current_time + sorted_tasks[task_idx].burst_time:
                # Previewing time check to ensure it's theoretically executable
                max_heap.push(sorted_tasks[task_idx])
                task_idx += 1
                
            if max_heap.is_empty():
                # If no tasks are runnable at this exact time step, advance the clock to the next task's timeline
                if task_idx < total_tasks:
                    # Fast-forward clock to prevent idle looping
                    if current_time < sorted_tasks[task_idx].deadline:
                        # If a gap exists, catch up to the next available task's potential starting frame
                        current_time = max(current_time, sorted_tasks[task_idx].deadline - sorted_tasks[task_idx].burst_time)
                        if current_time < 0: 
                            current_time = 0
                    else:
                        current_time += 1
                else:
                    break
                continue
                
            # Greedy Choice: Extract the task that yields the absolute maximum profit
            current_job = max_heap.pop()
            
            # Double check deadline window validity before committing execution resources
            if current_time + current_job.burst_time <= current_job.deadline:
                start_time = current_time
                end_time = current_time + current_job.burst_time
                self.scheduled_sequence.append((current_job, start_time, end_time))
                current_time = end_time
            else:
                self.missed_tasks.append(current_job)
                
        # Capture any remaining elements left stranded inside heap that couldn't fit deadlines
        while not max_heap.is_empty():
            self.missed_tasks.append(max_heap.pop())
            
        # Post-execution review: identify tasks from the sorted list that were never evaluated
        # because the timeline moved past their deadlines.
        scheduled_ids = {item[0].task_id for item in self.scheduled_sequence}
        missed_ids = {m.task_id for m in self.missed_tasks}
        
        for t in sorted_tasks:
            if t.task_id not in scheduled_ids and t.task_id not in missed_ids:
                self.missed_tasks.append(t)
                
        return self.generate_performance_metrics()

    def generate_performance_metrics(self) -> Dict[str, Any]:
        """
        Aggregates statistical KPIs from the scheduling results.
        """
        total_profit_earned = sum(item[0].profit for item in self.scheduled_sequence)
        total_potential_profit = sum(t.profit for t in self.all_tasks)
        total_burst_executed = sum(item[0].burst_time for item in self.scheduled_sequence)
        
        profit_achievement_ratio = (total_profit_earned / total_potential_profit * 100) if total_potential_profit > 0 else 0.0
        success_rate = (len(self.scheduled_sequence) / len(self.all_tasks) * 100) if len(self.all_tasks) > 0 else 0.0
        
        return {
            "total_tasks": len(self.all_tasks),
            "scheduled_count": len(self.scheduled_sequence),
            "missed_count": len(self.missed_tasks),
            "profit_earned": total_profit_earned,
            "lost_profit": total_potential_profit - total_profit_earned,
            "profit_efficiency_pct": round(profit_achievement_ratio, 2),
            "success_rate_pct": round(success_rate, 2),
            "total_cpu_runtime": total_burst_executed
        }