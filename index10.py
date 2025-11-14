class BaseBook:
    def __init__(self, title, author, price):
        self._title = title
        self._author = author
        self.__price = price   

    @property
    def price(self):
      return self.__price

    @price.setter
    def price(self, value):
     if value >= 100:
        self.__price = value
     def info(self):
         return f"{self._title} {self._author} {self.price}"

class Book(BaseBook):
    def info(self):
        return f"Книга: {self._title} {self._author} {self.price}сом»" 

class EBook(BaseBook):
    def __init__(self, title, author, price, file_size_mb):
        super().__init__(title, author, price)
        self._file_size_mb = file_size_mb

    def info(self): 
        return f"Электронная книга: {self._title} — {self._author}, {self.price} сом, файл {self._file_size_mb} МБ"
    
class AudioBook(BaseBook):
    def __init__(self, title, author, price, duration_min):
        super().__init__(title, author, price)
        self._duration_min = duration_min

    def info(self): 
        return f"Электронная книга: {self._title} — {self._author}, {self.price} сом, длительность {self._duration_min} мин»"
    

class Inventory:
    def __init__(self):
        self._books = []  
    def add_books(self, *books):
        for book in books:
            if isinstance(book, Book):
                self._books.append(book)

    def find_books(self, **filters):
        results = self._books
        for attr, value in filters.items():
            results = [book for book in results if getattr(book, attr, None) == value]
        return results

    def remove_book(self, book):
        if book in self._books:
            self._books.remove(book)

    def all_books(self):
        return self._books.copy()


class BookStore:
    def __init__(self, name):
        self.name = name
        self.inventory = Inventory()
        self.__income = 0  

    @property
    def income(self):
        return self.__income  
    
    def sell_book(self, title):
        books_to_sell = self.inventory.find_books(title=title)
        if books_to_sell:
            book = books_to_sell[0]
            self.inventory.remove_book(book)
            self.__income += book.price

    def show_status(self):
        print(f"Магазин: {self.name}")
        print(f"Доход: ${self.__income}")
        for book in self.inventory.all_books():
            print(f" - {book.info()}")





