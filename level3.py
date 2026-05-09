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
        return (
            f"Прямокутник(({self.x1}, {self.y1}, {self.x2}, {self.y2}), "
            f"Площа={self.square()}, Периметр={self.perimeter()})"
        )

class HashTable:
    def __init__(self, size):
        self.size = size
        self.a_const = 0.618033
        self.table = [[] for _ in range(size)]

    def hash_function(self, key):
        fractional_part = (key * self.a_const) % 1
        return int(self.size * fractional_part)

    def insert(self, item):
        key = item.square()
        index = self.hash_function(key)
        self.table[index].append(item)
        return index

    def delete_by_perimeter(self, limit):
        deleted_count = 0
        for i in range(self.size):
            old_len = len(self.table[i])
            self.table[i] = [item for item in self.table[i] if item.perimeter() <= limit]
            deleted_count += old_len - len(self.table[i])
        return deleted_count

    def print_table(self, title="Вміст таблиці:"):
        print(title)
        for i in range(self.size):
            if len(self.table[i]) == 0:
                print(f"[{i}] -> ---")
            else:
                chain = " -> ".join(str(item) for item in self.table[i])
                print(f"[{i}] -> {chain}")


def main():
    table = HashTable(8)

    rectangles = [
        Rectangle(1, 1, 4, 4),      # P = 12
        Rectangle(2, 1, 5, 6),      # P = 16
        Rectangle(25, 25, 150, 150),# P = 500
        Rectangle(2, 5, 3, 6),      # P = 4
        Rectangle(10, 15, 100, 100) # P = 350
    ]

    print("Вставка елементів у хеш-таблицю:")
    for rect in rectangles:
        idx = table.insert(rect)
        print(f"Площа {rect.square()} -> індекс {idx}")

    print()
    table.print_table("Хеш-таблиця до видалення:")

    perimeter_limit = 100
    deleted = table.delete_by_perimeter(perimeter_limit)
    print(f"\nВидалено елементів (периметр > {perimeter_limit}): {deleted}\n")
    table.print_table("Хеш-таблиця після видалення:")


if __name__ == "__main__":
    main()
