# Hospital Emergency Patient Queue

Data Structures CCP project. Patients are treated by urgency level (1 to 5), and patients with the same level are treated in order of arrival.

**Data structures:** binary min-heap (written from scratch) and a hash table that maps each patient ID to its place in the heap.

| Operation | Time |
|---|---|
| Register patient (insert) | O(log n) |
| Call next patient (extract-min) | O(log n) |
| View next patient (peek) | O(1) |
| Search by ID | O(1) average |
| Update urgency level | O(log n) |
| Remove patient | O(log n) |
| Show waiting list | O(n log n) |

## Run

Needs Python 3. No extra libraries.

    python main.py

## Test

    python test_heap.py