class BankAccount:
    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self.is_active = True
        self._history = []
        self._balance = 0
        self.balance = balance
        self.is_active = is_active

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("حساب مسدود است")
        if value < 0:
            raise ValueError("موجودی نمیتواند منفی باشد")
        self._balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")
        self.balance = self._balance + amount
        self._history.append(f"Deposit: {amount}")

    deposite = deposit

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")
        if amount > self._balance:
            raise ValueError("موجودی کافی نیست")
        self.balance = self._balance - amount
        self._history.append(f"Withdraw: {amount}")

    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"حساب {self.owner} | موجودی: {self._balance} تومان"

    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self._balance!r})"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self._balance == other._balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self._balance < other._balance

    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return BankAccount(f"{self.owner} & {other.owner}", self._balance + other._balance)

    def __iadd__(self, amount):
        self.deposit(amount)
        return self
        
    def close_account(self):
        self.is_active = False

    def __float__(self):
        return float(self._balance)

    def __bool__(self):
        if not self.is_active:
            return False
        if self._balance == 0:
            return False
        return True


def main():
    account = BankAccount("Ali", 5000)
    print(account)

    try:
        account.deposit(2000)
        account.withdraw(1000)
        print(account.history)
        print(len(account))
    except ValueError as e:
        print(e)

    try:
        account.balance = -500
    except ValueError as e:
        print(e)

    acc2 = BankAccount("Reza", 3000)

    print(account == acc2)
    print(account > acc2)

    acc3 = account + acc2
    print(acc3)

    account.close_account()
    try:
        account.deposit(1000)
    except ValueError as e:
        print(e)

    print(float(account))

    if account:
        print("حساب فعال است و موجودی دارد")
    else:
        print("حساب غیرفعال است یا موجودی ندارد")


if __name__ == "__main__":
    main()
