import math

class Rectangle:
    def __init__(self, x1, y1, x2, y2):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2

    def square(self):
        width = abs(self.x2 - self.x1)
        height = abs(self.y2 - self.y1)
        return width * height

    def perimeter(self):
        width = abs(self.x2 - self.x1)
        height = abs(self.y2 - self.y1)
        return 2 * (width + height)

    def __str__(self):
        return f"Прямокутник (Площа: {self.square()}, Периметр: {self.perimeter()})"
    
class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size
        self.A = 0.618033

    def hash_function(self, key):
        val = key * self.A
        fractional_part = val - math.floor(val)
        return math.floor(self.size * fractional_part)

    def insert(self, item):
        key = item.square()
        index = self.hash_function(key)

        start_index = index
        while self.table[index] is not None:
            index = (index + 1) % self.size
            if index == start_index:
                print("Таблиця переповнена!")
                return
            
        self.table[index] = item

    def print_table(self):
        print("Вміст таблиці:")
        for i in range(self.size):
            if self.table[i] is None:
                print(f"[{i}] -> ---")
            else:
                print(f"[{i}] -> {self.table[i]}")

table = HashTable(8)

rectangles = [
    Rectangle(1, 1, 4, 4),  
    Rectangle(2, 1, 5, 6),  
    Rectangle(25, 25, 150, 150),  
    Rectangle(2, 5, 3, 6),  
    Rectangle(10, 15, 100, 100)   
]

for rect in rectangles:
    table.insert(rect)

table.print_table()