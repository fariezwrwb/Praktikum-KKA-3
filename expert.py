class BankAccount:
    def __init__(self, name):
        self.name = name
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount
        return f"Deposited {amount}. New balance: {self.balance}"

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            return f"Withdrew {amount}. New balance: {self.balance}"
        return "Invalid withdrawal amount or insufficient funds"


# Test
account = BankAccount("Name")
print(account.deposit(1000))   # Expected: Deposited 1000. New balance: 1000
print(account.withdraw(500))   # Expected: Withdrew 500. New balance: 500
print(account.withdraw(600))   # Expected: Invalid withdrawal amount or insufficient funds


class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)
        return f"Grade {grade} added."

    def get_average(self):
        return sum(self.grades) / len(self.grades) if self.grades else 0


# Test
student = Student("Alice")
print(student.add_grade(90))   # Expected: Grade 90 added.
print(student.add_grade(80))   # Expected: Grade 80 added.
print(student.add_grade(70))   # Expected: Grade 70 added.
print(student.get_average())   # Expected: Average grade: 80.0
