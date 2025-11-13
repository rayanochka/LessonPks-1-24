# title название книги
# author - автор
# year - год издания
# is_available - доступна ли книга в библиотеке (по умолчанию True)
# создать метод info() — выводит информацию о
# книге в виде:
# "Название: <title>, Автор: <author>, Год: <year>"
# создать метод borrow() если книга доступна,
# делает is_available = False
# создать метод return_book() — делает is_available = True
class Book:
    def __init__(self,title,author,year):
        self.title = title
        self.author = author
        self.year = year
        self.is_available = True

    def brrow(self):
        if self.is_available:
            self.is_available = False
            return self.is_available
        
    def return_book(self):
        self.is_available = True
        return self.is_available
    
    def info(self):
        return f"Название: {self.title},Автор: { self.author},Год:{self.year},Доступность: {self.is_available}"
    
book1 = Book('Война и мир',"Лев Толстой",1867)# экземпляр
book1.brrow()
massage = book1.info()
print(massage)
book1.return_book()
massage = book1.info()
print(massage)
#######
class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self,amout):
        if amout <=0:
           print("Сумма должна быть положительной")
           return
        self.balance +=amout
        print(f"{self.owner} пополнил счет на {amout}сом,теперь у вас {self.balance}сом")
 
    def withdraw(self,amout):
        if amout <=0:
           print("Сумма должна быть положительной")
           return
        if amout > self.balance:
            print("Недостаточно средств")
            return
        self.balance-= amout
        print(f"{self.owner} снял со счета{amout}сом,теперь у вас {self.balance}сом")

    def info(self):
        return f"Владелец: {self.owner} Ваш баланс: {self.balance}сом"
    
class Bank:
    def __init__(self,name):
        self.name = name
        self.accounts = []

    def open_accoount(self,owner): #создаёт новый счёт
        account = BankAccount(owner)
        self.accounts.append(account)
        print(f"Открыть новый счёт для {owner} в банке.{self.name}")
        return account

    def find_account(self,owner):#возвращает счёт по имени 
        for acc in self.accounts:
            if acc.owner == owner:
                return acc
        print(f"Счёт на имя: {owner} не найден")
        return None
    
    def transfer(self,from_owner,to_owner,amount):#перевод денег между счетами
        from_acc =self.find_account(from_owner)
        to_acc = self.find_account(to_owner)
        if not from_acc or not to_acc:
            print("Перевод невозможен")
            return
        from_acc.withdraw(amount)
        to_acc.deposit(amount)
        print(f"Перевод{amount} сом от {from_owner} к {to_owner} выполнен")

bank = Bank("PKS Банк")
acc1 = bank.open_account('Шодияна')
acc1 = bank.open_account('Абай')
acc1.deposit(3000)
acc1.deposit(19000)
bank.transfer('Шодияна','Абай',3200)
acc1.info()
acc1.info()

