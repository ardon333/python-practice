#for and else together 
#while and else together 
#else is a part of the for loop, if we use break statement, else statement wont get executed 
#else means that the entire loopn has succedssfully ran
for i in range(6):
    if(i==4):
        break
    print(i)
else:
    print('hello')



