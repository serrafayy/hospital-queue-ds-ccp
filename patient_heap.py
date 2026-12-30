"""Priority queue for emergency patients.

Data structures used:
  * Binary min-heap (a complete binary tree stored in a list)
  * Hash table (Python dict) that remembers where each patient is in the heap
"""


class Patient:
    """One patient waiting in the emergency department."""

    def __init__(self, patient_id, name, age, problem, level, arrival):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.problem = problem
        self.level = level        # 1 = most urgent, 5 = least urgent
        self.arrival = arrival    # 1, 2, 3, ... in the order of arrival

    def key(self):
        """Smaller key = treated first. Arrival number breaks ties."""
        return (self.level, self.arrival)


class PatientHeap:
    """Min-heap of patients, with a hash table from patient ID to index."""

    def __init__(self):
        self.heap = []        # the complete binary tree, level by level
        self.position = {}    # patient_id -> index in self.heap

    def __len__(self):
        return len(self.heap)

    # ---------- main operations ----------

    def insert(self, patient):
        """Add a patient at the end, then move up. O(log n)"""
        if patient.patient_id in self.position:
            raise ValueError("This patient ID is already in the queue.")
        self.heap.append(patient)
        self.position[patient.patient_id] = len(self.heap) - 1
        self._move_up(len(self.heap) - 1)

    def peek(self):
        """Return the most urgent patient without removing. O(1)"""
        return self.heap[0] if self.heap else None

    def extract_min(self):
        """Remove and return the most urgent patient. O(log n)"""
        if not self.heap:
            return None
        return self._remove_at(0)

    def search(self, patient_id):
        """Find a patient by ID using the hash table. O(1) average"""
        index = self.position.get(patient_id)
        return None if index is None else self.heap[index]

    def update_level(self, patient_id, new_level):
        """Change the urgency level and repair the heap. O(log n)"""
        index = self.position.get(patient_id)
        if index is None:
            return False
        self.heap[index].level = new_level
        self._repair(index)
        return True

    def remove(self, patient_id):
        """Remove a patient who leaves without treatment. O(log n)"""
        index = self.position.get(patient_id)
        if index is None:
            return None
        return self._remove_at(index)

    def in_order(self):
        """List patients in treatment order; heap unchanged. O(n log n)"""
        return sorted(self.heap, key=lambda patient: patient.key())

    # ---------- helper methods ----------

    def _swap(self, i, j):
        """Swap two nodes and update their positions in the hash table."""
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
        self.position[self.heap[i].patient_id] = i
        self.position[self.heap[j].patient_id] = j

    def _move_up(self, i):
        """Move node i up while it is more urgent than its parent."""
        while i > 0:
            parent = (i - 1) // 2
            if self.heap[i].key() >= self.heap[parent].key():
                break
            self._swap(i, parent)
            i = parent

    def _move_down(self, i):
        """Move node i down while a child is more urgent than it."""
        size = len(self.heap)
        while True:
            smallest = i
            for child in (2 * i + 1, 2 * i + 2):
                if (child < size and
                        self.heap[child].key() < self.heap[smallest].key()):
                    smallest = child
            if smallest == i:
                break
            self._swap(i, smallest)
            i = smallest

    def _repair(self, i):
        """Only one of these moves the node; the other does nothing."""
        self._move_up(i)
        self._move_down(i)

    def _remove_at(self, i):
        """Swap node i with the last node, delete the last, then repair."""
        last = len(self.heap) - 1
        self._swap(i, last)
        patient = self.heap.pop()
        del self.position[patient.patient_id]
        if i < len(self.heap):
            self._repair(i)
        return patient