# Write a program to create a class Computer with a private attribute max_price and methods sell(to display) the selling price and setmaxprice(change the private attribute max_price). Now create an object for the class Computer. Try changing the value of max price and use the sell function to display the updated price. Use a setter function to update the value and again display the price.
class Computer:
    def __init__(self):
        self.__maxprize = 900

    def sell(self):
        print("Selling Prize: ", format(self.__maxprize))
    def setMaxPrize(self, prize):
        self.__maxprize = prize

c = Computer()
c.sell()
c.__maxprize = 1000
c.sell()
c.setMaxPrize(1000)
c.sell()


