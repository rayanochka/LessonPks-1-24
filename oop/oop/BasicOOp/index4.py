class Flight:
    def _init_(self, route, eco_seats, biz_seats, eco_price, biz_price):
        self.route = route
        self.__eco_seats = eco_seats
        self.__biz_seats = biz_seats
        self.__eco_price = eco_price
        self.__biz_price = biz_price
        self.__sold_eco = 0
        self.__sold_biz = 0

    def sell_ticket(self, ticket_type):
        if ticket_type == "economy":
            if self.sold_economy < self.seats_economy:
                self.sold_economy += 1
                print("Билет эконом продан!")
            else:
                print("Нет мест в эконом-классе.")
        elif ticket_type == "business":
            if self.sold_business < self.seats_business:
                self.sold_business += 1
                print("Билет бизнес продан!")
            else:
                print("Нет мест в бизнес-классе.")

    def total_revenue(self):
        return (self.sold_economy * self.price_economy) + (self.sold_business * self.price_business)

f1 = Flight("SU101", "Москва - Париж", 100, 10, 15000, 60000)
f1.sell_ticket("economy")
f1.sell_ticket("business")
print("Выручка:", f1.total_revenue())

c1 = Client("Раяна")
c1.buy_ticket(f1, "economy")

class Airline:
    def __init__(self, name):
        self.__name = name
        self.__flights = {}

    def add_flight(self, flight: Flight):
        if flight.id in self.__flights:
            raise ValueError("Рейс с таким ID уже существует.")
        self.__flights[flight.id] = flight
        print(f"Добавлен рейс {flight.id}: {flight.route}")

    def remove_flight(self, flight_id):
        if flight_id in self.__flights:
            del self.__flights[flight_id]
            print(f"Рейс {flight_id} удалён.")
        else:
            print("Рейс не найден.")

    def find_flight(self, flight_id):
        return self.__flights.get(flight_id, None)

    def total_revenue(self):
        return sum(f.total_revenue() for f in self.__flights.values())

    def statistics(self):
        print(f"{self.__name}")
        for f in self.__flights.values():
            print(f.info())
        print(f"Общая выручка: {self.total_revenue()})
 
if __name__ == "__main__":
    airline = Airline("SkyWings")

    f1 = Flight("SU101", "Москва - Париж", 100, 10, 15000, 60000)
    f2 = Flight("SU202", "Москва - Нью-Йорк", 150, 20, 30000, 120000)

    airline.add_flight(f1)
    airline.add_flight(f2)

    c1 = Client("Раяна")
    c1.buy_ticket(f1, "economy")
    c1.buy_ticket(f2, "business")

    Airline.show():
    
