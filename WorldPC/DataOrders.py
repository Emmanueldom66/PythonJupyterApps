from Computer import Computers
from Order import OrderComponents
from monitor import MonitorComponent
from mouse import MouseComponent
from WorldPC.keyboard import KeyboardComponent

mouseX = MouseComponent('Hp','Bluetooth')
keyboardX = KeyboardComponent('Hp', 'USB-Connection')
monitorX = MonitorComponent('Hp','27 inch')
computer1 = Computers('xO74085',mouseX,keyboardX,monitorX)

mouseY = MouseComponent('Logitech','Bluetooth')
keyboardY = KeyboardComponent('Asus', 'USB-Connection')
monitorY = MonitorComponent('Asus','25 inch')
computer2 = Computers('xO55028',mouseY,keyboardY,monitorY)

mouseZ = MouseComponent('Logitech','Bluetooth')
keyboardZ = KeyboardComponent('MSI', 'Bluetooth')
monitorZ = MonitorComponent('MSI','30 inch')
computer3 = Computers('xO07117',mouseY,keyboardY,monitorY)

computersX = [computer1,computer2]
Order1 = OrderComponents(computersX)
print(Order1)
Order1.agregateComputer(computer3)
print(Order1)
