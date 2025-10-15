class Client:
    
    def __init__(self, id=None, name=None, lastname=None, membership=None):
        self.id = id
        self.name = name
        self.lastname = lastname
        self.membership = membership
        
    # def getClientId(self):
    #     return self.__id
    
    # def getClientName(self):
    #     return self._name
    
    # def getClientlastname(self):
    #     return self._lastname
    
    # def getClientMembership(self):
    #     return self.__membership
    
    # def setClientName(self, name):
    #     self._name = name
    #     return self._name 
    
    # def setClientlastname(self, lastname):
    #     self._lastname = lastname
    #     return self._lastname
    
    # def setClientMembership(self, membership):
    #     self.__membership = membership
    #     return self.__membership
    
    def __str__(self):
        return (f'''Id: {self.id}, 
        Name: {self.name}, 
        Lastname: {self.lastname}, 
        Membership: {self.membership}''')
        
if __name__ == '__main__':
    client1 = Client('3','Jose', 'Rodriguez', 200)
    print(client1)
    