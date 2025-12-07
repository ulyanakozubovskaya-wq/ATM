
import time
from operator import truediv

print(time.ctime())

class ATM:
    def __init__(self):
        self.balance = 100
        self.history = []
        self.OPERATION = ("Проверить баланс", "Снять наличные", "Пополнить баланс", "История операций")
        self.PIN = "125"
        self.entered = False

    def check_balance(self):
        print("Баланс: ", self.balance)
        self.history.append(("Просмотр баланса", time.ctime()))

    def cash_withdrawal(self):
        summ = int(input("Введите сумму: "))
        if self.balance >= summ:
            self.balance -= summ
            print("Снятие наличных", summ)
            self.history.append(("Снятие наличных", summ, time.ctime()))
            print("Остаток баланса: ", self.balance)
        else:
            print("Недостаточно средаств")

    def deposit_cash(self):
        summ = int(input("Введите сумму: "))
        self.balance += summ
        print("Пополнение баланса", summ)
        self.history.append(("Пополнение баланса", summ, time.ctime()))
        print("Остаток баланса: ", self.balance)

    def history_op(self):
        print("История операций: ", self.history)

    def go_out(self):
        print("Выход")
    def enter(self):
        for attempt in range(3):
            pin_input = input("Введите Пин-код")
            if pin_input == self.PIN:
                self.entered = True
                print("Пин-код принят")
                self.history.append(("Вход в систему", time.ctime()))
                return True
            else:
                print(f"Неверные пин-код. Осталось попяток {2-attempt}")

        print("Система заблокирована")
        return False


    def run(self):
        while True:
            print(
                """1. Проверить баланс
                    \n2. Снять деньги
                    \n3. Пополнить счет
                    \n4. История операций
                    \n5. Выйти """)

            command = input()
            if command == "1":
                self.check_balance()
            elif command == "2":
                self.cash_withdrawal()
            elif command == "3":
                self.deposit_cash()
            elif command == "4":
                self.history_op()
            elif command == "5":
                self.go_out()
                break

atm = ATM()
if atm.enter():
    atm.run()
