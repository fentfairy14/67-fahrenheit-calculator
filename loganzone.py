while True:
    x = input("give me number! ")
    if not x.isdigit():
        print("thats not a number")
        continue
    if x == "67" :
        print("hahahahahahaha")
        continue
    x = int(x)
    C = (x-32) * (5/9)
    print(f"{C :.1f} degrees C")