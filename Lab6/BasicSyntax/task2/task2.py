class Balance:
    def __init__(self):
        self.left = 0
        self.right = 0
    
    def add_left(self, weight):
        self.left += weight
    
    def add_right(self, weight):
        self.right += weight
    
    def result(self):
        if self.left == self.right:
            return "="
        elif self.left > self.right:
            return "L"
        else:
            return "R"

balance = Balance()
balance.add_right(18)
balance.add_left(5)
balance.add_left(2)
print(balance.result())  