#Attendance Summary
for i in range (1,11):
    Customer_Name = input('Enter Customer Name:')
    Attendence = float(input('Enter Attendence Percentage:'))
    if Attendence >=90:
        category = "Excellent"
    elif Attendence >=75:
        category = "Good"
    else:
        category = 'Improvement Required'
    print('Customer_Name:',Customer_Name)
    print('category:',category)
    print()


#using break
    for i in range (1,11):
     Customer_Name = input('Enter Customer Name:')
     if Customer_Name.lower() == "exit":
        print("Program stopped.")
        break
    Attendence = float(input('Enter Attendence Percentage:'))
    if Attendence >=90:
        category = "Excellent"
    elif Attendence >=75:
        category = "Good"
    else:
        category = 'Improvement Required'
    print('Customer_Name:',Customer_Name)
    print('category:',category)
    print()

#Using continue
for i in range (1,11):
    Customer_Name = input('Enter Customer Name:')
    Attendence = float(input('Enter Attendence Percentage:'))
    if Attendance == 0:
        print("Record skipped.")
        continue
    if Attendence >=90:
        category = "Excellent"
    elif Attendence >=75:
        category = "Good"
    else:
        category = 'Improvement Required'
    print('Customer_Name:',Customer_Name)
    print('category:',category)
    print()

# Using pass
for i in range(1, 6):
    Customer_Name = input('Enter Customer Name' )
    Attendance = float(input('Enter Attendance Percentage: '))
for i in range(1, 6):
    if i == 3:
        pass
    print(i)
    if Attendance >= 90:
        category = "Excellent"
    elif Attendance >= 75:
        category = "Good"
    else:
        pass  # Placeholder for future code
        category = "Improvement Required"

    print('Customer Name:', Customer_Name)
    print('Category:', category)
    print()