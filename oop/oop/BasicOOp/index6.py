class Computer:
    def __init__(self,id, hourly_rate):
        self._id = id
        self.__hourly_rate = hourly_rate 
        self. __is_busy = False
        self._current_client = None 
        self._start_time =0
       
    @property
    def id(self):
        return self._id 

    @property
    def hourly_rate (self):
         return self.__hourly_rate 

    @hourly_rate.setter
    def hourly_rate (self, new_rate):
        if new_rate >=50 and new_rate<=1000:
            self.__hourly_rate = new_rate

        def start_session(self,client,hours):
            if self._is_busy:
            print("Занят комп")
            return False
        
        cost = self.hourly_rate * hours
        if client.py(cost):
            self._is_busy = True
            self.__current_client = hours 
            print(f"{client} занял комп {self.id} на {hours}час,за {cost} сом ") 
        else:
            print(f"Клиента {client.name} не хватает денег") 

    def end_session(self):#заверщает сессию,считает оплату
     if not self._is_busy = False
     income = self.hourly_rate*self._start_time
     client_name = self.current_client.name
     print("Сессия завершена")
     self.current_client = None
     self.start_time = 0
     return income
    
    def info(self):
        status = 'Занят' if self.__is_busy else "Свободен"
        return f"комп {self.id} {status} {self.hourly_rate} сом/ч"
    
    class Client:
        def __init__(self,name,balance):
            self.name = name
            self._balance = balance #звщищённыйы атрибутр

        @property
        def balance(self):
            return self._balance
        
        @balance.setter
        def balance(self, new_balance):
            if new_balance <0 :
             print("Баланс не может быть отрицателбным")

      def pay(self,amount):#уменьшает баланс,если хватает денег,
        if amount <= self._balance:
            self._balance -= amount
            return True
            return False
        
        def info(self):
            print(f"Имя: {self.name} на карте: {self._balance} сом")

    class Club:
        def __init__(self,name):
            self.name = name
            self.computers = []
            self._income = 0 #защищённый атрибутр,выручка клуба
        
    def add_computer(self,computer):
        self.computers.append(computer)
        print(f"Комп добавлен {computer.id} с тарифом {computer.hourly_rate} сом/ч")

def find_free_computer(self):#находит свободный комп
    for comp in self.computers:
        if comp._is_bisy == False:
            return comp
        return None
    
    def serve_client(self,client,hours):#запускает сессию для клиента
        free_comp = self.find_free_computer()
        if not free_comp:
          print("Нет свободных компов")
          return
        if free_comp.start_session(client,hours):
            self._income += free_comp.hourly_rate * hours

            def end_all_sessions(self):#завершает все активные сессии
                for comp in self.computers:
                    self._income += comp.end_session()
                    print(comp.info())
                    print(f"Выручка клуба {self._income} сом")

                @property
                def income(self):
                    return self._income
                
            b = Club("HunerHunerClub")
            b.add_computer(Computer)
            def show_status(self):#показывает состояние всех компьютеров и доход
                pass 