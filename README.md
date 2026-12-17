# Hilbert's Hotel Simulator — Hybrid Hash Table & AVL Tree

A Python CLI simulator for **Hilbert's Paradox of the Grand Hotel**, designed to allocate, search, delete, and sort large-scale room records using a hybrid **Hash Table + Self-Balancing AVL Tree** (Separate Chaining) and **Merge Sort**, with runtime and memory profiling.

## Architecture & Key Features
- **Bijective Room Number Mapping:** Maps incoming guest batches `(channel_id, seat_id)` to unique odd room numbers using Cantor pairing polynomial addressing, while shifting existing guests to even room numbers (`2 * room_no`) on every new `A` arrival.
- **Hybrid Hash Table + AVL Tree (`Hotel`, `AVLTree`, `AVLNode`):** Uses a prime-sized hash table (`500,009` buckets) where collisions inside each bucket are handled by an AVL Tree.
- **Merge Sort & CSV Export:** Collects allocated rooms via in-order traversal, sorts all records with a custom recursive Merge Sort in $O(N \log N)$ time, and exports data to `rooms.csv` and `sorted_rooms.csv`.
- **Runtime & Memory Profiling:** Reports elapsed execution time (`time.perf_counter()`) and process memory usage (`RSS` and `VMS` in MB via `psutil`) after each command.

## Complexity Summary
Where $N$ is total allocated rooms, $M$ is hash table size (`500,009`), $k$ is nodes in a bucket's AVL tree, and $m$ is newly added guests:

| Operation | Complexity | Notes |
| :--- | :--- | :--- |
| **Search / Insert (`SE`, `AR`)** | $O(1)$ avg / $O(\log k)$ worst | Hash lookup + AVL traversal/rebalance |
| **Delete (`D`)** | $O(\log k)$ | AVL deletion with rebalancing |
| **Add Guest Batch (`A`)** | $O(N + M + m \log k)$ | Shifts existing rooms to even numbers, rehashes, then inserts $m$ guests |
| **Full Room Sort (`SO`)** | $O(N \log N)$ | Collects nodes + custom Merge Sort + CSV export |

## Repository Structure
```text
Hilberts-Hotel-D2-Sem1/
├── Hilbert_Hotel.py            # Core data structures, simulator logic & CLI
├── Hilberts_Hotel_Report.pdf   # Full course report (32 pages)
└── README.md
```

## Tech Stack
- **Language:** Python 3
- **Core Structures:** Custom Hash Table, AVL Tree, Merge Sort (implemented from scratch)
- **Libraries:** `psutil`, `os`, `time`

## Getting Started
1. Clone this repository and install the only external dependency:
   ```bash
   pip install psutil
   ```
2. Run the interactive CLI simulator:
   ```bash
   python Hilbert_Hotel.py
   ```

## CLI Commands
- `A <channels> <guests>` — Add guest batches (e.g., `A 5 100` or `A 5 1,2,3,4,5`)
- `AR <room_no>` — Manually add a specific positive room number (e.g., `AR 123`)
- `SE <room_no>` — Search guest info by room number
- `D <room_no>` — Delete a room and rebalance its AVL bucket
- `SO` — Sort all rooms with Merge Sort and export to `sorted_rooms.csv`
- `W` — Export current hash table records to `rooms.csv`
- `AM` — Display total allocated rooms *(available in CLI)*
- `H` — Show command help
- `END` — Exit the program

---
*Note: Developed as a collaborative team project (5 members) for 01076109 Object Oriented Data Structures and 01076110 Object Oriented Data Structures Project at King Mongkut's Institute of Technology Ladkrabang (KMITL), Academic Year 2025.*
