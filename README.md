# Python Deadlock & Security Simulator

## Project Overview

Python Deadlock & Security Simulator is a concurrent programming and synchronization simulation project developed using Python threading mechanisms.

The project demonstrates:

- deadlock formation,
- synchronization between threads/processes,
- resource contention,
- timeout-based deadlock detection,
- suspicious lock behavior scenarios,
- circular wait conditions.

The system simulates multiple processes attempting to access shared resources simultaneously.

---

## Features

- Deadlock simulation
- Safe resource ordering scenario
- Timeout-based deadlock detection
- 3 Process / 3 Resource circular wait simulation
- Dynamic process/thread testing
- Security-style logging system
- Resource contention monitoring
- Suspicious lock behavior simulation
- Execution statistics system
- Randomized wait times
- Log file generation

---

## Technologies Used

- Python 3
- threading
- time
- random
- datetime

---

## Synchronization Structures

The project uses:

- `threading.Lock()`
- timeout-based locking
- shared resource synchronization
- concurrent thread/process simulation

---

## Security Simulation Features

The simulator includes several security-oriented behaviors such as:

- suspicious resource locking,
- process blocking scenarios,
- denial-of-service style resource exhaustion patterns,
- circular wait analysis,
- system resource contention monitoring.

---

## Included Scenarios

### 1. Deadlock Scenario

Two processes acquire resources in different orders, causing a deadlock situation.

### 2. Safe Resource Ordering Scenario

Processes acquire resources in the same order, preventing deadlock formation.

### 3. Timeout-Based Deadlock Detection

Processes use timeout mechanisms to detect and recover from resource lock situations.

### 4. Circular Wait Scenario

Three processes and three resources create a circular wait condition.

### 5. Dynamic Process Test

User-defined process/thread count simulation using shared resources.

---

## Statistics System

The simulator tracks:

- total process/thread count,
- completed operations,
- detected deadlocks,
- suspicious events,
- blocked processes.

---

## Log System

All events are written to:

```text
deadlock_log.txt

The log system records:

resource requests,
resource acquisitions,
blocked processes,
suspicious events,
deadlock detection alerts.
Running the Project

Run the following command in terminal:

python main.py
Menu Options
1 - Show Coffman Conditions
2 - Deadlock Scenario
3 - Safe Resource Ordering Scenario
4 - Timeout-Based Deadlock Detection
5 - 3 Process / 3 Resource Circular Wait Scenario
6 - Dynamic Process Test
7 - Show Execution Statistics
0 - Exit
Project Structure
deadlock_odevi/
├── main.py
├── README.md
└── deadlock_log.txt
Educational Purpose

This project was developed to better understand:

operating system synchronization,
concurrent programming concepts,
deadlock behavior,
resource management,
process coordination,
lock-based synchronization systems.
