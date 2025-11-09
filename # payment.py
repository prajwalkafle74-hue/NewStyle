# payment.py
class Payment:
    def __init__(self, amount):
        self.amount = amount

    def process(self):
        pass

class CashPayment(Payment):
    def __init__(self, amount, cash_given):
        super().__init__(amount)
        self.cash_given = cash_given

    def process(self):
        if self.cash_given < self.amount:
            return f"Not enough cash. You still owe ${self.amount - self.cash_given:.2f}"
        change = self.cash_given - self.amount
        return f"Payment successful! Change to return: ${change:.2f}"

class CardPayment(Payment):
    def __init__(self, amount, card_number):
        super().__init__(amount)
        self.card_number = card_number

    def process(self):
        if len(str(self.card_number)) != 16:
            return "Invalid card number! Payment failed."
        return f"Payment of ${self.amount:.2f} done using card ending with {str(self.card_number)[-4:]}"

# test run
if __name__ == "__main__":
    print("Welcome to Payment System")
    amount = float(input("Enter total amount: $"))
    method = input("Enter payment method (cash/card): ").lower()

    if method == "cash":
        cash = float(input("Enter cash given: $"))
        p = CashPayment(amount, cash)
    elif method == "card":
        card = input("Enter 16-digit card number: ")
        p = CardPayment(amount, card)
    else:
        print("Invalid method")
        exit()

    print(p.process())
