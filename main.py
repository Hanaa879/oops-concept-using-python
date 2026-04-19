# oops in python tutorial

# Class is made using 'class' then the name, which starts with a capital letter.
class Microwave:
    # Use double underscores __init__ for the initializer (dunder method).self is the actual instance of the class where self turns to what we refer to. Microwave = Microwave is basically optionally.
    def __init__(self, brand: str, power_rating: str) -> None:
        self.brand = brand
        self.power_rating = power_rating
        self.turned_on = bool = False
    #these things below are methods
    def turn_on(self) -> None:
        if self.turned_on:
            print(f'Microwave ({self.brand}) is already turned on')
        else:
            self.turned_on = True
            print(f'Microwave ({self.brand}) is turned on')

    def turn_off(self) -> None:
        if self.turned_on:
            self.turned_on = False
            print(f'Microwave ({self.brand}) is turned off')
        else:
            print(f'Microwave ({self.brand}) is  already turned off')

    def run(self, second: int) -> None:
        if self.turned_on:
            print(f'Running ({self.brand}) for {second} seconds')
        else:
            print(f'" Turn on the microwave first!"')
    #adding a dunder method which has double underscores or magic method.
    def __add__(self, other):
        return f'{self.brand} + {other.brand}'
        
    def __str__(self) -> str:
        return f'{self.brand} + Rating: {self.power_rating}'


# When passing arguments, use '=' for keyword arguments, not ':'.
smeg: Microwave = Microwave(brand='Smeg', power_rating='B')
smeg.turn_on()
smeg.turn_on()
smeg.run(40)
smeg.turn_off()

print(smeg)
print(smeg.brand)
print(smeg.power_rating)

bosch: Microwave = Microwave(brand='bosch', power_rating='C')

print(bosch)
print(bosch.brand)
print(bosch.power_rating)
bosch.turn_off()
bosch.run(30)

print(smeg + bosch)