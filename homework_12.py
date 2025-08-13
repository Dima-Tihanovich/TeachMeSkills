# =============================
# Домашняя работа: ООП на Python
# TeachMeSkills.by
# =============================

# Задание 1. Класс «Товар» и «Склад».
#
# Класс «Товар» содержит закрытые поля:
# - название товара
# - название магазина
# - стоимость в рублях
#
# Класс «Склад» содержит массив товаров.
#
# Обеспечить возможности:
# ✅ Вывод информации о товаре со склада по индексу
# ✅ Вывод информации о товаре со склада по имени
# ✅ Сортировка товаров по названию, по магазину и по цене
# ✅ Перегрузка сложения товаров по цене


# === TODO: реализовать класс Product ===
class Product:
    def __init__(self, name, shop, price):
        self.name = name
        self.shop = shop
        self.price = price

    def __str__(self):  # возвращаем строку
        return f'Название продукта - {self.name}, Магазин - {self.shop}, Цена - {self.price} руб.'

    def __add__(self, other):  # перегрузка оператора
        if isinstance(other, Product):
            return self.price + other.price
        else:
            return "Ошика!! Неверный класс.."


class Warehouse:
    def __init__(self):
        self.list_products = []

    def add_product(self, product):  # добавляем товар на склад
        if isinstance(product, Product):
            self.list_products.append(product)
        else:
            raise "Неверный класс.."

    def get_by_index(self, index):  # возвращаем информацию по индексу
        if 0 <= index <=len(self.list_products):
            return self.list_products[index]
        else:
            return "Неверный индекс.."

    def get_by_name(self, name):  # # возвращаем информацию по имени
        for product in self.list_products:
            if product.name == name:
                return product
        return "Товар с таким названием не найден.."
                

    def sort_by_name(self):  # сортировка по названию
        self.list_products.sort(key=lambda product: product.name.lower()) 
        return self.list_products
    
    def sort_by_shop(self):  # сортировка по магазину
        self.list_products.sort(key=lambda product: product.shop.lower())
        return self.list_products

    def sort_by_price(self):  # сортировка по цене
        self.list_products.sort(key=lambda product: product.price)
        return self.list_products


# === Тесты для задачи 1 ===
print("=== Задача 1: Склад ===")
w = Warehouse()
p1 = Product("Молоко", "Пятерочка", 70)
p2 = Product("Хлеб", "Магнит", 40)
p3 = Product("Сыр", "Пятерочка", 300)

w.add_product(p1)
w.add_product(p2)
w.add_product(p3)

print(w.get_by_index(1))
print(w.get_by_name("Сыр"))

# TODO: протестировать сортировку и сложение p1 + p2

print('     Сортировка по имени товара:')
sort_name = w.sort_by_name()
for i in sort_name:
    print(i)

print('     Сортировка по магазину:')
sort_shop = w.sort_by_shop()
for i in sort_shop:
    print(i)

print('     Сортировка по цене товара:')
sort_price = w.sort_by_price()
for i in sort_price:
    print(i)

print(f"Сумарная стоимость выбранных вами товаров равна - {p1 + p2} руб.")


# =============================
# Задание 2. Класс «ПчёлоСлон».
#
# Инициализируется двумя числами:
# - часть пчелы
# - часть слона
#
# Методы:
# ✅ Fly() – True, если часть пчелы >= части слона
# ✅ Trumpet() – "tu-tu-doo-doo", если часть слона >= пчелы, иначе "wzzzz"
# ✅ Eat(meal, value) – meal только "nectar" или "grass".
#   - если nectar: у слона уменьшается, у пчелы увеличивается
#   - если grass: наоборот
#   - нельзя выйти за пределы 0–100


class BeeElephant:
    def __init__(self, bee_part, elephant_part):
        self.bee_part = bee_part
        self.elephant_part = elephant_part

    def fly(self):
        return self.bee_part >= self.elephant_part

    def trumpet(self):
        if self.elephant_part >= self.bee_part:
            return "tu-tu-doo-doo"
        else:
            return "wzzzz"

    def eat(self, meal, value):
        value = min(max(0, value), 100)

        if meal == "nectar":
            self.bee_part = min(100, self.bee_part + value)
            self.elephant_part = max(0, self.elephant_part - value)
        elif meal == "grass":
            self.elephant_part = min(100, self.elephant_part + value)
            self.bee_part = max(0, self.bee_part + value)
            

# === Тесты для задачи 2 ===
print("\n=== Задача 2: ПчёлоСлон ===")
be = BeeElephant(30, 70)
print(be.fly())            # False
print(be.trumpet())        # tu-tu-doo-doo
be.eat("nectar", 20)       # должно изменить пропорции
print(be.fly())            # возможно True


# =============================
# Задание 3. Класс «Автобус».
#
# Свойства:
# ✅ скорость
# ✅ макс. кол-во мест
# ✅ макс. скорость
# ✅ список фамилий пассажиров
# ✅ флаг наличия свободных мест
# ✅ словарь мест (номер: фамилия)
#
# Методы:
# ✅ посадка/высадка одного или нескольких пассажиров
# ✅ увеличение/уменьшение скорости на заданное значение
# ✅ операции:
#   - `in` проверяет фамилию в списке
#   - `+=` посадка
#   - `-=` высадка


# === TODO: реализовать класс Bus ===
class Bus:
    def __init__(self, max_seats, max_speed):
        self.max_seats = max_seats
        self.max_speed = max_speed
        self.passengers = []
        self.speed = 0

    def board(self, *passengers):  # посадка пассажиров
        for person in passengers:
            if len(self.passengers) >= self.max_seats:
                break
            else:
                self.passengers.append(person)
            
    def unboard(self, *passengers):  # высадка пассажиров
        for person in passengers:
            while person in self.passengers:
                self.passengers.remove(person)

    def change_speed(self, delta):  # изменяем скорость на delta
        self.speed = max(0, min(self.max_speed, self.speed + delta))
        return self.speed

    def __contains__(self, surname):  # проверяем фамилию пассажира
        return surname in self.passengers

    def __iadd__(self, surname):  # += посадка
        self.board(surname)
        return self
    
    def __isub__(self, surname):  # -= высадка
        self.unboard(surname)
        return self


# === Тесты для задачи 3 ===
print("\n=== Задача 3: Автобус ===")
bus = Bus(max_seats=3, max_speed=100)
bus.board("Иванов", "Петров")
print("Иванов" in bus)     # True
bus += "Сидоров"
print("Сидоров" in bus)    # True
bus -= "Петров"
print("Петров" in bus)     # False
bus.change_speed(20)
