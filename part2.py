import asyncio
import time

async def prepare(dish, seconds):
    print("Start", dish, sep=" : ", end="\n")
    await asyncio.sleep(seconds)
    print("Done", dish, sep = " : ")
    
async def main():
    await asyncio.gather(
        prepare("soup", 3),
        prepare("salad", 1),
        prepare("pasta", 4),
    )
    
start = time.time()
asyncio.run(main())
print("Total:", round(time.time() - start), "seconds")