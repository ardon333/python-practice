#seek(position)- move the character to that byte
#tell()- save the current position
#truncate(size)- i only want my file size to be this bytes

with open("myfile4.txt","r") as f:
    f.seek(4)
    text=f.read(3)#read only 3 bytes after the fourth position
    current_position=f.tell() 
    print(current_position)

    #now you can seek to that position and read from there
    f.seek(current_position)
    text=f.read(2)
    
    print(text)


#truncate

# with open("myfile5.txt","w") as f:
#     f.write("Hello this is a program demonstrating truncate")
#     f.truncate(15) #keep the file only 15 bytes

