# """
# ======================================
# 1. Создай две функции: inner() и outer().
# В inner() вызови деление на ноль.
# В outer() просто вызови inner().
# Попробуй вызвать outer() без обработки ошибок и посмотри на стек вызовов.

# def inner():
#     return 1/0
#
# def outer():
#     return inner()
#
# print(outer())

# ======================================
# 2. Добавь вокруг вызова outer() конструкцию try/except,
# чтобы перехватить исключение и вывести сообщение
# "Ошибка перехвачена на верхнем уровне".

# def inner():
#     return 1/0
#
# def outer():
#     try:
#         return inner()
#     except ZeroDivisionError:
#         return "Ошибка перехвачена на верхнем уровне"
#
# print(outer())

# ======================================
# 3. Перехвати исключение сразу в inner(), чтобы оно не поднималось дальше.
# В случае ошибки возвращай строку "Ошибка в inner".
#
# def inner():
#     try:
#         return 1/0
#     except ZeroDivisionError:
#         return "Ошибка в inner"
#
# def outer():
#     try:
#         return inner()
#     except ZeroDivisionError:
#         return "Ошибка перехвачена на верхнем уровне"
#
#
# print(outer())


# ======================================
# 4. Сделай так:
# В inner() ошибка не перехватывается.
# В outer() ошибка перехватывается через try/except.
# В outer() при перехвате напечатай "Ошибка в outer".

# def inner():
#     return 1/0
#
# def outer():
#     try:
#         return inner()
#     except ZeroDivisionError:
#         return "Ошибка в outer"
#
# print(outer())

# ======================================
# 5. Напиши функцию get_value(), которая кидает ValueError.
# Напиши тестовую функцию test_get_value(), которая:
#
# Вызывает get_value();
# Ловит ValueError;
# Завершает тест с assert False, если исключение поймано.


# def get_value():
#     raise ValueError("Некорректное значение")
# def test_get_value():
#     try:
#         get_value()
#     except ValueError as e:
#         print(f"Ошибка: {e}")
#         assert False, "Тест завершился неудачно из-за ValueError"
# test_get_value()


# ======================================
# ======================================
# 6. Создай функцию divide(x, y).
# Если y == 0, выбрасывай ZeroDivisionError через raise.
# Иначе возвращай результат деления.

# def divide(x, y):
#     if y == 0:
#         raise ZeroDivisionError("Деление на ноль")
#     return x/y
#
# divide(1,1)

# ======================================
# 7. Создай функцию sqrt(x), которая:
# Вызывает raise NegativeNumberError (пользовательское исключение), если x < 0;
# Иначе возвращает квадратный корень из x.
# Проверь поведение функции через try/except.

# def sqrt(x):
#     if x < 0:
#         raise NegativeNumberError("Нельзя взять корень из отрицательного")
#     return x * 0.5
# try:
#     result = sqrt(-4)
# except NegativeNumberError as e:
#     print(e) # Выведет сообщение об ошибке
#

# ======================================
# 8. Создай базовый класс MathError.
# От него унаследуй:
# NegativeNumberError
# DivisionByZeroError
# В функции safe_divide(x, y) выбрасывай DivisionByZeroError, если y == 0.
# Проверь в try/except обработку ошибок через базовый класс MathError.

# class MathError(Exception):
#     """Базовое исключение MathError"""
# class NegativeNumberError(MathError):
#     '''Наследование базового исключения NegativeNumberError(MathError)'''
# class DivisionByZeroError(MathError):
#     '''Наследование базового исключения DivisionByZeroError(MathError)'''
#
# def safe_divide(x, y):
#     if y == 0:
#         raise DivisionByZeroError("Деление на ноль через safe_divide")
#     return x/y
#
# try:
#     safe_divide(2, 0)
# except MathError as w:
#     print(f"Ошибка общая {w}")
#

# ======================================
# 9. Создай тестовую функцию test_sqrt(), которая:
# вызывает sqrt(x) с отрицательным числом;
# перехватывает NegativeNumberError;
# завершает тест с assert False и сообщением
# "Нельзя брать корень из отрицательного числа".

# class NegativeNumberError(Exception):
#     pass
# def sqrt(x):
#     if x < 0:
#         raise NegativeNumberError("Нельзя взять корень из отрицательного")
#     return x ** 0.5
#
# def test_sqrt():
#     try:
#         sqrt(-9)
#     except NegativeNumberError:
#         assert False, "Нельзя брать корень из отрицательного числа"
# test_sqrt()


# ======================================
# ======================================
# 10. Открой файл sample.txt, прочитай его содержимое и выведи на экран.
# Обеспечь закрытие файла через with.

# with open("sample.txt") as file:
# #     for f in file:
# #         print(f, end="")

# ======================================
# 11. Создай класс BackupList, который:
# делает копию списка при входе в with,
# при выходе сохраняет изменения, если ошибок не было,
# откатывает изменения при ошибке.
# Проверь:
# успешное изменение списка;
# откат при ошибке.

# class BackupList:
#     def __init__(self, lst):
#         self.lst = lst
#
#     def __enter__(self):
#         self.backup = self.lst[:]
#
#     def __exit__(self, exc_type, exc_val, exc_tb):
#         if exc_type is None:
#             self.lst[:] = self.backup
#         return False
#
# data = [1, 2, 3]
# try:
#     with BackupList(data) as d:
#         d[0] = 100
# except:
#     pass
# print(data)

# ======================================
# ======================================
# 12. Создай декоратор-класс Timer,
# который измеряет время выполнения функции и выводит результат.

# import time
# class Timer:
#     def __init__(self, func):
#         self.func = func
#
#     def __call__(self, *args, **kwargs):
#         start_time = time.time()
#         result = self.func(*args, **kwargs)
#         end_time = time.time()
#         execution_time = end_time - start_time
#         print(f"Функция '{self.func.__name__}' выполнилась за {execution_time:.4f} секунд")
#         return result
# @Timer
# def time_func():
#     time.sleep(1)
#
# time_func()

# """