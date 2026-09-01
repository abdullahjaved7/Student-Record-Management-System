class Student:

    def __init__(self, student_id, name, age, grades):
        self.__id = student_id

        self.set_name(name)
        self.set_age(age)
        self.set_grades(grades)

    @classmethod
    def from_dict(cls, data):
        return cls(data["id"], data["name"], data["age"], data["grades"])

    def __str__(self):
        return f"ID: {self.__id}\nName: {self.__name}\nAge: {self.__age}\nGrades: {self.__grades}"

    def __repr__(self):
        return (
            f"Student("
            f"id={self.__id}, "
            f"name='{self.__name}', "
            f"age={self.__age}, "
            f"grades={self.__grades}"
            f")"
        )

    def to_dict(self):
        return {
            "id": self.get_id(),
            "name": self.get_name(),
            "age": self.get_age(),
            "grades": self.get_grades(),
        }

    def is_passed(self):
        return self.__grades >= 40

    def get_id(self):
        return self.__id

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def get_grades(self):
        return self.__grades

    def set_name(self, name):
        if name.strip():
            self.__name = name
        else:
            raise ValueError("Enter a valid name.")

    def set_age(self, age):
        if 0 <= age <= 100:
            self.__age = age
        else:
            raise ValueError("Age must be between 0 - 100")

    def set_grades(self, grades):
        if 0 <= grades <= 100:
            self.__grades = grades
        else:
            raise ValueError("Grades must be between 0 - 100")
