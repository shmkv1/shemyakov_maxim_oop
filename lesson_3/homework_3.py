# """
# ======================================
# 1. Создай класс Circle, в котором:
# есть атрибуты класса MIN_RADIUS = 1 и MAX_RADIUS = 1000,
# метод класса is_valid_radius(cls, r), который проверяет, входит ли значение в допустимый диапазон.
# Проверь результат вызова:
# print(Circle.is_valid_radius(500))   # True
# print(Circle.is_valid_radius(1500))  # False

# print("Задание 1")
# class Circle:
#     MIN_RADIUS = 1
#     MAX_RADIUS = 1000
#     @classmethod
#     def is_valid_radius(cls, r):
#         return cls.MIN_RADIUS <= r <= cls.MAX_RADIUS
# print(Circle.is_valid_radius(500))
# print(Circle.is_valid_radius(1500))
# print()

# ======================================
# 2. Добавь в класс Circle:
# статический метод area(radius),
# который возвращает площадь круга по формуле π * r ** 2 (используй импорт math.pi),
# инициализацию в __init__, которая сохраняет радиус,
# только если он проходит валидацию через метод is_valid_radius()
# (подумай как можно проверить значения перед тем как записать их в переменные экземпляра класса)
# Пример:
# c = Circle(10)
# print(c.area(c.radius))  # Площадь круга

# print("Задание 2")
# import math
# class Circle:
#     MIN_RADIUS = 1
#     MAX_RADIUS = 1000
#
#     @staticmethod
#     def area(r):
#         return math.pi * r * r
#
#     @classmethod
#     def is_valid_radius(cls, r):
#         return cls.MIN_RADIUS <= r <= cls.MAX_RADIUS
#
#
#     def __init__(self, radius):
#         if self.is_valid_radius(radius):
#             self.radius = radius
#         else:
#             self.radius = self.MIN_RADIUS
#
# c = Circle(10)
# print(c.area(c.radius))
# print()

# ======================================
# 3. Расширь Circle, добавив обычный метод print_info, который выводит:
# Радиус: ...
# Допустимый диапазон: [MIN, MAX]
# Метод должен использовать и self, и атрибуты класса через type(self).
#
# Пример вызова:
# c.print_info()

# print("Задание 3")
# import math
# class Circle:
#     MIN_RADIUS = 1
#     MAX_RADIUS = 1000
#
#     @staticmethod
#     def area(r):
#         return math.pi * r * r
#
#     @classmethod
#     def is_valid_radius(cls, r):
#         return cls.MIN_RADIUS <= r <= cls.MAX_RADIUS
#
#
#     def __init__(self, radius):
#         if self.is_valid_radius(radius):
#             self.radius = radius
#         else:
#             self.radius = self.MIN_RADIUS
#
#     def print_info(self):
#         cls = type(self)
#         print(f"Радиус: {self.radius}")
#         print(f"Допустимый диапазон: [{cls.MIN_RADIUS}, {cls.MAX_RADIUS}]")
#
# c = Circle(10)
# c.print_info()
# print()

# ======================================
# 4. Создай класс User, в котором:
#
# приватные атрибуты __login и __password;
# метод set_credentials(login, password), который сохраняет их только если оба значения — строки;
# метод get_credentials(), который возвращает кортеж из логина и пароля.
# Попробуй создать объект и изменить логин снаружи напрямую. Проверь, что это не сработает.

# print("Задание 4")
# class User:
#     def set_credentials(self, login, password):
#         self.__login = login
#         self.__password = password
#
#     def get_credentials(self):
#         return self.__login, self.__password
#
# u = User()
# u.set_credentials("rew", 2345)
# print(u.get_credentials())
#
# u.__login = "asg"
# print(u.get_credentials())
# print()

# ======================================
# 5. Добавь в User:
#
# метод check_password(password) — возвращает True,
# если переданное значение совпадает с сохранённым паролем;
# приватный метод __encrypt_password(password),
# который возвращает пароль в верхнем регистре (имитация шифрования);
# в set_credentials вызывай __encrypt_password.
# Пример:
# u = User()
# u.set_credentials("daniil", "qwerty")
# print(u.check_password("qwerty"))      # True
# print(u.check_password("qwe"))         # False

# print("Задание 5")
# class User:
#     def set_credentials(self, login, password):
#         self.__login = login
#         self.__password = self.__encrypt_password(password)
#
#     def get_credentials(self):
#         return self.__login, self.__password
#
#     def check_password(self, password):
#         return self.__password == self.__encrypt_password(password)
#
#     def __encrypt_password(self, password):
#         return password.upper()
#
# u = User()
# u.set_credentials("daniil", "qwerty")
# print(u.check_password("qwerty"))      # True
# print(u.check_password("qwe"))
# print()




# ======================================
# 6. Убедись, что приватный метод __encrypt_password нельзя вызвать извне.
# Попробуй это сделать — и поясни результат.
# Также выведи напрямую u.__password — и проверь, что будет ошибка.
#
# Попробуй добраться до данных через u._User__password

# print("Задание 6")

# class User:
#     def set_credentials(self, login, password):
#         self.__login = login
#         self.__password = self.__encrypt_password(password)
#
#     def get_credentials(self):
#         return self.__login, self.__password
#
#     def check_password(self, password):
#         return self.__password == self.__encrypt_password(password)
#
#     def __encrypt_password(self, password):
#         return password.upper()
#
# u = User()
# u.set_credentials("daniil", "qwerty")
# print(u._User__password) # доступ будет, так как мы обходим защиту, но делать так нельзя
# print(u.__encrypt_password("qwertyyy")) # доступа нет, так как мы пытаемся напрямую взаимодейсвовать на приватный (privat) метод класса
# print(u.__password) #Доступа не будет, так как мы пытаемся воздействовать на приватный атрибут внутри класса

# """