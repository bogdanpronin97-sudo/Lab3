class Fraction(object):
    def __init__(self, num, den):
        if den == 0:
            raise ValueError("Знаменатель не может быть равен 0")

        self.__num = num
        self.__den = den
        self.reduce()

    def __str__(self):
        return "%d/%d" % (self.__num, self.__den)

    def reduce(self):
        g = Fraction.gcd(abs(self.__num), abs(self.__den))
        self.__num //= g
        self.__den //= g

        # знак переносим в числитель
        if self.__den < 0:
            self.__num *= -1
            self.__den *= -1

    @staticmethod
    def gcd(n, m):
        if m == 0:
            return n
        else:
            return Fraction.gcd(m, n % m)

    # -frac
    def __neg__(self):
        return Fraction(-self.__num, self.__den)

    # ~frac
    def __invert__(self):
        return Fraction(self.__den, self.__num)

    # frac ** n
    def __pow__(self, power):
        return Fraction(self.__num ** power,
                        self.__den ** power)

    # float(frac)
    def __float__(self):
        return self.__num / self.__den

    # int(frac)
    def __int__(self):
        return self.__num // self.__den


# Проверка
frac = Fraction(7, 2)

print(-frac)         # -7/2
print(~frac)         # 2/7
print(frac ** 2)     # 49/4
print(float(frac))   # 3.5
print(int(frac))     # 3
