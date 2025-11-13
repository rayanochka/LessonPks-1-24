class Tour:
    def __init__(self, id, price, days):
        self.__id = id #frayana manasoa
        self.__price = price
        self._is_booked = False
        self._client = None
        self._days = days 
    
    @property
    def id(self):
        return self.__id
    
    @property
    def price(self):
        return self.__price
    
    @price.setter
    def price(self, value):
        if value >= 5000:
            self.__price = value
        else:
            print("Цена не может быть ниже 5000 сом")

    def book(self, client):
        """Бронирует тур, если он доступен."""
        if not self._is_booked:
            self._is_booked = True
            self._client = client
            return True
        else:
            print(f"Тур {self.__id} уже забронирован.")
            return False

    def cancel_booking(self):
        """Отменяет бронь, делает тур доступным."""
        if self._is_booked:
            self._is_booked = False
            self._client = None
        else:
            print(f"Тур {self.__id} не был забронирован.")

    def info(self):
        """Информация о туре."""
        status = "забронирован" if self._is_booked else "свободен"
        return f"Тур №{self.__id}: {self.__price} сом, {self._days} дней, статус: {status}"


class Client:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def pay(self, amount):
        """Оплата тура."""
        if self.balance >= amount:
            self.balance -= amount
            return True
        else:
            print(f"{self.name}, недостаточно средств для оплаты тура ({amount} сом).")
            return False

    def add_balance(self, amount):
        """Пополнение баланса."""
        self.balance += amount

    def info(self):
        """Информация о клиенте."""
        return f"Клиент: {self.name}, баланс: {self.balance} сом"


class Agency:
    def __init__(self, name):
        self.name = name
        self.tours = []
        self._income = 0

    def add_tour(self, tour):
        """Добавляет новый тур."""
        self.tours.append(tour)

    def show_available_tours(self):
        """Показывает все свободные туры."""
        available = [t for t in self.tours if not t._is_booked]
        if not available:
            print("Нет доступных туров.")
        else:
            for t in available:
                print(t.info())

    def book_tour(self, client, tour_id):
        """Бронирует тур для клиента."""
        for t in self.tours:
            if t.id == tour_id:
                if not t._is_booked:
                    if client.pay(t.price):
                        if t.book(client):
                            self._income += t.price
                            print(f"{client.name} успешно забронировал тур №{tour_id}.")
                else:
                    print(f"Тур №{tour_id} уже забронирован.")
                return
        print(f"Тур с id={tour_id} не найден.")

    def cancel_all_bookings(self):
        """Отменяет все активные брони."""
        for t in self.tours:
            if t._is_booked:
                t.cancel_booking()
        print("Все брони отменены.")

    def show_status(self):
        """Показывает состояние всех туров и текущую выручку."""
        print(f"\nАгентство: {self.name}")
        for t in self.tours:
            print(t.info())
        print(f"Выручка агентства: {self._income} сом/nыы")

