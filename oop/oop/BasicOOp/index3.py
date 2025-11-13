# Инкапсуляция - излориуем обьект
#     public - публичный
#     protected - защищены
#     privet - приватный
#Наследование
class Animal: #родительский класс
    def __init__(self,name,age,color,gender):
        self.name = name
        self.__age = age
        self.color = color
        self.gender = gender

    @property #декоратоды
    def age(self):
      return self.__age

    def info(self):
        print(f"{self.name} Возраст: {self.__age} Цвет: {self.color} Пол:{self.gender}")

    def set_name(self,new_name):
        self.name = new_name
        return("мяу-мяу")

class Cat(Animal):#Наследование дочерний класс Animal'a
    def mau(self):
        print("мяу-мяу")

class Dog(Animal):#Наследование дочерний класс Animal'a
    def qav(self):
        print("гав-гав")


cat1 = Cat('Felix',2,'рыжий',"самка")
doq1 = Dog('Bobik',3,'черный',"самец")
cat1.mau()
doq1.qav()

# Магазин с наследованием

class Product:
    def __init__(self, name: str, price: float, quantity: int):
        self.name = name
        self.price = price
        self.quantity = quantity

    def buy(self, amount: int):
        if amount <= 0:
            print("Количество должно быть больше нуля.")
            return
        if amount > self.quantity:
            print(f"Недостаточно товара на складе. Доступно: {self.quantity}.")
        else:
            self.quantity -= amount
            total_cost = self.price * amount
            print(f"Вы купили {amount} шт. товара '{self.name}' на сумму {total_cost:.2f} руб.")
            print(f"Остаток на складе: {self.quantity} шт.")

    def show_info(self):
        """Вывод информации о товаре."""
        print(f"Название: {self.name}")
        print(f"Цена: {self.price:.2f} руб.")
        print(f"Количество на складе: {self.quantity} шт.")

# магазин с наследованием
# Базовый класс Product
# Общие атрибуты дял всех товаров :
# name- название товара
# price - цена
# quantity - количество товара на складе
# Методы:
# buy(amount) - уменьашет количество товара во время покупки, если хватает на складе
# show_info() - выводит иформацию о товаре


# Класс FoodProduct (наследник Product)
# Доп атрибут: expiration_date - срок годности
# Доп метод: show_expiration() - выводит срок годности товара

# Класс ElectronicsProduct (наследник Product)
# Доп. атрибут : warranty_years - гарантия в годах
# Доп метод: show_warranty() - выводит срок гарантии


# Базовый класс Product
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
# Класс FoodProduct
class FoodProduct(Product):
    def __init__(self, name, price, quantity, expiration_date): #доп атрибут
        super().__init__(name, price, quantity)  # super() используется в классах-наследниках, чтобы обратиться к методам (или атрибутам) родительского класса.
        self.expiration_date = expiration_date

    def show_expiration(self):
        print(f"Срок годности: {self.expiration_date}")

# Класс ElectronicsProduct
class ElectronicsProduct(Product):
    def __init__(self, name, price, quantity, warranty_years):
        super().__init__(name, price, quantity)
        self.warranty_years = warranty_years

    def show_warranty(self):
        print(f"Гарантия: {self.warranty_years} года(лет)")

apple = FoodProduct("Яблоко", 50, 20, "2025-12-01")
laptop = ElectronicsProduct("Ноутбук", 85000, 5, 2)

apple.show_info()
apple.show_expiration()
apple.buy(3)
print()
##############
class BankAccount:
    def __init__(self, owner, pin_code, balance):
        self.__owner = owner
        self.__pin_code = pin_code
        self.__balance = balance

    def get_balance(self, pin):
        if pin == self.__pin_code:
            return self.__balance
        else:
            print("Неверный пин-код")
            return None

    def deposit(self, dengi):
        self.__balance += dengi
        print(f"Счёт пополнен на {dengi} сом. Новый баланс: {self.__balance} сом")

    def withdraw(self, dengi, pin):
        if pin != self.__pin_code:
            print("Неверный пин-код")
            return False
        if dengi > self.__balance:
            print("Недостаточно средств")
            return False
        self.__balance -= dengi
        print(f"Снято {dengi} сом. Остаток: {self.__balance} сом")
        return True

    def change_pin(self, old_pin, new_pin):
        if old_pin == self.__pin_code:
            self.__pin_code = new_pin
            print("Пин-код успешно изменён")
            return True
        else:
            print("Неверный старый пин-код")
            return False

    def info(self):
        print(f"Владелец: {self.__owner}")
        print(f"Баланс: **** сом")  
account = BankAccount("Хадичабону", 1234, 5000)
account.info()
print("Баланс:", account.get_balance(1234))
account.deposit(1000)
account.withdraw(2000, 1234)
account.change_pin(1234, 4321)
account.withdraw(1000, 1234)  
account.withdraw(1000, 4321)

