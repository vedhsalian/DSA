from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area():
        pass

    @abstractmethod
    def perimeter():
        pass

    def description():
        print("This is a shape")

class Square(Shape):
    def __init__(self,side):
        self.s=side


class childsquare(Square):

    def __init__(self, side):
        super().__init__(side)

    def description():
        pass


#square1=Square(5)
sc1=childsquare(4)
#square1.area()