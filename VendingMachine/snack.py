# The `Snack` class represents snack objects with an ID, name, and price attributes.
class Snack:
    snackquant = 0
    
    def __init__(self,name,price):
        Snack.snackquant += 1
        self.idSnack = Snack.snackquant
        self.name = name
        self.price = price
        
    def __str__(self):
        return f'''Id: {self.idSnack}, name: {self.name}, price: ${self.price}'''
    
if __name__ == '__main__':
    snack1 = Snack('Chips', 1.5)
    print(snack1)
    