"""
Main Entry Point Module for the Task Scheduler Optimization System.
Provides a rich command-line user menu interface.
"""
import os
import csv
import random
from src.task_model import Task
from src.scheduler_engine import TaskSchedulerEngine

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def generate_synthetic_csv_data(filepath: str, count: int = 15):
    """
    Generates a deterministic yet varied synthetic task dataset for algorithm benchmarking.
    """
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    random.seed(42) # Locked seed ensures identical, verifiable simulation inputs
    
    with open(filepath, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["task_id", "priority", "deadline", "burst_time", "profit"])
        
        for i in range(1, count + 1):
            t_id = f"T{i:03d}"
            priority = random.randint(1, 5)
            burst = random.randint(2, 6)
            # Ensure an balanced distribution of tight, achievable, and relaxed deadlines
            deadline = burst + random.randint(1, 15)
            profit = random.randint(100, 1000)
            writer.writerow([t_id, priority, deadline, burst, profit])

def load_tasks_from_csv(filepath: str) -> list:
    """
    Reads data records from disk paths and instantiates core Task models.
    """
    tasks_pool = []
    if not os.path.exists(filepath):
        return []
        
    with open(filepath, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            tasks_pool.append(Task(
                task_id=row['task_id'],
                priority=int(row['priority']),
                deadline=int(row['deadline']),
                burst_time=int(row['burst_time']),
                profit=int(row['profit'])
            ))
    return tasks_pool

def run_simulation_pipeline():
    """
    Triggers the system simulation pipeline: ingests files, runs optimization algorithms, 
    displays console text reports, and writes persistent output summaries to disk.
    """
    clear_screen()
    csv_path = os.path.join("data", "tasks_input.csv")
    output_path = os.path.join("outputs", "scheduling_report.txt")
    os.makedirs("outputs", exist_ok=True)
    
    # Check for existing datasets; generate a fresh synthetic payload if missing
    if not os.path.exists(csv_path):
        print(f"[*] Task dataset missing. Generating 15 synthetic benchmarking tasks at '{csv_path}'...")
        generate_synthetic_csv_data(csv_path, 15)
        
    loaded_jobs = load_tasks_from_csv(csv_path)
    
    print("==========================================================================")
    print("        CRITICAL SIMULATION ENGINE LAUNCHING: TASK OPTIMIZER SYSTEM       ")
    print("==========================================================================")
    print(f"[+] Loaded {len(loaded_jobs)} active tasks from data registry source.\n")
    
    # Display the raw, unoptimized tasks list
    print("--- RAW UNOPTIMIZED INBOUND JOBS REGISTRY ---")
    for t in loaded_jobs[:8]: 
        print(f"  {t}")
    print(f"  ... [Truncated {max(0, len(loaded_jobs)-8)} additional items for visibility] ...\n")
    
    # Initialize engine and execute algorithm logic
    engine = TaskSchedulerEngine(loaded_jobs)
    metrics = engine.execute_greedy_scheduling()
    
    # Build text report buffer layout
    report_lines = []
    report_lines.append("==========================================================================")
    report_lines.append("                 FINAL OPTIMIZED TASK SCHEDULING REPORT                  ")
    report_lines.append("==========================================================================")
    report_lines.append(f" Total Tasks Analyzed       : {metrics['total_tasks']}")
    report_lines.append(f" Successfully Scheduled     : {metrics['scheduled_count']}")
    report_lines.append(f" Missed/Dropped Deadlines   : {metrics['missed_count']}")
    report_lines.append(f" Net Optimized Profit Gained: ${metrics['profit_earned']}")
    report_lines.append(f" Total Financial Penalties  : ${metrics['lost_profit']}")
    report_lines.append(f" Profit Efficiency Ratio    : {metrics['profit_efficiency_pct']}%")
    report_lines.append(f" Job Success Schedule Rate  : {metrics['success_rate_pct']}%")
    report_lines.append(f" Total Resource CPU Time    : {metrics['total_cpu_runtime']} Units")
    report_lines.append("==========================================================================\n")
    
    report_lines.append(">>> CHRONOLOGICAL SYSTEM EXECUTION TIMELINE GANTT CHART <<<")
    report_lines.append("-" * 74)
    report_lines.append(f" {'Task ID':<10} | {'Time Allocation window':<25} | {'Duration':<10} | {'Profit':<10}")
    report_lines.append("-" * 74)
    for job, start, end in engine.scheduled_sequence:
        time_str = f"[{start} -> {end}]"
        report_lines.append(f"  {job.task_id:<8} | {time_str:<25} | {job.burst_time:<10} | ${job.profit:<10}")
    report_lines.append("-" * 74 + "\n")
    
    report_lines.append(">>> DROPPED / MISSED DEADLINE TASKS (UNABLE TO SCHEDULE) <<<")
    if engine.missed_tasks:
        for m_job in engine.missed_tasks:
            report_lines.append(f"  [X] {m_job.task_id} - Reason: High execution risk / Overdue Deadline ({m_job.deadline})")
    else:
        report_lines.append("  (None! All jobs successfully met their operational windows.)")
    report_lines.append("==========================================================================")
    
    # Print the report buffer to the console
    report_content = "\n".join(report_lines)
    print(report_content)
    
    # Persist the output report to disk
    with open(output_path, "w") as out_file:
        out_file.write(report_content)
    print(f"\n[√] Success. Optimization analytics logs permanently saved to '{output_path}'.")

if __name__ == "__main__":
    # Minimal interactive menu loop
    while True:
        print("\n--- TASK SCHEDULER DEPLOYMENT CLI MENU ---")
        print("1) Run Complete Optimization Simulation System")
        print("2) Wipe Environment and Regenerate Fresh Synthetic Payload Data")
        print("3) Exit System System Interface")
        choice = input("[?] Enter operational command number: ").strip()
        
        if choice == "1":
            run_simulation_pipeline()
        elif choice == "2":
            csv_path = os.path.join("data", "tasks_input.csv")
            if os.path.exists(csv_path):
                os.remove(csv_path)
            print("[*] Erased old records. Generating 20 randomized high-density workloads...")
            generate_synthetic_csv_data(csv_path, 20)
            print("[√] New dataset generated successfully.")
        elif choice == "3":
            print("[*] Shutting down scheduling engine modules. Goodbye.")
            break
        else:
            print("[X] Invalid numeric assignment entry selection.")