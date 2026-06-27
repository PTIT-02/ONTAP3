from abc import ABC, abstractmethod

# Abstraction & Inheritance: Lớp cha Person
class Person(ABC):
    def __init__(self, person_id, name):
        self.id = person_id
        self.name = name

    @abstractmethod
    def show_info(self):
        pass

# Inheritance: Student kế thừa từ Person
class Student(Person):
    def __init__(self, student_id, name, class_name):
        super().__init__(student_id, name)
        self.class_name = class_name

    # Polymorphism: Hiển thị thông tin theo cách riêng của Student
    def show_info(self):
        print(f"{self.id} | {self.name} | {self.class_name}")