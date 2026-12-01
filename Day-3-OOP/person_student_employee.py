from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @abstractmethod
    def get_details(self) -> str:
        pass


class Student(Person):
    def __init__(self, name: str, age: int, roll_no: int, marks: float) -> None:
        super().__init__(name, age)
        self._roll_no = roll_no
        self.marks = marks

    @property
    def marks(self) -> float:
        return self._marks

    @marks.setter
    def marks(self, value: float) -> None:
        if not (0.0 <= value <= 100.0):
            raise ValueError("Marks must be between 0 and 100.")
        self._marks = float(value)

    def get_details(self) -> str:
        return f"Student | Name: {self.name}, Roll No: {self._roll_no}, Marks: {self._marks}"


class Employee(Person):
    def __init__(self, name: str, age: int, emp_id: int, salary: float) -> None:
        super().__init__(name, age)
        self._emp_id = emp_id
        self.__salary = salary

    def get_salary(self) -> float:
        return self.__salary

    def get_details(self) -> str:
        return f"Employee | Name: {self.name}, ID: {self._emp_id}, Salary: {self.__salary}"


if __name__ == "__main__":
    s1 = Student("Rohan", 20, 101, 88.5)
    e1 = Employee("Aarti", 28, 501, 55000.0)

    for member in (s1, e1):
        print(member.get_details())
