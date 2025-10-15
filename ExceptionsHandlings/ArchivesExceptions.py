print("***Exceptions and Archives***")
name_archive = 'ExceptionsHandlings\my_archive.txt'
archive = None
try:
    archive = open(name_archive, 'a')
    try:
        archive.write('\nNew comment...')
    except Exception as e:
        print(f'Error: {e}')
except Exception as e:
    print(f'ERROR: {e}')
    
else: 
    print(f'File {name_archive} open successfully...')
    
finally:
    print("Task terminated successfully...")
    if archive is not None:
        archive.close()
    else:
        print("Variable has not been initialized")
