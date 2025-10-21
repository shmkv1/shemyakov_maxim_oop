# """
# ++++++++++++++++++++++++++++++++++++++
# Классы и атрибуты
# ++++++++++++++++++++++++++++++++++++++
# ======================================
# 1. Создай класс Dog с атрибутами класса species = "canis" и legs = 4.
# Затем создай два объекта этого класса и измени у одного из них локальный атрибут.
# Проверь, как это повлияло на значения у обоих объектов.
# Убедись, что __dict__ объектов отражает изменения.

print("Задание 1")
class Dog:
    species = "canis"
    legs = 4

dog_1 = Dog()
dog_2 = Dog()

dog_1.legs = 2

print("DOG_1 legs", dog_1.legs)
print("DOG_2 legs", dog_2.legs)
print("DOG_1 attr:", dog_1.__dict__)
print("DOG_2 attr:", dog_2.__dict__)
print("DOG attr:", Dog.__dict__)
print()

# 2. Добавь в класс Dog строку документации, описывающую его назначение.
# Затем выведи её на экран.
# После этого добавь в объект класса новые атрибуты name и age,
# а затем удали name.
# Проверь, что произойдёт при попытке снова вывести объект.name.

print("Задание 2")
class Dog:
    "Описание для собак"
    species = "canis"
    legs = 4
print(Dog.__doc__)
dog1 = Dog()
dog1.name = "Bobik"
dog1.age = 3
print(dog1.name)
print(dog1.age)
del dog1.name
# print(dog1.name) # Тут будет ошибка
print()

# 3. Создай класс User с атрибутами класса role = "guest" и active = True.
# С помощью функций getattr(), setattr(), hasattr() и delattr():
#
# измени значение role на "admin",
# проверь наличие active,
# добавь новый атрибут email,
# удали role.
# Убедись, что всё работает корректно, и выведи итоговое содержимое __dict__ класса User.
# """

print("Задание 3")
class User:
    role = "guest"
    active = True
# user_1 = User()
setattr(User, "role", "admin")
print(User.role)
print(hasattr(User, "active"))
setattr(User, "email", "new_homework@mail.com")
delattr(User, "role")
print(getattr(User, "role", "Не найдено"))
print(User.__dict__)


