from connection import Connection
from client import Client
class DAOClient:
    SELECT = 'SELECT * FROM fitzone_gym'
    SELECT_BY_ID = 'SELECT * FROM fitzone_gym WHERE id=%s'
    INSERT = 'INSERT INTO fitzone_gym(name, lastname, membership) VALUES(%s, %s, %s)'
    UPDATE = 'UPDATE fitzone_gym SET name=%s, lastname=%s, membership=%s WHERE id=%s'
    DELETE = 'DELETE FROM fitzone_gym WHERE id=%s'
    
    @classmethod
    def select(cls):
        connection = None
        try: 
            connection = Connection.establishPoolConnection()
            cursor = connection.cursor()
            cursor.execute(cls.SELECT)
            records = cursor.fetchall()
            #Mapping from class-table fitzone_gym
            clients=[]
            for record in records:
                client = Client(record[0], record[1], record[2], record[3])
                clients.append(client)
            return clients
        
        except Exception as e:
            print(f'**ERROR with task: selecting clients {e}')
            
        finally:
            if connection is not None:
                cursor.close()
                Connection.freePoolConnection(connection)
    @classmethod
    def selectById(cls, id):
        connection = None
        try:
            connection = Connection.establishPoolConnection()
            cursor = connection.cursor()
            values = (id,)
            cursor.execute(cls.SELECT_BY_ID, values)
            record = cursor.fetchone()
            if record is not None:
                client = Client(record[0], record[1], record[2], record[3])
                return client
            else:
                return None
            
        except Exception as e:
            print(f'***ERROR: {e}***')
            
        finally:
            if connection is not None:
                cursor.close()
                Connection.freePoolConnection(connection)
    @classmethod
    def insert(cls, client):
        connection = None
        try:
            connection = Connection.establishPoolConnection()
            cursor = connection.cursor()
            values = (client.name, client.lastname, client.membership)
            cursor.execute(cls.INSERT, values)
            connection.commit()
            return cursor.rowcount
        
        except Exception as e:
            print(f'***ERROR: {e}***')
            
        finally:
            if connection is not None:
                cursor.close()
                Connection.freePoolConnection(connection)
        
    @classmethod
    def update(cls, client):
        connection = None
        try:
            connection = Connection.establishPoolConnection()
            cursor = connection.cursor()
            values = (client.name, client.lastname, client.membership, client.id)
            cursor.execute(cls.UPDATE, values)
            connection.commit()
            return cursor.rowcount
        
        except Exception as e:
            print(f'***ERROR')
            
        finally:
            if connection is not None:
                cursor.close()
                Connection.freePoolConnection(connection)
                
    @classmethod
    def delete(cls, client):
        connection = None
        try:
            connection = Connection.establishPoolConnection()
            cursor = connection.cursor()
            values = (client.id,)
            cursor.execute(cls.DELETE, values)
            connection.commit()
            return cursor.rowcount
            
        except Exception as e:
            print(f'***ERROR: {e}***')
            
        finally:
            if connection is not None:
                cursor.close()
                Connection.freePoolConnection(connection)
                
if __name__ == '__main__':
    #Insert Client
    # client1 = Client(name='Jorge', lastname='Vasquez', membership=250)
    # newClient = DAOClient.insert(client1)
    # print(f'New Clients: {newClient}')
    
    #Show clients list
    clients = DAOClient.select()
    for client in clients:
        print(client)
        
    #Modify client data
    # client_modify = Client(3, 'Jorge', 'Gonzales', 408)
    # clients_modified = DAOClient.update(client_modify)
    # print(f'Modified Clients: {clients_modified}')
    
    #Delete client form list
    # client_delete = Client(id=3)
    # deleted_clients = DAOClient.delete(client_delete)
    # print(f'Deleted Clients: {deleted_clients}')