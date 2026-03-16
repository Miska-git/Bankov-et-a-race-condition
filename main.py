import time
import threading
from random import randint


class BankAccount:
    def __init__(self, balance):
        self.balance = balance
        self.lock = threading.Lock()

    def withdraw(self, amount):
        with self.lock:
            if self.balance >= amount:
                new_balance = self.balance - amount
                time.sleep(0.0001)
                self.balance = new_balance
                return True
            return False


def client(account, amount):
    success = account.withdraw(amount)
    if success:
        successful_withdrawals.append(amount)
    else:
        failed_withdrawals.append(amount)


account = BankAccount(5000)
threads = []


successful_withdrawals = []
failed_withdrawals = []

for i in range(10):
    amount = randint(1, 1000)
    t = threading.Thread(target=client, args=(account, amount))
    threads.append(t)

for thread in threads:
    thread.start()

for thread in threads:
    thread.join()

print("\n*********************************** VÝSLEDOK ***************************************")
print(f"Úspešné výbery: {successful_withdrawals}")
print(f"Neúspešné výbery: {failed_withdrawals}")
print(f"Konečný zostatok: {account.balance}")