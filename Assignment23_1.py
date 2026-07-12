import os
import multiprocessing

def SumOfEven(No):
    sum = 0

    for i in range(1,No+1):
        if(i%2 == 0):
            sum = sum + i
    
    return (os.getpid(),No,sum)

def main():
    List_Elements = [1000000,2000000,3000000,4000000]

    pobj = multiprocessing.Pool()

    result = pobj.map(SumOfEven,List_Elements)

    pobj.close()

    pobj.join()

    for pid,No,sum in result:
        print("Process ID:",pid)
        print("Input Number:",No)
        print(f"Sum of Even numbers:{sum}")

if  __name__ == "__main__":
    main()