class MonitorComponent:
    monitorquant = 0
    
    def __init__(self, brand, dimension):
        MonitorComponent.monitorquant += 1
        self.idMonitor = MonitorComponent.monitorquant
        self.brand = brand
        self.dimension = dimension
        
    def __str__(self):
        return f'''Id: {self.idMonitor}, Brand: {self.brand}, Dimensions: {self.dimension}'''
    
    
if __name__ == '__main__':
    monitor1 = MonitorComponent('BenQ', '25 inch')
    print(monitor1)