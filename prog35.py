#file handling
# r,w,a,x ( x is create a file, gives an error if the file exists),rt,rb, - binary files for pdf,jpeg and t is text


#reading a file, in this we always need to close the file when writing it this manner

f=open("myfile.txt","r") #this will create an error if the file doesnt exist 
text=f.read()
f.close()

print(text)

#writing and appending a file ,
#w mode erases the content and then writes it 
#a mode appends it without erasing it 
f2=open("myfile2.txt","w") #w mode creates a file if its doesnt exist 
f2.write("written by me now \n hello")
f2.close()


f3=open("myfile3.txt","a") #a mode also creates a file if it doesnt exist 
f3.write("weekend concert\n")
f3.close()


 #writing it using with, we dont need to close the file , it does it for us
with open("myfile2.txt","r") as fw:
    text2=fw.read()
    print(text2)


#readline function

# while True:
#     f3=open("myfile3.txt","r")
#     line=f3.readline()
#     if not line:
#         break
#     print(line)