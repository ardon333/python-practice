#shutil module (short form for shell utility)

import shutil

#1- shutil.copy(source,dest)- copy the contents of one file to another source and dest are paths to the file

shutil.copy("main.py","main2.py")


#2- shutil.copy2(source,dest)- same like copy but also copies metadata of the file 


#3- shutil.copytree(source,dest)- copy a folder / director to some where else

# shutil.copytree("dir1","dir2")


#4- shutil.move(source,dest)- move a file from one location to another

# shutil.move("dir1/sample.py","dir3")


#5- shutil.rmtree(path)- deletes a directory
shutil.rmtree("dir1")

