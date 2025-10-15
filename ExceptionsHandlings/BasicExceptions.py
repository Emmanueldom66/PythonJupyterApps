try:
    num = int(input('Type any number: '))
    
    if num == 0:
        raise Exception("Number is equal to 0")
except Exception as e:
    print(f'ERROR: {e}')

else:
    print("Number is different from 0")
    
finally:
    print("End of the simulation...")