time=float(input("enter the time :"))
if time>=5 and time<=11:
    print("good morning")
elif time>=11 and time<=16:
    print("good afternoon")
elif time>=16 and time<=20:
    print("good evening")
else:
    print("good night")
#this is a time based greeting program ..based on the time entered by the user it will greet accordingly