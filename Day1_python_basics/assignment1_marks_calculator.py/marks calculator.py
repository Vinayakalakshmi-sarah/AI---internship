
mark1 = int(input("Enter mark for Subject 1: "))
mark2 = int(input("Enter mark for Subject 2: "))
mark3 = int(input("Enter mark for Subject 3: "))
mark4 = int(input("Enter mark for Subject 4: "))
mark5 = int(input("Enter mark for Subject 5: "))
total = mark1 + mark2 + mark3 + mark4 + mark5
avg = total / 5
per = (total / 500)*100
print("\n----- Student Marks Report -----")
print("Total Marks:", total)
print("Average:", avg)
print("Percentage:", per,)
