def myfunc():
    x = 11
    
    def myinnerfunc():
        nonlocal x
        x = 22

    myinnerfunc()
    print(x)
    
myfunc()