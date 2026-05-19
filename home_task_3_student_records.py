"""Home Task 3: Hash table for student records.

This script stores Student objects in a hash table using the student ID as the
key.
"""

from __future__ import annotations


class Student:
    """Represent a student record."""

    def __init__(self, student_id: int, name: str, grade: str) -> None:
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def __str__(self) -> str:
        return f"ID: {self.student_id}, Name: {self.name}, Grade: {self.grade}"


class StudentHashTable:
    """Store student records using a hash table with chaining."""

    def __init__(self, size: int = 10) -> None:
        self.size = size
        self.table: list[list[Student]] = [[] for _ in range(size)]

    def _hash(self, student_id: int) -> int:
        """Map a student ID to a bucket index."""
        return student_id % self.size

    def addStudent(self, student: Student) -> None:
        """Add a student or replace an existing record with the same ID."""
        index = self._hash(student.student_id)
        bucket = self.table[index]

        for position, existing_student in enumerate(bucket):
            if existing_student.student_id == student.student_id:
                bucket[position] = student
                return

        bucket.append(student)

    def removeStudent(self, student_id: int) -> bool:
        """Remove a student record by ID."""
        index = self._hash(student_id)
        bucket = self.table[index]

        for position, student in enumerate(bucket):
            if student.student_id == student_id:
                del bucket[position]
                return True

        return False

    def getStudent(self, student_id: int) -> Student | None:
        """Retrieve a student record by ID."""
        index = self._hash(student_id)
        bucket = self.table[index]

        for student in bucket:
            if student.student_id == student_id:
                return student

        return None


if __name__ == "__main__":
    records = StudentHashTable()

    student = Student(101, "John", "A")
    records.addStudent(student)

    print("Add Student:")
    print(student)
    print()

    found_student = records.getStudent(101)
    print("Retrieve Student:")
    if found_student is not None:
        print(f"For ID 101, output Name: {found_student.name}, Grade: {found_student.grade}")
    else:
        print("Student not found")

    print()
    print("Remove Student:", records.removeStudent(101))
