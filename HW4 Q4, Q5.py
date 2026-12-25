# Complex Numbers 
# --------------------------------------
def add_complex(z1, z2):
    return ComplexRI(z1.real+z2.real, z1.imag+z2.imag)

def mul_complex(z1, z2):
    return ComplexMA(z1.magnitude*z2.magnitude,z1.angle+z2.angle)

from math import atan2
class ComplexRI(object):
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag
    @property
    def magnitude(self):
        return (self.real ** 2 + self.imag ** 2) ** 0.5
    @property
    def angle(self):
        return atan2(self.imag, self.real)
    def __repr__(self):
        return 'ComplexRI({0}, {1})'.format(self.real, self.imag)

from math import sin, cos
class ComplexMA(object):
    def __init__(self, magnitude, angle):
        self.magnitude = magnitude
        self.angle = angle
    @property
    def real(self):
        return self.magnitude * cos(self.angle)
    @property
    def imag(self):
        return self.magnitude * sin(self.angle)
    def __repr__(self):
        return 'ComplexMA({0}, {1})'.format(self.magnitude, self.angle)
'''
>>> from math import pi
>>> add_complex(ComplexRI(1, 2), ComplexMA(2, pi/2))
ComplexRI(1.0000000000000002, 4.0)
>>> mul_complex(ComplexRI(0, 1), ComplexRI(0, 1))
ComplexMA(1.0, 3.141592653589793)
'''
ComplexRI.__add__ = lambda self, other: add_complex(self,other)
ComplexMA.__add__ = lambda self, other: add_complex(self,other)
ComplexRI.__mul__ = lambda self, other: mul_complex(self,other)
ComplexMA.__mul__ = lambda self, other: mul_complex(self,other)
'''
>>> ComplexRI(1, 2) + ComplexMA(2, 0)
ComplexRI(3.0, 2.0)
>>> ComplexRI(0, 1) * ComplexRI(0, 1)
ComplexMA(1.0, 3.141592653589793)
'''
# --------------------------------------
# Generic Functions 
# --------------------------------------
from math import gcd
class Rational(object):
    def __init__(self, numer, denom):
        g = gcd(numer, denom)
        self.numer = numer // g
        self.denom = denom // g
    def __repr__(self):
        return 'Rational({0}, {1})'.format(self.numer, self.denom)
def add_rational(x, y):
    nx, dx = x.numer, x.denom
    ny, dy = y.numer, y.denom
    return Rational(nx * dy + ny * dx, dx * dy)

def mul_rational(x, y):
    return Rational(x.numer * y.numer, x.denom*y.denom)

def iscomplex(z):
    return type(z) in (ComplexRI, ComplexMA)
def isrational(z):
    return type(z) == Rational

def add_complex_and_rational(z, r):
    return ComplexRI(z.real + r.numer/r.denom, z.imag)

def add(z1, z2):
    """Add z1 and z2, which may be complex or rational."""
    if iscomplex(z1) and iscomplex(z2):
        return add_complex(z1, z2)
    elif iscomplex(z1) and isrational(z2):
        return add_complex_and_rational(z1, z2)
    elif isrational(z1) and iscomplex(z2):
        return add_complex_and_rational(z2, z1)
    else:
        return add_rational(z1, z2)

def type_tag(x):
    return type_tag.tags[type(x)]

type_tag.tags = {ComplexRI: 'com',ComplexMA: 'com', Rational: 'rat'}
def add(z1, z2):
    types = (type_tag(z1), type_tag(z2))
    return add.implementations[types](z1, z2)

add.implementations = {}
add.implementations[('com', 'com')] = add_complex
add.implementations[('com', 'rat')] = add_complex_and_rational
add.implementations[('rat', 'com')] = lambda x, y: add_complex_and_rational(y, x)
add.implementations[('rat', 'rat')] = add_rational
'''
>>> add(ComplexRI(1.5, 0), Rational(3, 2))
ComplexRI(3.0, 0)
>>> add(Rational(5, 3), Rational(1, 2))
Rational(13, 6)
'''
# --------------------------------------
# Data-directed programming
# --------------------------------------
def apply(operator_name, x, y):
    tags = (type_tag(x), type_tag(y))
    key = (operator_name, tags)
    return apply.implementations[key](x, y)
def mul_complex_and_rational(z, r):
    return ComplexMA(z.magnitude * r.numer / r.denom, z.angle)
mul_rational_and_complex = lambda r, z: mul_complex_and_rational(z, r)
apply.implementations = {('mul', ('com', 'com')): mul_complex,
			('mul', ('com', 'rat')): mul_complex_and_rational,
			('mul', ('rat', 'com')): mul_rational_and_complex,
			('mul', ('rat', 'rat')): mul_rational}
adders = add.implementations.items()
apply.implementations.update({('add', tags):fn for (tags, fn) in adders})

'''
>>> apply('add', ComplexRI(1.5, 0), Rational(3, 2))
ComplexRI(3.0, 0)
>>> apply('mul', Rational(1, 2), ComplexMA(10, 1))
ComplexMA(5.0, 1)
'''
# --------------------------------------
# Coercion
# --------------------------------------
print(apply('add', ComplexRI(1.5, 0), Rational(3, 2)))
print(apply('mul', Rational(1, 2), ComplexMA(10, 1)))

# Start of Q4: Exponential part
class Exponential(object):
    def __init__(self, base, exp):
        self.base = base
        self.exp = exp
    def __repr__(self):
        return 'Exponential({0}, {1})'.format(self.base, self.exp)
    
# adding the exponential type to the type_tag dictionary
type_tag.tags[Exponential] = 'exp'


def add_exponential(x, y):
    if x.exp == y.exp:
        return Exponential(x.base + y.base, x.exp)
    # making the bigger exponent the same as the smaller exponent and adding the bases together
    if (x.exp>y.exp):
        diff = x.exp-y.exp
        newBase = x.base*(10**diff)
        return Exponential(newBase + y.base, y.exp)
    if (x.exp<y.exp):
        diff = y.exp-x.exp
        newBase = y.base*(10**diff)
        return Exponential(x.base + newBase, x.exp)

def mul_exponential(x, y):
    # multiplying the bases and adding the exponents together
    return Exponential(x.base*y.base, x.exp+y.exp)

# adding to dictionary of implementations for the apply function
apply.implementations[('add', ('exp', 'exp'))] = add_exponential
apply.implementations[('mul', ('exp', 'exp'))] = mul_exponential
    


def add_exponential_and_complex(e, z):
    # adding real part of complex number to the exponential number and returning a new complex number with the same imaginary part
    return ComplexRI(z.real + e.base*(10**e.exp), z.imag)

apply.implementations[('add', ('exp', 'com'))] = add_exponential_and_complex
apply.implementations[('add', ('com', 'exp'))] = lambda z, e: add_exponential_and_complex(e, z)

def mul_exponential_and_complex(e, z):
    # same concept 
    return ComplexMA(z.magnitude * e.base*(10**e.exp), z.angle)

apply.implementations[('mul', ('exp', 'com'))] = mul_exponential_and_complex
apply.implementations[('mul', ('com', 'exp'))] = lambda z, e: mul_exponential_and_complex(e, z)


def add_exponential_and_rational(e, r):
    # if exp positive, multiply base by 10^e and adding to rat num, else same but negative and multiply rat denom by 10^-e
    if e.exp >0:
        return Rational(e.base*(10**e.exp)*r.denom + r.numer, r.denom)
    else:
        return Rational(e.base*r.denom + r.numer*(10**(-e.exp)), r.denom*(10**(-e.exp)))


apply.implementations[('add', ('exp', 'rat'))] = add_exponential_and_rational
apply.implementations[('add', ('rat', 'exp'))] = lambda r,e: add_exponential_and_rational(e,r)

def mul_exponential_and_rational(e, r):
    # same concept as add_exponential_and_rational, but multiply instead of add
    if e.exp >0:
        return Rational(e.base*(10**e.exp)*r.numer, r.denom)
    else:
        return Rational(e.base*r.numer, r.denom*(10**(-e.exp)))

apply.implementations[('mul', ('exp', 'rat'))] = mul_exponential_and_rational
apply.implementations[('mul', ('rat', 'exp'))] = lambda r,e: mul_exponential_and_rational(e,r)

#Test runs for funcs:
print("\n\n\n")
print(apply('add', Exponential(2, -4), Rational(3, 4)))   
print(apply('add', Exponential(2, -4), ComplexRI(3, 4)))
print(apply('add', Exponential(2, -4), Exponential(3, -5)))
print(apply('mul', Exponential(2, -4), ComplexMA(10, 1)))
print(apply('mul', Exponential(2, -4), Rational(1, 3)))
