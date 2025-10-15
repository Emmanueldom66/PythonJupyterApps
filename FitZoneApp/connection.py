from mysql.connector import pooling
from mysql.connector import Error

class Connection:
    DATABASE = 'fitzonegym'
    USERNAME = 'root'
    PASSWORD = 'admin007'
    DB_PORT = '3306'
    HOST = 'localhost'
    POOL_SIZE = 5
    POOL_NAME = 'fitzone_pool'
    pool = None
    
    @classmethod
    def layout_pool(cls):
        if cls.pool is None:
            try:
                cls.pool = pooling.MySQLConnectionPool(
                    pool_name =cls.POOL_NAME,
                    pool_size=cls.POOL_SIZE,
                    host=cls.HOST,
                    port=cls.DB_PORT,
                    database=cls.DATABASE,
                    user=cls.USERNAME,
                    password=cls.PASSWORD
                )
                #print(f'Pool name: {cls.pool.pool_name}')
                #print(f'Pool size: {cls.pool.pool_size}')
                return cls.pool
            except Error as e:
                print(f'***ERROR while connecting from pool: {e}***')
        else:
            return cls.pool
        
    @classmethod
    def establishPoolConnection(cls):
        return cls.layout_pool().get_connection()
    @classmethod
    def freePoolConnection(cls, connection):
        return connection.close()
        
if __name__ == '__main__':
    #pool = Connection.layout_pool()
    #print(pool)
    cnx1 = Connection.establishPoolConnection()
    print(cnx1)
    Connection.freePoolConnection(cnx1)