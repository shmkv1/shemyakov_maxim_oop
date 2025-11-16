# """
# ======================================
# 1. Создай класс SecureData, который:
#
# имеет атрибут __secret, задаваемый в __init__;
# переопределяет __getattribute__, чтобы при попытке получить __secret извне выбрасывать ValueError;
# внутри класса доступ к __secret должен работать.
# Проверь:
# data = SecureData("пароль123")
# print(data.__secret)      # ошибка
# print(data.get_secret())  # "пароль123"

# print("Задание 1")
# class SecureData:
#     def __init__(self, secret):
#         self.__secret = secret
#
#     def get_secret(self):
#         return self.__secret
#
#     def __getattribute__(self, name):
#         if name == "__secret":
#             raise ValueError("Доступ запрещен")
#         return object.__getattribute__(self, name)
#
# data = SecureData("пароль123")
# # print(data.__secret)      # ошибка
# print(data.get_secret())  # "пароль123"

# ======================================
# 2. Добавь в класс SecureData метод __setattr__,
# который запрещает создание любого атрибута с именем token.
#
# Проверь:
# data.token = "abc123"  # ❌ AttributeError
# data.other = "ok"      # ✅ работает

# print("Задание 2")
# class SecureData:
#     def __init__(self, secret):
#         self.__secret = secret
#
#     def get_secret(self):
#         return self.__secret
#
#     def __getattribute__(self, name):
#         if name == "__secret":
#             raise ValueError("Доступ запрещен")
#         return object.__getattribute__(self, name)
#
#     def __setattr__(self, key, value):
#         if key == "token":
#             raise AttributeError("Нельзя создать токен")
#         object.__setattr__(self, key, value)
#
# data = SecureData("123")
# # data.token = "abc123"  # ❌ AttributeError
# data.other = "ok"
# print()

# ======================================
# 3. Создай класс SafeDict, в котором:
#
# нет атрибута default;
# реализован __getattr__, который возвращает "N/A" (это строка) при попытке получить несуществующий атрибут;
# реализован __delattr__, который пишет "Удалён атрибут <имя>" и действительно удаляет атрибут.
# Проверь:
# d = SafeDict()
# print(d.unknown)     # "N/A"
# d.key = 10
# del d.key            # "Удалён атрибут key"

# print("Задание 3")
# class SafeDict:
#     def __setattr__(self, key, value):
#         return object.__setattr__(self, key, value)
#
#     def __getattr__(self, item):
#         print("N/A")
#         return False
#
#     def __delattr__(self, item):
#         print(f'Удалён атрибут {item}')
#         object.__delattr__(self, item)
#
# d = SafeDict()
# print(d.unknown)     # "N/A"
# d.key = 10
# del d.key
# print()

        # ======================================
# 4. Создай класс Employee с приватными полями __name и __salary.
# Добавь @property для поля salary, а также сеттер с валидацией:
#
# зарплата должна быть положительным числом;
# если нет — выбрасывать ValueError.
# Проверь, что:
# e = Employee("Daniil", 5000)
# print(e.salary)   # 5000
# e.salary = 8000
# print(e.salary)   # 8000
# e.salary = -100   # ❌ ValueError

# print("Задание 4")
# class Employee:
#     def __init__(self, name, salary):
#         self.__name = name
#         self.__salary = salary
#
#     @property
#     def salary(self):
#         return self.__salary
#
#     @salary.setter
#     def salary(self, value):
#         if value < 0:
#             raise ValueError("Не может быть меньше 0")
#         self.__salary = value
#
# e = Employee("Daniil", 5000)
# print(e.salary)   # 5000
# e.salary = 8000
# print(e.salary)   # 8000
# e.salary = -100
# print()

# ======================================
# 5. Добавь @deleter для поля salary, чтобы при удалении выводилось "зарплата удалена"
# и поле реально исчезало.
# Проверь:
#
# del e.salary
# print(e.__dict__)  # salary нет

# print("Задание 5")
# class Employee:
#     def __init__(self, name, salary):
#         self.__name = name
#         self.__salary = salary
#
#     @property
#     def salary(self):
#         return self.__salary
#
#     @salary.setter
#     def salary(self, value):
#         if value < 0:
#             raise ValueError("Не может быть меньше 0")
#         self.__salary = value
#
#     @salary.deleter
#     def salary(self):
#         print("зарплата удалена")
#         del self.__salary
#
# e = Employee("Daniil", 5000)
# print(e.salary)   # 5000
# e.salary = 8000
# print(e.salary)   # 8000
# print(e.__dict__)
# del e.salary
# print(e.__dict__)



# ======================================
# 6. Представь, что ты пишешь обёртку над HTML-формой.
# Создай класс LoginForm с полем username, которое реализовано через @property.
#
# Логика:
# геттер возвращает self._username
# сеттер добавляет лог "username изменён"
# Проверь, что:
# form = LoginForm()
# form.username = "admin"  # выводит лог
# print(form.username)     # "admin"

# class LoginForm:
#     def __init__(self, username):
#         self.__username = username
#
#     @property
#     def username(self):
#         return self.__username
#
#     @username.setter
#     def username(self, value):
#         print("[LOG] username изменён")
#         self.__username = value
#
#     @username.getter
#     def username(self):
#         return self.__username
#
# form = LoginForm("aa")
# form.username = "admin"  # выводит лог
# print(form.username)
# print()

# ======================================
# 7. Создай класс Card, где:
# поле __number хранит номер карты (строка);
# в @property возвращай номер с маской **** **** **** 1234;
# в @setter проверяй, что номер состоит из 16 цифр;
# в @deleter логируй удаление номера с текущим временем.
# Напиши тесты (через assert)
# проверку установки корректного номера;
# проверку исключения при вводе короткого номера;
# проверку вывода замаскированного номера.

# class Card:
#     def __init__(self, number: str):
#         self.__number = None
#         if number:
#             self.number = number
#
#     @property
#     def number(self):
#         if self.__number:
#             return '**** **** **** ' + self.__number[-4:]
#
#     @number.setter
#     def number(self, number: str) -> str:
#         if not (number.isdigit() and len(number) == 16):
#             raise ValueError("Номер карты должен быть из 16 цифр")
#         self.__number = number
#
#     @number.deleter
#     def number(self):
#         timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#         print(f"[{timestamp}] Номер карты удален.")
#         self.__number = ""
#
#
# # 1 проверка установки корректного номера
#
# card = Card()
# card.number = "1111222233334444"
# assert card._Card__number == "1111222233334444", "Номер некорректный"
#
# # 2 проверка исключения при вводе короткого номера
#
# card = Card()
# try:
#     card.number = "123456789012345"
#     assert False, "Ожидалось исключение ValueError"
# except ValueError:
#     pass
#
# # 3 проверка вывода замаскированного номера
#
# card = Card()
# card.number = "1234567890123456"
# assert card.number == "**** **** **** 3456", f"Ожидалось '**** **** **** 3456', получено '{card.number}'"
#


# ======================================
# 8. Создай класс UserData для API регистрации пользователя:
# email — строка, содержит @;
# age — целое число ≥ 18;
# is_active — bool;
# свойство .json возвращает словарь для запроса.
# Напиши тест (через assert)
# проверь, что при age = 15 выбрасывается ValueError;
# проверь, что email без @ вызывает ошибку;
# проверь, что json возвращает корректную структуру.
#

# class UserData:
#     def __init__(self,
#                  email: str,
#                  age: int,
#                  is_active: bool,
#                  ):
#         self.__email = email
#         self.__age = age
#         self.__is_active = is_active
#
#     @property
#     def email(self):
#         return self.__email
#
#     @email.setter
#     def email(self, value):
#         if not "@" in value:
#             raise ValueError("Ошибка ввода без @")
#         self.__email = value
#
#     @property
#     def age(self):
#         return self.__age
#
#     @age.setter
#     def age(self, value):
#         if value < 18:
#             raise ValueError("Возраст меньше 18")
#         self.__age = value
#
#     @property
#     def is_active(self):
#         return self.__is_active
#
#     @is_active.setter
#     def is_active(self, value):
#         if not isinstance(value, bool):
#             raise ValueError("Не булево значение")
#         self.__is_active = value
#
#     def json(self):
#         return {
#             "email": self.email,
#             "age": self.age,
#             "is_active": self.is_active,
#         }
#
#
#
# # Корректное создание объекта
# us = UserData("test@example.com", 25, True)
#
#
#
# assert us.email == "test@example.com", "Email должен быть 'test@example.com'"
# assert us.age == 25, "Возраст должен быть 25"
# assert us.is_active == True, "is_active должен быть True"