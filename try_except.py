try:
    f = open("demo.txt")
    try:
        f.write("Lorum Ipsum")
    except:
        print("Something went wrong when writing to the file")
    finally:
        f.close()
except:
    print("Something went wrong when opening the file")
    
x = -1 
if x < 0:
    raise Exception("x is less than 0")