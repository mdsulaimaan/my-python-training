unit=int(input("enter the unit consumed:"))
if unit<=100:
    bill=unit*0
elif unit>=101 and unit<=200:
    bill=(unit-100)*5
else:
    bill=(100*5)+(unit-200)*10
print("the electricity bill is:",bill)


#we have to find the electricity bill for each unit consumed here for first 100 units cost is zero and 101 to 199 the cost is 5 ruppes per unit and 
#200 and above the cost is 10 rupees per unit
