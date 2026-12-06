# Hybrid Inheritance

# Combines Hierarchical and Multiple inheritance in a single structure.

# Hybrid Inheritance
# Combines Hierarchical and Multiple inheritance in a single structure.

class BankAccount:      # Base / Grandparent Class
    def __init__(self, holder, balance=0, **kwargs):
        super().__init__(**kwargs)
        self.holder = holder
        self.balance = balance
        
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ₹{amount}. Balance: ₹{self.balance:.2f}")


class SavingsAccount(BankAccount):      # Branch 1 (Hierarchical)
    def __init__(self, interest_rate=0.06, **kwargs):
        super().__init__(**kwargs)
        self.interest_rate = interest_rate
        
    def add_interest(self):
        interest = self.balance * self.interest_rate
        print("Adding annual savings interest...")
        self.deposit(interest)


class LoanAccount(BankAccount):         # Branch 2 (Hierarchical)
    def __init__(self, loan_due=0, **kwargs):
        super().__init__(**kwargs)
        self.loan_due = loan_due
        
    def pay_emi(self, amount):
        if amount <= self.balance and self.loan_due > 0:
            self.balance -= amount
            self.loan_due -= amount
            print(f"Paid EMI of ₹{amount}. Remaining Loan: ₹{self.loan_due:.2f} | Balance: ₹{self.balance:.2f}")
        else:
            print("EMI payment failed!")


class SmartComboAccount(SavingsAccount, LoanAccount):   # Child Class (Multiple)
    def __init__(self, holder, balance=0, interest_rate=0.06, loan_due=0):
        # super() passes keyword arguments cleanly through the diamond chain
        super().__init__(
            holder=holder,
            balance=balance,
            interest_rate=interest_rate,
            loan_due=loan_due
        )
        
    def account_summary(self):
        print(f"Holder: {self.holder} | Savings: ₹{self.balance:.2f} | Loan Due: ₹{self.loan_due:.2f}")


# --- Usage ---
combo = SmartComboAccount("Aravindh", balance=25000, interest_rate=0.06, loan_due=10000)
combo.account_summary()   # Defined in SmartComboAccount
combo.add_interest()      # Inherited from SavingsAccount
combo.pay_emi(5000)       # Inherited from LoanAccount