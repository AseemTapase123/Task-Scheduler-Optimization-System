# Task Scheduler Optimization System 🚀

An industry-oriented, high-performance execution engine designed to solve the **Bounded Single-Machine Job Scheduling Problem with Deadlines and Profits**. This system models workflows where tasks arrive with varying priorities, strict completion deadlines, processing times, and potential payouts. It uses an engineered **Max-Heap Priority Queue** paired with a **Greedy Algorithmic Framework** to maximize processing returns while minimizing missed deadlines and system latency penalties.

---

## 📌 Problem Statement
Modern computer systems, cloud infrastructure clusters, and enterprise development teams handle an incoming stream of operational processes using limited computational resources. Standard scheduling routines, like First-Come-First-Served (FCFS), often fail to prioritize high-value tasks, resulting in:
* Missed critical execution deadlines.
* Financial losses due to dropouts of high-value tasks.
* Resource waste from processing tasks that have already expired.

This system provides an algorithmic solution by prioritizing high-value, realistic workloads using advanced Data Structures and Algorithms (DSA).

---

## 🛠️ DSA Concepts Utilized

* **Custom Object Models:** Tasks are encapsulated as self-validating data objects.
* **Max-Priority Queue (Binary Heap):** Tracks available tasks dynamically based on their profit margins, optimizing search and extraction times from an expensive $O(N)$ down to an efficient $O(\log N)$.
* **Greedy Optimization Strategy:** Makes optimal local choices at each time step to construct a highly efficient final schedule.
* **Chronological Sorting:** Uses an efficient $O(N \log N)$ pre-sorting pass to establish a reliable baseline timeline.

---

## 📂 Project Architecture Layout
```text
task input (CSV) → Pre-Sorting (Deadline) → Max-Heap Insertion → Greedy Processor → Generated Gantt Timeline → Performance KPIs

![Terminal Simulation Run](images/terminal-simulation-output.png)
![Project Directory Structure](images/project-directory-structure.png)
![Synthetic Input Data](images/synthetic-data-input.png)