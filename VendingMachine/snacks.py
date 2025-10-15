from snack import Snack

class Snacks:
    snackList = [Snack('Chocolate', 3.5), Snack('Chips', 1.5), Snack('Soda', 2.5), Snack('Juice', 2), Snack('Bagel', 4)]
    price_snacks = 0
    
    
    def __str__(self):
        snacks_str = ''
        for snack in Snacks.snackList:
            snacks_str += '\n' + snack.__str__()
            
        return f'''---Snacks available: 
                {snacks_str}'''
                
    def get_snacksList(self):
        return Snacks.__str__(self)
        
                
if __name__ == "__main__":
    snack1 = Snacks()
    print(snack1.get_snacksList())