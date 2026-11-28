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


#კითხვა 2: 4 წამი. სამივე კერძი ერთდროულად მზადდება, ამიტომ საერთო დრო უდრის ყველაზე გრძელ კერძს  და არა ჯამს.
#კითხვა 3: სალათი. სამივე კერძი ერთად დაიწყო, სალათს კი ყველაზე ნაკლები ლოდინი აქვს, ამიტომ მისი ტაიმერი პირველი სრულდება.
# ცვლილება   | პროგნოზი (წამი) | რეალური შედეგი (წამი)
# -----------|-----------------|----------------------
# ცვლილება 1 |        4        |          4
# ცვლილება 2 |        6        |          6
# კითხვა 4: 8 წამი. ადრე ჯერ სამივე "Start" იპრინტებოდა, შემდეგ "Done"-ები; 
# ახლა თითოეული კერძი Start-სა და Done-ს მომდევნო კერძის დაწყებამდე ასრულებს.
# კითხვა 5: time.sleep() ბლოკავს მთელ event loop-ს, ამიტომ კერძები რიგრიგობით ვერ მუშაობენ და ერთმანეთის მიყოლებით სრულდებიან.
