

# + -> or
# * -> and
# - -> not
# >> -> implica
class Proposition():
    def __init__(self, value : bool):
        self.value = value

    def __add__(self, other):
        if type(other) == Proposition:
            if self.value or other.value:
                return Proposition(True)

            return Proposition(False)
    
    def __mul__(self, other):
        if type(other) == Proposition:
            if self.value and other.value:
                return Proposition(True)

            return Proposition(False)

    def __neg__(self):
        if self.value:
            return Proposition(False)
        
        return Proposition(True)

    def __rshift__(self, other):
        if type(other) == Proposition:
            body = -self + other
            if body.value:
                return Proposition(True)

            return Proposition(False)

    def ssi(self, other):
        if type(other) == Proposition:
            body = (self >> other) * (other >> self)
            if body.value:
                return Proposition(True)
            
            return Proposition(False)
    
    def __str__(self):
        return f"{self.value}"

A = Proposition(True)
B = Proposition(False)
D = Proposition(True)
C = A.ssi(B + D.ssi(A)) >> D
sC = 'A.ssi(B + D.ssi(A)) >> D'

print(C)
