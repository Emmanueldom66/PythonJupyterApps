from Device import DeviceComponents

class KeyboardComponent(DeviceComponents):
    keyboardquant = 0
    
    def __init__(self, brand, deviceType):
        KeyboardComponent.keyboardquant += 1
        self.idKeyboard = KeyboardComponent.keyboardquant
        super().__init__(brand, deviceType)
    
    def __str__(self):
        return f'''Id: {self.idKeyboard}, Brand: {self.brand}, Type Connection: {self.deviceType}'''
    
    
if __name__ == '__main__':
    keyboard1 = KeyboardComponent('Hp', 'Wireless')
    print(keyboard1)