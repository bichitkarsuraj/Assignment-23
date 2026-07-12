import os
import multiprocessing

def Factorial(No):
    print("Process ID:",os.getpid())
    print("Input Number:",No)

    fact = 1
    for i in range(1,No+1):
        fact = fact * i
    
    print(f"Factorial:{fact}")

def main():
    List_Elements = [10,15,20,25]

    print("Input Number:",List_Elements)

    pobj = multiprocessing.Pool()

    pobj.map(Factorial,List_Elements)

    pobj.close()

    pobj.join()

if  __name__ == "__main__":
    main()