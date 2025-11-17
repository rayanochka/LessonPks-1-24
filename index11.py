class Ingredient:
  class Ingredient:
    def __init__(self, name, quantity, price_per_gram):
        self._name = name
        self._quantity = quantity
        self.__price_per_gram = price_per_gram

@property
def price_per_gram(self):
 return self.__price_per_gram

@price_per_gram.setter
def price_per_gram(self, value):
    if value >= 0.1:
        self.__price_per_gram = value
    else:
        print("Цена должна быть ≥ 0.1")

def cost(self, weight):
    return weight * self.price_per_gram


class Dish:
    def __init__(self, name, ingredients, base_price):
        self._name = name
        self._ingredients = ingredients  
        self.__base_price = base_price 

def total_cost(self):
    total = 0
    for ingredient, weight in self._ingredients.items():
        total += ingredient.cost(weight)
    total += self.__base_price  
    return total

@property
def base_price(self):
    return self.__base_price

@base_price.setter
def base_price(self, value):
    if value >= 20:
        self.__base_price = value
    else:
        print("Базовая цена должна быть не меньше 20")


class HotDish(Dish):
    def __init__(self, name, ingredients, base_price, spicy_level):
        super().__init__(name, ingredients, base_price)
        self._spicy_level = spicy_level

    def info(self):
        return f"Горячее блюдо: {self._name}, острота {self._spicy_level}, цена {self.total_cost()}"

class Dessert(Dish):
    def __init__(self, name, ingredients, base_price, sweetness):
        super().__init__(name, ingredients, base_price)
        self._sweetness = sweetness

    def info(self):
        return f"Десерт: {self._name}, сладость {self._sweetness}, цена {self.total_cost()}"

class Drink(Dish):
    def __init__(self, name, ingredients, base_price, volume_ml):
        super().__init__(name, ingredients, base_price)
        self._volume_ml = volume_ml

    def info(self):
        return f"Напиток: {self._name}, объем {self._volume_ml} мл, цена {self.total_cost()}"


class Kitchen:
    class Kitchen:
      def __init__(self):
        self._dishes = []  
        pass  

    def find_dishes(self, **filters):
        pass  

    def remove_dish(self, dish):
        pass  
    def all_dishes(self):
        pass  

        
class Restaurant:
    def __init__(self, name):
        self.name = name          
        self.kitchen = Kitchen()  
        self.__income = 0         

def order_dish(self, dish_name):
    for dish in self.kitchen._dishes:
        if dish._name == dish_name:
            self.__income += dish.total_cost()
            self.kitchen.remove_dish(dish)
            return f"Блюдо {dish_name} продано!"
    return "Такого блюда нет"





