# Задача 1: Иерархия сотрудников

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def work(self):
        return f"{self.name} работает"

    def get_info(self):
        return f"{self.name}, зарплата: {self.salary}"


class Developer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language

    def work(self):
        return f"{self.name} пишет код на {self.language}"

    def get_info(self):
        return super().get_info() + f", язык: {self.language}"


class Designer(Employee):
    def __init__(self, name, salary, software):
        super().__init__(name, salary)
        self.software = software

    def work(self):
        return f"{self.name} делает дизайн в {self.software}"

    def get_info(self):
        return super().get_info() + f", программа: {self.software}"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def work(self):
        return f"{self.name} управляет {self.team_size} сотрудниками"

    def get_info(self):
        return super().get_info() + f", команда: {self.team_size}"


# Проверка
print("=== Задача 1 ===")
workers = [
    Developer("Анна", 100000, "Python"),
    Designer("Игорь", 90000, "Figma"),
    Manager("Ольга", 120000, 5)
]

for w in workers:
    print(w.get_info())
    print(w.work())
    print()


# Задача 2: Иерархия животных

class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def make_sound(self):
        return "издаёт звук"

    def move(self):
        return "двигается"


class Mammal(Animal):
    def make_sound(self):
        return "рычит"

    def move(self):
        return "бегает"


class Bird(Animal):
    def make_sound(self):
        return "чирикает"

    def move(self):
        return "летает"


class Fish(Animal):
    def make_sound(self):
        return "молчит"

    def move(self):
        return "плавает"


# Проверка полиморфизма
print("=== Задача 2 ===")
animals = [
    Mammal("Лев", 5),
    Bird("Воробей", 2),
    Fish("Карась", 1)
]

for a in animals:
    print(f"{a.name}: {a.make_sound()}, {a.move()}")
print()


# Задача 3: Система уведомлений

class Notifier:
    def send(self, message):
        return f"Отправка: {message}"


class EmailNotifier(Notifier):
    def __init__(self, email):
        self.email = email

    def send(self, message):
        return f"Email на {self.email}: {message}"


class SMSNotifier(Notifier):
    def __init__(self, phone):
        self.phone = phone

    def send(self, message):
        return f"SMS на {self.phone}: {message}"


class PushNotifier(Notifier):
    def __init__(self, token):
        self.token = token

    def send(self, message):
        return f"Push на {self.token}: {message}"


# Полиморфная функция
def notify_all(notifiers, message):
    for n in notifiers:
        print(n.send(message))


# Проверка
print("=== Задача 3 ===")
all_notifiers = [
    EmailNotifier("test@mail.ru"),
    SMSNotifier("+79991234567"),
    PushNotifier("device123")
]

notify_all(all_notifiers, "Привет!")