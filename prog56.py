#time module
import time


#time.time() - tells the time since epoch ( january 1 1970 )
def usingFor():
    i=0
    for i in range(50000):
        i=i+1


def usingWhile():
    i=0
    while i<50000:
        i=i+1


t1=time.time()

usingFor()

now=time.time()-t1

t2=time.time()

usingWhile()

now2=time.time()- t2

print(now, now2)



#time.ctime(seconds passed since epoch)- takes this and returns the local time
#time.localtime(seconds passed since epoch)- returns a tuple contianing local time inforamtion

now=time.time()
local_time=time.ctime(now)

print("Local time is",local_time)
print("Tuple time",time.localtime(now))


#time.sleep()- delays the exectuion

print("Printed now")
time.sleep(5)
print("Printed after 5 seconds")


#time.strftime(struct_time which is the tuple)- returns based on a format

named_tuple = time.localtime(time.time()) # get struct_time
time_string = time.strftime("%m/%d/%Y, %H:%M:%S", named_tuple)

print(time_string)