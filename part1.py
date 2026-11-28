import time

def prepare(dish, seconds):
    print("Start", dish, sep=" : ", end="\n")
    time.sleep(seconds)
    print("Finish", dish, sep = " : ")
    
start = time.time()
prepare("Soup", 3)
prepare("Salad", 1)
prepare("Pasta", 4)  
print("Total: ", round(time.time()-start), "seconds")  