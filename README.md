# Hilbert's Hotel Simulator — Hybrid Hash Table & AVL Tree

A high-throughput Python simulator for the **Hilbert's Paradox of the Grand Hotel** problem, engineered to manage and sort large-scale room allocations efficiently using a hybrid **Hash Table + Self-Balancing AVL Tree** architecture (Separate Chaining) and **Merge Sort**, with real-time execution time and memory profiling.

## Architecture & Key Features
- **Bijective Room Number Mapping:** Maps incoming multi-channel guest batches `(Channel_id, Seat_id)` to unique odd room numbers using Cantor pairing polynomial addressing, while dynamically shifting existing guests to even-numbered rooms upon new arrivals.
- **Hybrid Hash Table + AVL Tree (`Hotel`, `AVLTree`, `AVLNode`):** Uses a prime-sized hash table (`500,009` buckets) where each bucket resolves collisions with a self-balancing AVL Tree, guaranteeing $O(1)$ average and $O(\log k)$ worst-case lookup, insertion, and deletion.
- **Deterministic Merge Sort & CSV Export:** Collects allocated rooms via in-order traversal, sorts all records in $O(n \log n)$ time using custom Merge Sort, and exports datasets to `rooms.csv` and `sorted_rooms.csv`.
- **Real-Time Performance Profiling:** Tracks exact runtime (`time.perf_counter()`) and process memory usage (`RSS` and `VMS` in MB via `psutil`) after every operation.

## Complexity Summary
| Operation | Hybrid Hash + AVL | Naive Linear List |
| :--- | :--- | :--- |
| **Search / Insert** | $O(1)$ avg / $O(\log k)$ worst | $O(n)$ |
| **Delete & Rebalance** | $O(\log k)$ | $O(n)$ |
| **Full Room Sort** | $O(n \log n)$ (Merge Sort) | $O(n^2)$ |

## Tech Stack
- **Language:** Python 3
- **Core Structures:** Custom Hash Table, AVL Tree, Merge Sort (from scratch)
- **Libraries:** `psutil`, `os`, `time`

## Getting Started
1. Clone this repository and install the required dependency:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the interactive CLI simulator:
   ```bash
   python Hilbert_Hotel.py
   ```

## CLI Commands
- `A <channels> <guests>` — Add guest batches (e.g., `A 5 100` or `A 5 1,2,3,4,5`)
- `AR <room_no>` — Manually add a specific room number (e.g., `AR 123`)
- `SE <room_no>` — Search guest info by room number
- `D <room_no>` — Delete a room and rebalance its AVL bucket
- `SO` — Sort all rooms with Merge Sort and export to `sorted_rooms.csv`
- `W` — Export current hash table records to `rooms.csv`
- `AM` — Display total allocated rooms
- `H` — Show all commands
- `END` — Exit the program

---
*Note: Developed as a collaborative team project for Object Oriented Data Structures (01076109 / 01076110) at King Mongkut's Institute of Technology Ladkrabang (KMITL).*
