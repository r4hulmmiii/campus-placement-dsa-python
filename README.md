# Campus Placement Management System (DSA in Python)

An in-memory CLI-based recruitment and candidate management system built entirely from scratch in Python using core linear data structures and classic searching/sorting algorithms—without relying on external databases or built-in collection shortcuts.

## Data Structures & Algorithms Implemented

| Component | Data Structure / Algorithm | Purpose | Time Complexity |
| :--- | :--- | :--- | :--- |
| **Student Database** | Singly Linked List | Dynamic insertion, deletion, and traversal of student records | $O(n)$ |
| **Operational Undo** | LIFO Stack | Single-step transactional rollback for newly added student records | $O(1)$ |
| **Interview Line** | FIFO Queue | Fair First-Come, First-Served (FCFS) candidate interview scheduling | $O(1)$ Enqueue / $O(n)$ Dequeue |
| **Merit Ranking** | Merge Sort | Recursive divide-and-conquer sorting by descending CGPA | $O(n \log n)$ |
| **Record Lookup** | Binary Search | Fast candidate retrieval by Student ID on sorted arrays | $O(\log n)$ |

## Features
- **Register & View Students:** Dynamically allocates `StudentNode` objects with duplicate ID validation.
- **Merit List Generation:** Ranks all registered candidates in descending order of CGPA.
- **ID Lookup:** Searches candidate profiles efficiently using Binary Search.
- **Interview Queue Management:** Schedules eligible candidates into an interview queue and calls them sequentially.
- **Undo Action:** Reverts the last student registration using a transaction stack.

## How to Run
1. Clone the repository or download `placement_mnmt.py`.
2. Ensure Python 3.x is installed on your system.
3. Run the script in your terminal:
   ```bash
   python placement_mnmt.py
