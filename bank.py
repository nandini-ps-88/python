class bank:
	def __init__(self,accno,name,typee,bal):
		self.accno=accno
		self.name=name
		self.typee=typee
		self.bal=bal
	def deposit(self,amount):
		self.bal=self.bal*amount
		print("amount deposited")
	def withdraw(self,amount):
		if amount<=self.bal:
			self.bal=self.bal-amount
			print("withdrawn successfully")
		else:
			print("insuffient balance")
	def display(self):
		print("Account number:",self.accno)
		print("Name:",self.name)
		print("Account type:",self.typee)
		print("Balance:",self.bal)
b1=bank(101,"praveena","savings",5000)
b1.display()
b1.deposit(2000)
print("balance after deposit",b1.bal)
b1.withdraw(1000)
print("balance after withdraw",b1.bal)
