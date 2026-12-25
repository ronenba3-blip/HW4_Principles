import datetime

#--------------------------------------------------------------------------------------------------------part1

class Date(object):
    def __init__(self, day=None, month=None, year=None):
        if day is None: self.day = datetime.date.today().day
        else: self.day = day

        if month is None: self.month = datetime.date.today().month
        else: self.month = month

        if year is None: self.year = datetime.date.today().year
        else: self.year = year

    def __str__(self):
        return f'{self.day:02d}/{self.month:02d}/{self.year}'

class Temperature(Date):
    def __init__(self, temperature, day=None, month=None, year=None):
        super().__init__(day, month, year)
        self.temperature = temperature

    def __str__(self):
        if self.temperature == 0:
            return f'0.0°C:' + Date.__str__(self)
        return f'{self.temperature:+.1f}°C:' + Date.__str__(self)

    def compareTemp(self, other):
        if self.temperature > other.temperature:
            return self
        return other

class Location(object):
    def __init__(self, location):
        self.location = location
        self.temperature_list = []

    def addTemp(self, *temperature):
        self.temperature_list.extend(temperature)

    def printLocation(self):
        if not self.temperature_list:
            print(f'{self.location}\nno temperature measurements available')
        else:
            items = " ".join(str(temp) for temp in self.temperature_list)
            print(f"{self.location}\n{items}")

    def getAverage(self):
        count = 0
        total = 0
        for temp in self.temperature_list:
            count += 1
            total += temp.temperature
        if count == 0:
            return None
        return total / count

    def getMaxTemp(self):
        if not self.temperature_list:
            return None
        max_temp = self.temperature_list[0]
        for temp in self.temperature_list:
            if temp.temperature > max_temp.temperature:
                max_temp = temp
        return max_temp

# d1 = Date(1, 12, 2026)
# d2 = Date()
# print(d1, '-', d2)
# t1 = Temperature(-12,1,12, 2026)
# t2 = Temperature( 0 )
# t3 = Temperature(32, 20, 8, 2026)
# print(t1, ',', t2, ',', t3)
# print( t1.compareTemp( t3 ) )
# loc1 = Location( 'London' )
# loc1.printLocation()
# loc1.addTemp(Temperature( 9 ),Temperature( 7, 1, 12, 2026 ), Temperature( 23, 21, 8, 2026 ),Temperature( 16, 4, 5, 2026 ) )
# loc1.printLocation()
# print(loc1.getAverage( ))
# print( loc1.getMaxTemp( ) )
# loc2 = Location('Berlin')
# loc2.addTemp(Temperature( 6 ),Temperature( 28, 12, 8, 2026 ), Temperature( 3, 1, 12, 2026 ),Temperature( -3, 12, 12, 2026 ) )
# loc2.printLocation( )
# print(loc2.getAverage( ))

#--------------------------------------------------------------------------------------------------------part2
### Our custom OOP
def make_class(attrs, base=None):
    """Return a new class (a dispatch dictionary) with given class attributes"""
    print('class attributes',attrs)
    # Getter: class attribute (looks in this class, then base)
    def get(name):
        if name in attrs: return attrs[name]
        elif base:        return base['get'](name)

    # Setter: class attribute (always sets in this class)
    def set(name, value): attrs[name] = value

    # Return a new initialized object instance (a dispatch dictionary)
    def new(*args):
        # instance attributes (hides encapsulating function's attrs)
        attrs = {}
        #print('object attributes',attrs)
        # Getter: instance attribute (looks in object, then class (binds self if callable))
        def get(name):
            if name in attrs:       return attrs[name]
            else:
                value = cls['get'](name)
                if callable(value): return lambda *args: value(obj, *args)
                else:               return value

        # Setter: instance attribute (always sets in object)
        def set(name, value):       attrs[name] = value

        # instance dictionary
        obj = { 'get': get, 'set': set }

        # calls constructor if present
        init = get('__init__')
        if init: init(*args)
        print( 'object attributes: ',attrs)
        return obj

    # class dictionary
    cls = { 'get': get, 'set': set, 'new': new }
    return cls

# def make_date_class():
#     def __init__(self,day=None, month=None, year=None):
#         if day is None: self['set']('day', datetime.date.today().day)
#         else: self['set']('day', day)
#         if month is None: self['set']('month', datetime.date.today().month)
#         else: self['set']('month', month)
#         if year is None: self['set']('year', datetime.date.today().year)
#         else: self['set']('year', year)
#
#     def str(self):
#         return f'{self['get']('day'):02d}/{self['get']('month'):02d}/{self['get']('year')}'
#
#     return make_class(locals())

#Date1 = make_date_class()
#
# def make_temperature_class(base=Date1):
#     def __init__(self,temperature, day=None, month=None, year=None):
#         base['get']('__init__')(self, day, month, year)
#         self['set']('temperature', temperature)
#
#     def str(self):
#         if self['get']('temperature') == 0: return f'0.0°C:' + f'{self['get']('day'):02d}/{self['get']('month'):02d}/{self['get']('year')}'
#         return f'{self['get']('temperature'):+.1f}°C:' + f'{self['get']('day'):02d}/{self['get']('month'):02d}/{self['get']('year')}'
#
#     def compareTemp(self, other):
#         if self['get']('temperature') > other['get']('temperature'):
#             return self
#         return other
#
#     return make_class(locals(),base=Date1)

#Temperature1 = make_temperature_class()
#
# def make_location_class():
#     def __init__(self,location):
#         self['set']('location', location)
#         temp_list = []
#         self['set']('temperature_list', temp_list)
#
#     def addTemp(self, *args):
#         self['get']('temperature_list').extend(args)
#
#     def printLocation(self):
#         if not self['get']('temperature_list'):
#             print(f"{self['get']('location')}\nno temperature measurements available")
#         else:
#             items = " ".join(str(temp['get']('str')()) for temp in self['get']('temperature_list'))
#             print(f"{self['get']('location')}\n{items}")
#
#     def getAverage(self):
#         count = 0
#         total = 0
#         for temp in self['get']('temperature_list'):
#             count += 1
#             total += temp['get']('temperature')
#         if count == 0:
#             return None
#         return total / count
#
#     def getMaxTemp(self):
#         if not self['get']('temperature_list'):
#             return None
#         max_temp = self['get']('temperature_list')[0]
#         for temp in self['get']('temperature_list'):
#             if temp['get']('temperature') > max_temp['get']('temperature'):
#                 max_temp = temp
#         return max_temp
#
#     return make_class(locals())


#Location1 = make_location_class()
#
# d1 = Date1['new']( 1, 12, 2026 )
# d2 = Date1['new']( )
# print( d1[ 'get' ]( 'str' )(), '-', d2[ 'get' ]( 'str' )())
# t1 = Temperature1[ 'new' ]( -12,1,12, 2026 )
# t2 = Temperature1[ 'new' ]( 0 )
# t3 = Temperature1[ 'new' ]( 32, 20, 8, 2026 )
# print(t1['get']('str')(), ',', t2['get']('str')(), ',', t3['get']('str')())
# print( t1[ 'get' ]( 'compareTemp' )( t3 )[ 'get' ]( 'str' )( ) )
# loc1 = Location1[ 'new' ]( 'London' )
# loc1[ 'get' ]( 'printLocation' )( )
# loc1['get']('addTemp')(Temperature1['new']( 9 ),Temperature1['new']( 7, 1, 12, 2026 ),Temperature1['new']( 23, 21, 8, 2026 ),Temperature1['new']( 16, 4, 5, 2026 ) )
# loc1['get']('printLocation')()
# print(loc1['get']('getAverage')())
# print( loc1[ 'get' ]( 'getMaxTemp' )( )[ 'get' ]( 'str' )( ) )
# loc2 = Location1['new']('Berlin')
# loc2['get']('addTemp')(Temperature1['new']( 6 ), Temperature1['new']( 28, 12, 8, 2026 ),Temperature1['new']( 3, 1, 12, 2026 ), Temperature1['new']( -3, 12, 12, 2026 ) )
# loc2['get']('printLocation')()
# print(loc2['get']('getAverage')())

#--------------------------------------------------------------------------------------------------------part3

### Our custom OOP
def make_class1(attrs, cls_name, base=None):
    """Return a new class (a dispatch dictionary) with given class attributes"""
    print('class attributes',attrs)
    # Getter: class attribute (looks in this class, then base)
    def get(name):
        if name in attrs: return attrs[name]
        elif base:        return base['get'](name)

    # Setter: class attribute (always sets in this class)
    def set(name, value): attrs[name] = value

    #type attribute for every class
    attrs['type'] = f'class {cls_name}'

    #description returns true if a class has a __repr__ and __init__
    def description():
        if get('__init__') and get('__repr__'): return f'{attrs['type']} is a regular class'
        elif get('__init__') and get('__repr__'): return f'{attrs['type']} is missing required base class methods: __repr__'
        elif get('__init__') and get('__repr__'): return f'{attrs['type']} is missing required base class methods: __init__'
        else: return f'{attrs['type']} is missing required base class methods: __init__, __repr__'

    # Return a new initialized object instance (a dispatch dictionary)
    def new(*args):
        # instance attributes (hides encapsulating function's attrs)
        attrs = {}
        #print('object attributes',attrs)
        # Getter: instance attribute (looks in object, then class (binds self if callable))
        def get(name):
            if name in attrs:       return attrs[name]
            else:
                value = cls['get'](name)
                if callable(value): return lambda *args: value(obj, *args)
                else:               return value

        # Setter: instance attribute (always sets in object)
        def set(name, value):       attrs[name] = value

        # instance dictionary
        obj = { 'get': get, 'set': set }

        # calls constructor if present
        init = get('__init__')
        if init: init(*args)
        print( 'object attributes: ',attrs)
        return obj

    # class dictionary
    cls = { 'get': get, 'set': set, 'new': new, 'description': description}
    return cls

def make_A_class( ):
    def __init__( self ): pass
    def __repr__( self ): pass
    return make_class1( { '__init__': __init__, '__repr__': __repr__ }, 'A')

def make_B_class( ):
    def __repr__( self ): pass
    return make_class1( { '__repr__': __repr__ }, 'B')

def make_C_class( ):
    return make_class1( { }, 'C')

A = make_A_class( )
B = make_B_class( )
C = make_C_class( )

print(A[ 'get' ]( 'type' ))
obj = A[ 'new' ]( )
print(obj['get']('type'))
print(A[ 'description' ]( ))
print(B[ 'description' ]( ))
print(C[ 'description' ]( ))
