#threading


import threading
import time
from concurrent.futures import ThreadPoolExecutor

def fun(seconds):
    print(f"Sleeping for {seconds} seconds")
    time.sleep(seconds)



#code normal
# fun(4)
# fun(2)
# fun(1)


#same code using threads
def main():
    time1=time.perf_counter()
    t1=threading.Thread(target=fun,args=[4])
    t2=threading.Thread(target=fun,args=[5])
    t3=threading.Thread(target=fun,args=[2])

    #when you write start, this starts in the background
    t1.start()
    t2.start()
    t3.start()

    print("All processed started paralelly")
    t1.join()
    t2.join()
    t3.join()

    time2=time.perf_counter()
    print("Time taken:",time2-time1)



#can also do using ThreadPoolExecutor from concurrent.futures
def pooling():
    list1=[2,5,3,4]
    with ThreadPoolExecutor() as executor:
        future1=executor.submit(fun,3)
        future2=executor.submit(fun,4)
        future3=executor.submit(fun,1)

        print(future1.result())
        print(future2.result())
        print(future3.result())


    # with ThreadPoolExecutor() as executor:
    #     results=executor.map(fun,list1)

    #     print(results)

    #     for result in results:
    #         print(result)


# pooling()
main()


