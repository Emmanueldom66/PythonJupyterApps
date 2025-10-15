from Device import DeviceComponents

class MouseComponent(DeviceComponents):
    mousequant = 0
    def __init__(self, brand, deviceType):
        MouseComponent.mousequant += 1
        self.idmouse = MouseComponent.mousequant
        super().__init__(brand, deviceType)
    
    def __str__(self):
        return f'''Id: {self.idmouse}, Brand: {self.brand}, Type Connection: {self.deviceType}'''
    
if __name__ == '__main__':
    mouse1 = MouseComponent('Logitech', 'Wire Connection')
    print(mouse1)
    