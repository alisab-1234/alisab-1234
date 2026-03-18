from utils import logical_shift

x = int(input("Введите число (0-255): "))

print("Логический сдвиг:")
print("Влево на 1:", logical_shift(x, 1))
print("Вправо на 1:", logical_shift(x, -1))
