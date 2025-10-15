class OrderComponents:
    orderquant = 0
    
    def __init__(self,computers):
        OrderComponents.orderquant += 1
        self.idOrder = OrderComponents.orderquant
        self.computers = computers
        
    def agregateComputer(self, computer):
        self.computers.append(computer)
        
    def __str__(self):
        computer_str = ''
        for computer in self.computers:
            computer_str += '\n' + computer.__str__()
            
        return f'''Order Id: {self.idOrder} \n Products: {computer_str}'''
