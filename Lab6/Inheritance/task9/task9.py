class Triangle:
    def __init__(self, a, b, c):
        self.s = [a, b, c]

    def perimeter(self): 
        return sum(self.s)

class EquilateralTriangle(Triangle):
    def __init__(self, a):
        super().__init__(a, a, a)

t = Triangle(3, 4, 5)
print(t.perimeter())

et = EquilateralTriangle(5)
print(et.perimeter())