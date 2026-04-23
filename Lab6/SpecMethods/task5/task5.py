class ReversedList:
    def __init__(self, lst):
        self.lst = lst
    
    def __len__(self):
        return len(self.lst)
    
    def __getitem__(self, index):
        if index < 0 or index >= len(self.lst):
            raise IndexError("Index out of range")
        return self.lst[len(self.lst) - 1 - index]

r1 = ReversedList([10, 20, 30])
for i in range(len(r1)):
    print(r1[i])  

r1 = ReversedList([1])
print(len(r1))  

r1 = ReversedList([10])
print(len(r1))  
print(r1[0])    