import os
import multiprocessing

def EvenCount(No):
    count = 0

    for i in range(1,No+1):
        if(i%2 == 0):
            count += 1

    return (os.getpid(),No,count)

def main():
    List_Elements = [1000000,2000000,3000000,4000000]

    pobj = multiprocessing.Pool()

    result = pobj.map(EvenCount,List_Elements)

    pobj.close()

    pobj.join()

    for pid,No,count in result:
        print("Process ID:",pid)
        print("Input Number:",No)
        print(f"Even Number Count:{count}")

if  __name__ == "__main__":
    main()