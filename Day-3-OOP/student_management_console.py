from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, person_id: int, name: str, age: int):
        self.person_id = person_id
        self.name = name
        self._age = age  # protected attribute

    @property
    def age(self) -> int:
        return self._age

    @age.setter
    def age(self, value: int):
        if value < 5 or value > 120:
            raise ValueError("Age must be between 5 and 120.")
        self._age = value

    @abstractmethod
    def get_role(self) -> str:
        pass

    def display_info(self) -> str:
        return f"ID: {self.person_id} | Name: {self.name} | Age: {self._age} | Role: {self.get_role()}"


class Student(Person):
    def __init__(self, student_id: int, name: str, age: int, course: str, marks: float):
        super().__init__(student_id, name, age)
        self.course = course
        self.__marks = 0.0  # private encapsulated marks
        self.marks = marks

    @property
    def marks(self) -> float:
        return self.__marks

    @marks.setter
    def marks(self, value: float):
        if not (0.0 <= value <= 100.0):
            raise ValueError("Marks must be between 0 and 100.")
        self.__marks = round(float(value), 2)

    def get_role(self) -> str:
        return "Student"

    def calculate_grade(self) -> str:
        if self.__marks >= 85:
            return "A+"
        elif self.__marks >= 75:
            return "A"
        elif self.__marks >= 60:
            return "B"
        elif self.__marks >= 40:
            return "C"
        return "Fail"

    # Method overriding (polymorphism)
    def display_info(self) -> str:
        return (
            f"ID: {self.person_id} | Name: {self.name} | Age: {self._age} | "
            f"Course: {self.course} | Marks: {self.__marks:.2f}% | Grade: {self.calculate_grade()}"
        )


class Employee(Person):
    def __init__(self, emp_id: int, name: str, age: int, department: str, salary: float):
        super().__init__(emp_id, name, age)
        self.department = department
        self.__salary = 0.0
        self.salary = salary

    @property
    def salary(self) -> float:
        return self.__salary

    @salary.setter
    def salary(self, value: float):
        if value < 0:
            raise ValueError("Salary cannot be negative.")
        self.__salary = round(float(value), 2)

    def get_role(self) -> str:
        return "Employee"

    def display_info(self) -> str:
        return (
            f"ID: {self.person_id} | Name: {self.name} | Age: {self._age} | "
            f"Department: {self.department} | Salary: {self.__salary:.2f}"
        )


class StudentManagementConsole:
    def __init__(self):
        self.students: list[Student] = []

    def add_student(self, student: Student):
        if any(s.person_id == student.person_id for s in self.students):
            raise ValueError(f"Student with ID {student.person_id} already exists.")
        self.students.append(student)

    def view_all_students(self):
        if not self.students:
            print("No student records found.")
            return
        print("\n--- Student Records ---")
        for s in self.students:
            print(s.display_info())

    def find_by_id(self, student_id: int):
        for s in self.students:
            if s.person_id == student_id:
                return s
        return None

    def update_marks(self, student_id: int, new_marks: float):
        student = self.find_by_id(student_id)
        if not student:
            raise LookupError(f"Student ID {student_id} not found.")
        student.marks = new_marks

    def delete_student(self, student_id: int):
        student = self.find_by_id(student_id)
        if not student:
            raise LookupError(f"Student ID {student_id} not found.")
        self.students.remove(student)

    def run(self):
        # Sample initial records for quick testing
        self.add_student(Student(101, "Onkar Langale", 19, "B.Sc. CS", 89.5))
        self.add_student(Student(102, "Rohan Deshmukh", 20, "B.Sc. CS", 82.0))

        while True:
            print("\n=== Student Management Console Application ===")
            print("1. Add Student")
            print("2. View All Students")
            print("3. Search Student by ID")
            print("4. Update Student Marks")
            print("5. Delete Student")
            print("6. Exit")

            choice = input("Enter choice (1-6): ").strip()
            try:
                if choice == "1":
                    sid = int(input("Enter Student ID: "))
                    name = input("Enter Full Name: ").strip()
                    age = int(input("Enter Age: "))
                    course = input("Enter Course: ").strip()
                    marks = float(input("Enter Marks (0-100): "))
                    self.add_student(Student(sid, name, age, course, marks))
                    print("Student added successfully.")
                elif choice == "2":
                    self.view_all_students()
                elif choice == "3":
                    sid = int(input("Enter Student ID to search: "))
                    found = self.find_by_id(sid)
                    print(found.display_info() if found else "Student not found.")
                elif choice == "4":
                    sid = int(input("Enter Student ID: "))
                    new_marks = float(input("Enter New Marks (0-100): "))
                    self.update_marks(sid, new_marks)
                    print("Marks updated successfully.")
                elif choice == "5":
                    sid = int(input("Enter Student ID to delete: "))
                    self.delete_student(sid)
                    print("Student removed successfully.")
                elif choice == "6":
                    print("Exiting Student Management Console Application.")
                    break
                else:
                    print("Invalid choice. Please enter 1 to 6.")
            except (ValueError, LookupError) as exc:
                print(f"Error: {exc}")


if __name__ == "__main__":
    app = StudentManagementConsole()
    app.run()
