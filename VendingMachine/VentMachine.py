
from snacks import Snacks

exit = False
products = []


while(not exit):

    print('*****Snacks CO.******')
    snacks = Snacks()
    print(snacks)
    
    product_id = int(input('Select the product of your choice: '))
    snack_found = None
    for snack in snacks.snackList:
        if product_id == snack.idSnack:
            snack_found = snack
            break
    if snack_found != None:
        products.append(snack_found)
        print(f'Product {snack_found} added succesfully')
    else:
        print(f'No product with id: {product_id} found, please try again')
    
    print('\n', '1.- Pay')
    print('\n', '2.- Select other snack')
    print('\n', '3.- Cancel purchase')
    op = int(input('Select option: '))
    
    if op == 1:
        ticket = f'\t*** Your Order ***'
        total = 0
        for product in products:
            ticket += f"\n\t- {product.name} - ${product.price}"
            total += product.price
        ticket += f'\n\tTotal -> ${total}'
        print(ticket)
        input("\n Press any key to continue....")
        break
        
    if op == 2:
        pass
    
    if op == 3:
        break
    

