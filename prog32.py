#if __name__ == __main__ , if it is being run from that program then , name is set to main, but
# if it is imported then name is set to that module

""" so here name is set to ardon2 so thats why those lines arent executed twice """



import ardon2 # when importing that module, that module also runs so all print statements are also seen here 

ardon2.welcome()