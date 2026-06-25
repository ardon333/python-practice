"""async- doesnt block the event loop if one function is waiting
it will perofrm another function
we dont use multiple cpu corees just form an event loop 
"""

import asyncio

#coroutine function- any function with the async keyboard before it
async def main():
    print("Start of main coroutine")

#main()- returns a corountine object
# print(main())


# asyncio.run(main()) #this will await this co routine






#2 example 2

async def fetch_data(delay,id):
    print("Fetching data... ",id)
    await asyncio.sleep(delay) #some delay
    print("Data fetched", "102030")


#coroutine that calls the first corountine

async def main():
    task1=fetch_data(5,7277) #only calling the coroutine object not executing it
    task2=fetch_data(2,5678)

    #to exectute we need to await it

    result1=await task1 #awaiting the coroutine object
    result2=await task2
    print("Received Result is : ",result1)

    print("Recieved result is :",result2)


#run the main coroutine
# asyncio.run(main()) #this direclty awaits and runs it




#example 3



async def fetch_data2(delay,id):
    print("Fetching data... ",id)
    await asyncio.sleep(delay) #some delay
    return "Data fetched",id


async def main2():
    #create tasks enables them to run if one task is waiting for something
    task1=asyncio.create_task(fetch_data2(3,100)) 
    task2=asyncio.create_task(fetch_data2(6,200))
    task3=asyncio.create_task(fetch_data2(1,300))

    result1=await task1
    result2=await task2
    result3=await task3

    print(result1,result2,result3)


#alternatively to gather basically
async def main3():
    #gather takes in mulitple coroutnine objects as arguments and then runs it simultaneoulsy , awaits it and returns a list
    #its not good at error handling
    results=await asyncio.gather(fetch_data2(3,100),fetch_data2(6,200),fetch_data2(1,300))

    print(results)

asyncio.run(main3())