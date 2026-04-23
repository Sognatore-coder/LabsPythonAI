class Selector:
    def __init__(self, numbers):
        self.numbers = numbers
    
    def get_odds(self):
        return [n for n in self.numbers if n % 2 != 0]
    
    def get_evens(self):
        return [n for n in self.numbers if n % 2 == 0]


selector = Selector([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(selector.get_odds())   
print(selector.get_evens())  