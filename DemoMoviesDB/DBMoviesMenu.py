import os
print("***Absolute Cinema****")

exit = False
movieslist = 'DemoMoviesDB\movies_list.txt'

def RegisterMovie():
    try:
        with open(movieslist,mode='a+') as newMovie:
            movieName = input('Type the movie to Register: ')
            newMovie.writelines(movieName+'\n')
    except Exception as e:
        print(f'***ERROR: {e}***')
        
    else:
        print(f'Adding {movieName} to the list....')
    finally:
        input("Press any key to continue.")
def ShowMovies():
    try:
        with open(movieslist,mode='r') as showMovie:
            moviesList = showMovie.readlines()
    except Exception as e:
        print(f'ERROR: {e}')
    else:
        print("------Current Movies List-------")
        for movie in moviesList:
            print(movie)
    finally:
        input("Press any key to continue.")    
def DeleteMovies():
    
    try:
        with open(movieslist):
            pass
        
    except Exception as e:
        print(f'ERROR: {e}')
        
    else: 
        os.remove(movieslist)
        print("Movie list deleted....")
        
    finally:
        input("Press any key to continue.")
        
while not exit:
    
    print("\n\tWelcome to the Movies Database\n How would you like to proceed...?")
    print('1.- Register Movie')
    print('2.- Show Movies')
    print('3.- Delete Movies List')
    print('4.- Exit')
    op = int(input('\nSelect Option: '))
    
    if op == 1:
        RegisterMovie()
    if op == 2:
        ShowMovies()
    if op == 3:
        DeleteMovies()
    if op == 4:
        break
        
