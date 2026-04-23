class Polynomial:
    def __init__(self, coeff):
        self.coeff = coeff
    
    def __call__(self, x):
        return sum(c * (x ** i) for i, c in enumerate(self.coeff))
    
    def __add__(self, other):
        max_len = max(len(self.coeff), len(other.coeff))
        new_coeff = [0] * max_len
        for i, c in enumerate(self.coeff): new_coeff[i] += c
        for i, c in enumerate(other.coeff): new_coeff[i] += c
        return Polynomial(new_coeff)
    
poly1 = Polynomial([1, 2, 3]) 
print(poly1(0)) 
print(poly1(1)) 
print(poly1(2))  