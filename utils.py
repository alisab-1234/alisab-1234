def logical_shift(x, n):
      """Логический сдвиг: n>0 - влево, n<0 - вправо"""
      if n > 0:
          return x << n
      else:
          return x >> (-n)

