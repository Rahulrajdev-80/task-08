from abc import ABC, abstractmethod

# Abstract Class
class AbstractUser(ABC):
    @abstractmethod
    def get_details(self):
        pass

# Encapsulation
class User(AbstractUser):
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name

    def get_details(self):
        return f"User: {self.__name}"

# Inheritance + Overriding
class Expense(User):
    def __init__(self, name, amount, category, description, date):
        super().__init__(name)
        self.amount = float(amount)
        self.category = category
        self.description = description
        self.date = date

    def get_details(self):
        return f"{self.get_name()} | {self.amount} | {self.category} | {self.date}"