# """
# ======================================
# 1. Создай три класса: Cat, Dog, Duck.
# В каждом реализуй метод speak(), возвращающий уникальную строку.
# Создай список из экземпляров этих классов и вызови метод speak()
# в цикле.

# class Cat:
#     def speak(self):
#         return "Строка CAT"
# class Dog:
#     def speak(self):
#         return "Строка Dog"
# class Duck:
#     def speak(self):
#         return "Строка Duck"
#
# Spisok = [Cat(), Dog(), Duck()]
# for s in Spisok:
#     print(s.speak())
# ======================================
# 2. Создай базовый класс Shape
# Создай три класса-наследника: Square, Rectangle, Triangle,
# в каждом реализуй метод get_pr().
# Проверь, что список shapes = [Square(...), Rectangle(...), Triangle(...)]
# можно обойти в цикле и вызвать get_pr() у каждого.

class Shape:
    def get_pr(self):
        raise NotImplementedError("Метод должен быть переопределён")

class Square(Shape):
    def __init__(self, a):
        self.a = a
    def get_pr(self):
        return "Class Shape", self.a

class Rectangle(Shape):
    def __init__(self, ab):
        self.ab = ab
    def get_pr(self):
        return "Class Rectangle", self.ab


class Triangle(Shape):
    def __init__(self, abc):
        self.abc = abc
    def get_pr(self):
        return "Class Rectangle", self.abc

# shapes = [Square(1), Rectangle(2), Triangle(3)]
# for s in shapes:
#     print(s.get_pr())

# t = Triangle(1)
# print(t.abc)

# ======================================
# 3. Сделай класс Shape абстрактным.
# Переопредели get_pr() как @abstractmethod.
# Попробуй создать объект класса Shape напрямую и убедись, что будет TypeError.

# from abc import ABC, abstractmethod
#
# class Shape(ABC):
#     @abstractmethod
#     def get_pr(self):
#         pass
#
# class Square(Shape):
#     def __init__(self, a):
#         self.a = a
#     def get_pr(self):
#         return "Class Shape", self.a
#
# class Rectangle(Shape):
#     def __init__(self, ab):
#         self.ab = ab
#     def get_pr(self):
#         return "Class Rectangle", self.ab
#
#
# class Triangle(Shape):
#     def __init__(self, abc):
#         self.abc = abc
#     def get_pr(self):
#         return "Class Rectangle", self.abc
#
# s = Triangle(4)
# print(s.get_pr())

# ======================================
# 4. Создай классы A, B, C, в каждом — свой __init__() с print("init A/B/C").
# Наследуй D(A, B, C) и вызови super().__init__() в каждом __init__.
# Выведи D.__mro__ и посмотри, в каком порядке вызываются инициализаторы.

# class A:
#     def __init__(self):
#         print("init A")
#         super().__init__()
# class B:
#     def __init__(self):
#         print("init B")
#         super().__init__()
# class C:
#     def __init__(self):
#         print("init C")
#         super().__init__()
#
# class D(A, B, C):
#     def __init__(self):
#         print("init D")
#         super().__init__()
#
# d = D()
# print(D.__mro__)
# ======================================
# 5. Создай MixinLog (как в уроке).
# Создай класс бронирования гостиницы (методы и атрибуты на свое усмотрение).
# Создай класс, который наследует оба класса. Создай экземпляр этого класса.

# class Goods:
#     def __init__(self, name, weight, price):
#         super().__init__()
#         print("init Goods")
#         self.name = name
#         self.weight = weight
#         self.price = price
#     def print_info(self):
#         print(self.name, self.weight, self.price)
#
# class MixinLog:
#     ID = 0
#     def __init__(self):
#         print("init MixinLog")
#         MixinLog.ID += 1
#         self.id = MixinLog.ID
#     def save_log(self):
#         print(f"{self.id} товар продан")
#
# class NoteBook(Goods, MixinLog):
#     pass
#
# n = NoteBook("Acer", 1.5, 30000)
# n.print_info()
# n.save_log()


# ======================================
# 6. В Goods и MixinLog реализуй print_info().
# Создай NoteBook(Goods, MixinLog) и проверь, какой метод вызывается.
# Измени порядок наследования — изменилась ли логика?

# class Goods:
#     def __init__(self, name, weight, price):
#         super().__init__()
#         print("init Goods")
#         self.name = name
#         self.weight = weight
#         self.price = price
#     def print_info(self):
#         print(self.name, self.weight, self.price)
#
# class MixinLog:
#     ID = 0
#     def __init__(self):
#         print("init MixinLog")
#         MixinLog.ID += 1
#         self.id = MixinLog.ID
#     def save_log(self):
#         print(f"{self.id} товар продан")
#
# class NoteBook(Goods, MixinLog):
#     pass
#
# n = NoteBook("Acer", 1.5, 30000)
# n.print_info()
# n.save_log()
# print(NoteBook.__mro__)

# ======================================
# ======================================
# Далее задания можете сделать через классы, функции или без них.
# ======================================
# ======================================
# 7. Напиши программу, которая запрашивает (из консоли) два числа и делит первое на второе.
# Если второе число равно нулю — обработай ошибку (как называется ошибка найди сам)
# и выведи сообщение: "На ноль делить нельзя!"

# c1 = int(input())
# c2 = int(input())
# try:
#     res = c1 / c2
# except ZeroDivisionError:
#     print("На ноль делить нельзя!")

# ======================================
# 8. Расширь программу из Задания 1:
# Добавь обработку ошибки (как называется ошибка найди сам),
# если пользователь ввёл не числа, а текст.
# Выведи сообщение: "Ошибка ввода: введите два числа через пробел"


# try:
#     c1, c2 = map(int, input().split())
#     res = c1 / c2
# except ValueError:
#     print("Ошибка ввода: введите два числа через пробел")
# except ZeroDivisionError:
#     print("На ноль делить нельзя!")


# ======================================
# 9. Модифицируй код так, чтобы после обработки конкретных ошибок
# был ещё один общий except, который перехватывает все остальные ошибки и выводит:
# "Произошла неизвестная ошибка"

# try:
#     c1, c2 = map(int, input().split())
#     res = c1 / c2
# except ValueError:
#     print("Ошибка ввода: введите два числа через пробел")
# except ZeroDivisionError:
#     print("На ноль делить нельзя!")
# except Exception:
#     print("Произошла неизвестная ошибка")

# ======================================
# 10. При перехвате исключений из 7 и 8 заданий,
# сохрани ошибку в переменную e и выведи её текст:
#
# try:
#     c1, c2 = map(int, input().split())
#     res = c1 / c2
# except ValueError as i:
#     print(f"Ошибка ввода: введите два числа через пробел {i}")
# except ZeroDivisionError as e:
#     print(f"На ноль делить нельзя! {e}")

# ======================================
# 11. Создай код, который ловит арифметические ошибки (ArithmeticError) в одном блоке.
# Попробуй специально сделать ошибку деления на ноль или другую арифметическую ошибку.

# try:
#     c1, c2 = map(int, input().split())
#     res = c1 / c2
# except ArithmeticError:
#     print("Арифметическая ошибка")

# ======================================
# 12. Запроси у пользователя два числа и выполни деление.
# Если деление прошло успешно без ошибок — выведи
# "Деление выполнено успешно" через (но не в блоке try)

# try:
#     x, y = map(int, input().split())
#     res = x / y
# except ZeroDivisionError:
#     print("На ноль делить нельзя")
# except ValueError:
#     print("Ошибка ввода данных")
# else:
#     print("Деление выполнено успешно")

# ======================================
# 13. Расширь код из Задания 12:
# Добавь блок, в котором будет выводиться
# "Работа программы завершена", независимо от успеха деления.

# try:
#     x, y = map(int, input().split())
#     res = x / y
# except ZeroDivisionError:
#     print("На ноль делить нельзя")
# except ValueError:
#     print("Ошибка ввода данных")
# else:
#     print("Деление выполнено успешно")
# finally:
#     print("Работа программы завершена")

# ======================================
# 14. Реализуй две вложенные конструкции:
# Внешний try/except обрабатывает неверный ввод (строки вместо чисел);
# Внутренний try/except ловит деление на ноль.

# try:
#     x, y = map(int, input().split())
#     try:
#         res = x / y
#         print(res)
#     except ZeroDivisionError:
#         print("На ноль делить нельзя")
# except ValueError:
#     print("Не верный ввод")

# ======================================
# 15. Вынеси обработку деления в отдельную функцию divide(x, y)
# с собственным try/except.
# Во внешнем коде обработай только ошибку ввода.

# def divide(x, y):
#     try:
#         return x/y
#     except ZeroDivisionError:
#         return "На ноль делить нельзя"
#
# try:
#     x, y = map(int, input().split())
#     print(divide(x, y))
# except ValueError:
#     print("Ошибка ввода данных")
# else:
#     print(f"Результат деления {divide(x, y)}")


# """