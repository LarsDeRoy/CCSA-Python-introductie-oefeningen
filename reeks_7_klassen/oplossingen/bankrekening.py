class BankRekening:
    def __init__(self, naam, reknr, bedrag=0):
        self.naam = naam
        self.reknr = reknr
        self.bedrag = bedrag

    def __str__(self) -> str:
        return f'{self.naam}, {self.reknr}, bedrag: {self.bedrag}'

    def __repr__(self) -> str:
        return f"BankRekening('{self.naam}', '{self.reknr}', {self.bedrag})"

    def storten(self, n):
        self.bedrag += n
    
    def afhalen(self, n):
        self.bedrag -= n

# b1 = BankRekening('Jan Jansen', '001457894501', 10000)
# b2 = BankRekening('Peter Peeters', '842457894511', 10000)
# b1.storten(250)
# b1.afhalen(1000)
# b2.afhalen(300)
# print(str(b1))
# print(b2)
# print(repr(b2))
# b3 = BankRekening('David Davidse', '002457896312')
# b3.storten(112)
# print(b3)
# print(repr(b3))