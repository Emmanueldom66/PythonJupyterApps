from mouse import MouseComponent
from monitor import MonitorComponent
from WorldPC.keyboard import KeyboardComponent

class Computers:
    computerquant = 0
    
    def __init__(self,model,mouse,keyboard,monitor):
        Computers.computerquant += 1
        self.idComputer = Computers.computerquant
        self.model = model
        self.mouse = mouse
        self.keyboard = keyboard
        self.monitor = monitor
        
    def __str__(self):
        return f'''Id: {self.idComputer}
        Model: {self.model}
        Mouse: {self.mouse} 
        Keyboard: {self.keyboard}
        Monitor: {self.monitor}'''
                
if __name__ == '__main__':
    mouseX = MouseComponent('Hp','Bluetooth')
    keyboardX = KeyboardComponent('Hp', 'USB-Connection')
    monitorX = MonitorComponent('Hp','27 inch')
    computer1 = Computers('xO74085',mouseX,keyboardX,monitorX)
    print(computer1)