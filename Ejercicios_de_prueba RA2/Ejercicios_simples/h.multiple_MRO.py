class A:
    def saludo(self):
        return "A"

class B:
    def saludo(self):
        return "B"

class C(A, B):
    pass

class D(B, A):
    pass

print(C().saludo())
print(D().saludo())
print([x.__name__ for x in C.__mro__])

