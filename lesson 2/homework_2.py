# """
# ======================================
# 1. Создай класс Person с методом set_data(self, name, age), который сохраняет имя и возраст в объект.
# Добавь метод get_data(self), который возвращает строку вида "Имя: <name>, Возраст: <age>".
# Создай два объекта и задай им разные значения. Выведи информацию по каждому.

print("Задание 1")
class Person:
    def set_data(self, name, age):
        self.name = name
        self.age = age

    def get_data(self):
        return f"Имя: {self.name}, Возраст: {self.age}"

person1 = Person()
person2 = Person()

person1.set_data("Aka", 12)
person2.set_data("Ayana", 18)

print(person1.get_data())
print(person2.get_data())

print()

# ======================================
# 2. Добавь в класс Point методы set_coords(x, y) и get_coords().
# Создай объект p, задай координаты (7, 12), а затем получи и выведи их.
# После этого измени координаты на (-3, 5) и снова выведи результат через get_coords().

print("Задание 2")
class Point:
    def set_coords(self, x, y):
        self.x = x
        self.y = y

    def get_coords(self):
        return self.x, self.y
p = Point()
p.set_coords(7, 12)
print(p.__dict__)
print(p.get_coords())
p.set_coords(-3, 5)
print(p.get_coords())
print()

# ======================================
# 3. Используя getattr(), получи ссылку на метод get_coords у объекта Point и вызови его.
# Проверь, что результат совпадает с обычным вызовом p.get_coords().

print("Задание 3")
class Point:
    def set_coords(self, x, y):
        self.x = x
        self.y = y
    def get_coords(self):
        return self.x, self.y
p = Point()
p.set_coords(7, 12)
result = getattr(p, "get_coords")
print(result())
print(p.get_coords())
print()

# ======================================
# 4. Создай класс Person, в котором метод __init__() принимает имя и возраст и сохраняет их как атрибуты объекта.
# Добавь метод show_info(), который выводит строку "Имя: <name>, возраст: <age>". Создай объект и вызови метод.

print("Задание 4")
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_info(self):
        return f"Имя: {self.name}, возраст: {self.age}"
p = Person("Vadim", 33)
print(p.show_info())
print()

# ======================================
# 5. Добавь в класс Person метод __del__(), который выводит сообщение "Удалён объект: <имя>",
# где <имя> — значение поля name. Создай и удали объект вручную с помощью del.

print("Задание 5")
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_info(self):
        return f"Имя: {self.name}, возраст: {self.age}"
    def __del__(self):
        print(f"Удалён объект: {self.name}")
p = Person("Vadim", 33)
print(p.show_info())
del p

print()

# ======================================
# 6. Создай класс Rectangle с инициализацией по умолчанию: ширина 1, высота 1.
# Добавь метод area(), который возвращает площадь прямоугольника.
# Проверь работу с прямоугольником без аргументов и с заданной шириной и высотой.

print("Задание 6")
class Rectangle:
    def __init__(self, width = 1, height = 1):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height
r = Rectangle()
r2 = Rectangle(3, 5)
print(r.area())
print(r2.area())
print()

# ======================================
# 7. Создай класс Logger, который всегда возвращает один и тот же объект.
# При создании экземпляра в __new__ выводи Создание логгера,
# а при вызове __init__ — Инициализация логгера.

print("Задание 7")
class Logger:
    instance = None
    def __new__(cls, *args, **kwargs):
        print("Создание логгера")
        if cls.instance is None:
            cls.instance = super().__new__(cls)
        return cls.instance
    def __init__(self):
        print("Инициализация логгера")
l_1 = Logger()
l_2 = Logger()
print(l_1 is l_2)

# ======================================
# """