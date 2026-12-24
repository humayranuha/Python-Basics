def myFunc():
    x = "Global"
    
    def innerFunc():
        x = "Enclosing"
        
        def innerMostFunc():
            x = "local"
            print("Inner Most Function:", x)
            
        innerMostFunc()
        print("Inner Function:", x)
        
    innerFunc()
    print("Outer Function:", x)
    
myFunc()