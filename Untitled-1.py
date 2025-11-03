class computer:
    def __init__(self):
        self.__maxprice = 900
    def sell(self):
        print("selling price: {}" .format(self.__maxprice))
    def setmaxprice(self, price):
        self.__maxprice = price
c = computer()
c.sell()
c.__maxprice = 1000
c.sell()
c.setmaxprice(290)
c.sell()
class point:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y
    def __str__(self):
        return "({0}, {1})".format(self.x, self.y)
p1 = point(2.3)
print(p1)
class myclass:
    __privateVar = 27;
    def __privMeth(self):
        print("i'm inside class myclass")
    def hello(self):
        print("private variable alue:" ,myclass.__privateVar)
foo = myclass()
foo.hello()
foo.__privMeth()