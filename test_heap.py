"""Tests for PatientHeap. Run with:  python test_heap.py"""

import random
import unittest

from patient_heap import Patient, PatientHeap


def make(number, level):
    return Patient(100 + number, f"P{number}", 30, "Test", level, number)


class TestPatientHeap(unittest.TestCase):

    def check(self, queue):
        """Heap rule holds and the hash table matches the heap."""
        for i in range(1, len(queue.heap)):
            parent = (i - 1) // 2
            self.assertLess(queue.heap[parent].key(), queue.heap[i].key())
        self.assertEqual(
            queue.position,
            {p.patient_id: i for i, p in enumerate(queue.heap)})

    def test_empty_queue(self):
        queue = PatientHeap()
        self.assertIsNone(queue.peek())
        self.assertIsNone(queue.extract_min())
        self.assertIsNone(queue.search(101))
        self.assertIsNone(queue.remove(101))
        self.assertFalse(queue.update_level(101, 1))

    def test_same_level_is_first_come_first_served(self):
        queue = PatientHeap()
        for number in range(1, 8):
            queue.insert(make(number, 3))
        order = [queue.extract_min().arrival for _ in range(7)]
        self.assertEqual(order, [1, 2, 3, 4, 5, 6, 7])

    def test_duplicate_id_is_rejected(self):
        queue = PatientHeap()
        queue.insert(make(1, 2))
        with self.assertRaises(ValueError):
            queue.insert(make(1, 4))

    def test_random_operations(self):
        """Compare with a plain list after every random operation."""
        rng = random.Random(1)
        queue, plain = PatientHeap(), {}
        for number in range(1, 3001):
            action = rng.randint(1, 5)
            if action <= 2 or not plain:
                patient = make(number, rng.randint(1, 5))
                queue.insert(patient)
                plain[patient.patient_id] = patient
            elif action == 3:
                expected = min(plain.values(), key=lambda p: p.key())
                self.assertIs(queue.extract_min(), expected)
                del plain[expected.patient_id]
            elif action == 4:
                patient_id = rng.choice(list(plain))
                self.assertTrue(
                    queue.update_level(patient_id, rng.randint(1, 5)))
            else:
                patient_id = rng.choice(list(plain))
                self.assertIs(queue.remove(patient_id), plain.pop(patient_id))
            self.check(queue)
            self.assertEqual(len(queue), len(plain))


if __name__ == "__main__":
    unittest.main()