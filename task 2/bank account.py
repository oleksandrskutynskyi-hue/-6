class BankAccount:
    def __init__(self, owner, initial_balance=0):
        self.owner = owner
        self.__balance = initial_balance  

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"{self.owner}: Поповнено на {amount}. Новий баланс: {self.__balance}")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"{self.owner}: Знято {amount}. Залишок: {self.__balance}")
        else:
            print(f"{self.owner}: Недостатньо коштів або некоректна сума!")

    def get_balance(self):
        return self.__balance


acc1 = BankAccount("Олександр", 100000)
acc2 = BankAccount("Марія", 5000)
acc3 = BankAccount("Дмитро", 50)

acc1.deposit(500)
acc2.withdraw(200)
acc3.withdraw(100)
