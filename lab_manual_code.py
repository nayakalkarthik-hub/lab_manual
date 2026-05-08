import math


class LabManual():


    def UserInput(jak):
        jak.dict1 = {1:'Swapping',2:'Arithematic operations',3:'Rectangle',4:'Simple Interest',5:'Largest Number',6:'Driving License',7:'Min Max',8:'Grades',9:'Table',10:'Digit Sum',11:'Palindrome',12:'Pattren'}
        jak.dict2 = {13:'Gender',14:'Quadratic Equation',15:'Function Swap',16:'Characters',17:'Title Case',18:'Replace',19:'Occurence',20:'List Largest',21:'Duplicate Removal',22:'EmailIDs',23:'Student Find',24:'Dictionary Count',25:'Mark Sheet'}
        jak.UserInput = int(input("There are 25 programs in total starting from 1 - 25\nEnter program's number for the program to be executed or to be printed...\nEnter Your choice : "))


    def Verification(jak):
        if (jak.UserInput in jak.dict1.keys()) or (jak.UserInput in jak.dict2.keys()):
            print("\nYour choice is Valid...\n")
        else :
            print("\nYour Choice is In-Valid...\nProgram Terminates...\n")


    def P1(jak):
        if (jak.UserInput == 1):
            print("1 : Program to Swap Two numbers\n")
            print("print : To print the first code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        The program : \n
                        a = input('Enter the value of a: ')
                        b = input('Enter the value of b: ')
                        print("Values of variables before swapping: ")
                        print("Value of a= ",a)
                        print("Value of b= ",b)
                        temp = a
                        a = b
                        b = temp
                        print("Values of variables after swapping: ")
                        print('Value of A: ',a)
                        print('Value of B: ',b)''')
                
            elif choice == 'exe':
                print("The program will be executed...\n\n")
                a = input('Enter the value of a: ')
                b = input('Enter the value of b: ')
                print("Values of variables before swapping: ")
                print("Value of a= ",a)
                print("Value of b= ",b)
                temp = a
                a = b
                b = temp
                print("Values of variables after swapping: ")
                print('Value of A: ',a)
                print('Value of B: ',b)

            else :
                print("Invalid choice...\nProgram terminates...")


    def P2(jak):
        if (jak.UserInput == 2):
            print("2 : Program to perform all Arithematic operations of the two numbers entered by the user\n")
            print("print : To print the second code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        The program : \n
                        num1 = int(input("Enter first number: "))
                        num2 = int(input("Enter second number: "))
                        print("Printing the result for all arithmetic operations:")
                        print("Addition: ",num1+num2)
                        print("Subtraction: ",num1-num2)
                        print("Multiplication: ",num1*num2)
                        print("Power: ",num1**num2)
                        print("Division: ",num1/num2)
                        print("Modulus: ", num1%num2)
                        print("Floor Division: ", num1//num2)''')
                
            elif choice == 'exe':
                print("The program will be executed...\n\n")
                num1 = int(input("Enter first number: "))
                num2 = int(input("Enter second number: "))
                print("Printing the result for all arithmetic operations:")
                print("Addition: ",num1+num2)
                print("Subtraction: ",num1-num2)
                print("Multiplication: ",num1*num2)
                print("Power: ",num1**num2)
                print("Division: ",num1/num2)
                print("Modulus: ", num1%num2)
                print("Floor Division: ", num1//num2)

            else :
                print("Invalid choice...\nProgram terminates...")


    def P3(jak):
        if (jak.UserInput == 3):
            print("3 : Program to find Area and Perimeter of a Rectangle\n")
            print("print : To print the third code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        The Program : ...\n\n
                        length = float(input('Enter the length: '))
                        width = float(input('Enter the width: '))
                        perimeter = 2*(length+width)
                        area = length*width
                        print('The perimeter of the rectangle is: ', perimeter)
                        print('The area of the rectangle is: ', area)''')
                
            elif choice == 'exe':
                print("the prorgam will be executed...\n\n")
                length = float(input('Enter the length: '))
                width = float(input('Enter the width: '))
                perimeter = 2*(length+width)
                area = length*width
                print('The perimeter of the rectangle is: ', perimeter)
                print('The area of the rectangle is: ', area)

            else :
                print("Invalid choice...\nProgram terminates...")


    def P4(jak):
        if (jak.UserInput == 4):
            print("4 : Simple Interest Calculation\n")
            print("print : To print the fourth code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n\n
                        p = int(input("Enter the Principle amount: "))
                        t = int(input("Enter the time: "))
                        r = int(input("Enter the rate: "))
                        SI = (p*t*r)/100
                        Amount = p+SI
                        print("The Simple Interest is: ",SI)
                        print("The Amount is: ",Amount)''')
                
            elif choice == 'exe':
                print("The program will be executed...\n\n")
                p = int(input("Enter the Principle amount: "))
                t = int(input("Enter the time: "))
                r = int(input("Enter the rate: "))
                SI = (p*t*r)/100
                Amount = p+SI
                print("The Simple Interest is: ",SI)
                print("The Amount is: ",Amount)

            else :
                print("Inavild Choice...\nProgram Terminates...")


    def P5(jak):
        if (jak.UserInput == 5):
            print("5 : Program to find Largest Among Three Numbers\n")
            print("print : To print the fifth code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        a = int(input('Enter the first number:'))
                        b = int(input('Enter the second number:'))
                        c = int(input('Enter the third number:'))
                        if(a>b)and(a>c):
                            print('Largest number is : ',a)
                         elif(b>c):
                            print('Largest number is : ',b)
                        else:
                            print('Largest number is : ',c)''')
                
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                a = int(input('Enter the first number:'))
                b = int(input('Enter the second number:'))
                c = int(input('Enter the third number:'))
                if(a>b)and(a>c):
                    print('Largest number is : ',a)
                elif(b>c):
                    print('Largest number is : ',b)
                else:
                    print('Largest number is : ',c)

            else : 
                print("Invalid choice...\nProgram terminates...")


    def P6(jak):
        if (jak.UserInput == 6):
            print("6 : Program for driving license\n")
            print("print : To print the sixth code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        name = input("Enter the name: ")
                        age = int(input("Enter age : "))
                        if age >= 18:
                            print("",name,"is eligible for Driving License!")
                        else:
                            print("",name,"is not Eligible for Driving License!")''')
                
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                name = input("Enter the name: ")
                age = int(input("Enter age : "))
                if age >= 18:
                    print("",name,"is eligible for Driving License!")
                else:
                    print("",name,"is not Eligible for Driving License!")

            else : 
                print("Invalid choice...\nProgram terminates...")


    def P7(jak):
        if (jak.UserInput == 7):
            print("7 : Program to find the minimum and maximum numbers among the all the numbers entered by the user\n")
            print("print : To print the seventh code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        num = int(input("Enter the number of elements: "))
                        list1 = []
                        print("Enter the numbers:")
                        for i in range(num):
                            a = int(input())
                            list1.append(a)
                        print("The given numbers are: ", list1)
                        print("The minimum number is: ", min(list1))
                        print("The maximum number is: ", max(list1))''')
                
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                num = int(input("Enter the number of elements: "))
                list1 = []
                print("Enter the numbers:")
                for i in range(num):
                    a = int(input())
                    list1.append(a)
                print("The given numbers are: ", list1)
                print("The minimum number is: ", min(list1))
                print("The maximum number is: ", max(list1))

            else :
                print("Invalid choice...\nProgram terminates...")


    def P8(jak):
        if (jak.UserInput == 8):
            print("8 : Program to find the Grade of Student\n")
            print("print : To print the eighth code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        marks = int(input("Enter the marks: "))
                        if marks >= 90:
                            print("Grade: A")
                        elif marks >= 80:
                            print("Grade: B")
                        elif marks >= 70:
                            print("Grade: C")
                        elif marks >= 60:
                            print("Grade: D")
                        else:
                            print("Grade: F")''')
                
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                marks = int(input("Enter the marks: "))
                if marks >= 90:
                    print("Grade: A")
                elif marks >= 80:
                    print("Grade: B")
                elif marks >= 70:
                    print("Grade: C")
                elif marks >= 60:
                    print("Grade: D")
                else:
                    print("Grade: F")

            else :
                print("Invalid choice...\nProgram terminates...")

    def P9(jak):
        if (jak.UserInput == 9):
            print("9 : Program to print Table of the Given Number \n")
            print("print : To print the ninth code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        num = int(input("Enter the number: "))
                        print("Table of ",num,":")
                        for i in range(1,11):
                            print(num,"x",i,"=",num*i)''')
                
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                num = int(input("Enter the number: "))
                print("Table of ",num,":")
                for i in range(1,11):
                    print(num,"x",i,"=",num*i)

            else :
                print("Invalid choice...\nProgram terminates...")


    def P10(jak):
        if (jak.UserInput == 10):
            print("10 : Program to find the sum of all digits in a given number\n")
            print("print : To print the tenth code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        num = int(input("Enter a number: "))
                        sum = 0
                        while num > 0:
                            digit = num % 10
                            sum += digit
                            num //= 10
                        print("The sum of the digits is: ", sum)''')
            
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                num = int(input("Enter a number: "))
                sum = 0
                while num > 0:
                    digit = num % 10
                    sum += digit
                    num //= 10
                print("The sum of the digits is: ", sum)

            else :
                print("Invalid choice...\nProgram terminates...")


    def P11(jak):
        if (jak.UserInput == 11):
            print("11 : Program to findout the entered number is a palindrome or not\n")
            print("print : To print the eleventh code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        num = int(input("Enter a number: "))
                        temp = num
                        rev = 0
                        while temp > 0:
                            digit = temp % 10
                            rev = rev * 10 + digit
                            temp //= 10
                        if num == rev:
                            print(num, "is a palindrome.")
                        else:
                            print(num, "is not a palindrome.")''')
            
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                num = int(input("Enter a number: "))
                temp = num
                rev = 0
                while temp > 0:
                    digit = temp % 10
                    rev = rev * 10 + digit
                    temp //= 10
                if num == rev:
                    print(num, "is a palindrome.")
                else:
                    print(num, "is not a palindrome.")

            else :
                print("Invalid choice...\nProgram terminates...")


    def P12(jak):
        if (jak.UserInput == 12):
            print("12 : Program to print the Inverted Right angled trianlge Pattren\n")
            print("print : To print the twelfth code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        rows = int(input("Enter the number of rows: "))
                        for i in range(rows, 0, -1):
                            for j in range(0, i):
                                print("*", end="")
                            print()''')
            
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                rows = int(input("Enter the number of rows: "))
                for i in range(rows, 0, -1):
                    for j in range(0, i):
                        print("*", end="")
                    print()

            else :
                print("Invalid choice...\nProgram terminates...")


    def P13(jak):
        if (jak.UserInput == 13):
            print("13 : Program to print the name with respect to their Gender\n")
            print("print : To print the thirteenth code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        name = input("Enter the name: ")
                        gender = input("Enter the gender: ")
                        if gender == "m" or gender == "M":
                            print("You are Mr.", name)
                        elif gender == "f" or gender == "F":
                            print("You are Ms.", name)
                        else:
                            print("Invalid gender")''')

            elif choice == 'exe':
                print("Program will be executed...\n\n")
                name = input("Enter the name: ")
                gender = input("Enter the gender: ")
                if gender == "m" or gender == "M":
                    print("You are Mr.", name)
                elif gender == "f" or gender == "F":
                    print("You are Ms.", name)
                else:
                    print("Invalid gender")

            else :
                print("Invalid choice...\nProgram terminates...")



    def P14(jak):
        if (jak.UserInput == 14):
            print("14 : Program to find if the Roots are Equal, Different, Imaginary\n")
            print("print : To print the fourteenth code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        a = float(input("Enter the coefficient of x^2: "))
                        b = float(input("Enter the coefficient of x: "))
                        c = float(input("Enter the constant term: "))
                        discriminant = b**2 - 4*a*c
                        if discriminant > 0:
                            print("The roots are real and different.")
                        elif discriminant == 0:
                            print("The roots are real and equal.")
                        else:
                            print("The roots are imaginary.")''')
            
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                a = float(input("Enter the coefficient of x^2: "))
                b = float(input("Enter the coefficient of x: "))
                c = float(input("Enter the constant term: "))
                discriminant = b**2 - 4*a*c
                if discriminant > 0:
                    print("The roots are real and different.")
                elif discriminant == 0:
                    print("The roots are real and equal.")
                else:
                    print("The roots are imaginary.")

            else :
                print("Invalid choice...\nProgram terminates...")

    def P15(jak):
        if (jak.UserInput == 15):
            print("15 : Program to swap two numbers if the first number is greater than the second number and not swapping if first number is not greater than the second number\n")
            print("print : To print the fifteenth code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        num1 = int(input("Enter the first number: "))
                        num2 = int(input("Enter the second number: "))
                        if num1 > num2:
                            temp = num1
                            num1 = num2
                            num2 = temp
                            print("Numbers after swapping: ", num1, num2)
                        else:
                            print("Numbers are not swapped as the first number is not greater than the second number.")''')
            
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                num1 = int(input("Enter the first number: "))
                num2 = int(input("Enter the second number: "))
                if num1 > num2:
                    temp = num1
                    num1 = num2
                    num2 = temp
                    print("Numbers after swapping: ", num1, num2)
                else:
                    print("Numbers are not swapped as the first number is not greater than the second number.")

            else :
                print("Invalid choice...\nProgram terminates...")


    def P16(jak):
        if (jak.UserInput == 16):
            print("16 : Program to Print the count of total number of all characters typed in a string\n")
            print("print : To print the sixteenth code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        userInput = input("Write a sentence: ")
                        totalAlpha = totalDigit = totalSpecial = totalSpace = 0
                        for a in userInput:
                        if a.isalpha():
                            totalAlpha += 1
                            elif a.isdigit():
                                totalDigit += 1
                            elif a.isspace():
                                totalSpace +=1
                            else:
                                totalSpecial += 1
                        print("Total Characters: ",len(userInput))
                         print("Total Alphabets: ",totalAlpha)
                        print("Total Digits: ",totalDigit)
                        print("Total space : ",totalSpace)
                        print("Total Special Characters: ",totalSpecial)''')
                
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                userInput = input("Write a sentence: ")
                totalAlpha = totalDigit = totalSpecial = totalSpace = 0
                for a in userInput:
                    if a.isalpha():
                        totalAlpha += 1
                    elif a.isdigit():
                        totalDigit += 1
                    elif a.isspace():
                        totalSpace +=1
                    else:
                        totalSpecial += 1
                print("Total Characters: ",len(userInput))
                print("Total Alphabets: ",totalAlpha)
                print("Total Digits: ",totalDigit)
                print("Total space : ",totalSpace)
                print("Total Special Characters: ",totalSpecial)

            else : 
                print("Invalid choice...\nProgram terminates...")
                

    def P17(jak):
        if (jak.UserInput == 17):
            print("17 : Program to print a sentence in Title Case\n")
            print("print : To print the seventeenth code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        userInput = input("Write a sentence: ")
                        titleCase = userInput.title()
                        print("The sentence in Title Case is: ", titleCase)''')
            
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                userInput = input("Write a sentence: ")
                titleCase = userInput.title()
                print("The sentence in Title Case is: ", titleCase)

            else :
                print("Invalid choice...\nProgram terminates...")


    def P18(jak):
        if (jak.UserInput == 18):
            print("18 : Program to replace white spaces with hyphen\n")
            print("print : To print the eighteenth code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        userInput = input("Write a sentence: ")
                        replacedString = userInput.replace(" ", "-")
                        print("The sentence after replacing white spaces with hyphen is: ", replacedString)''')
            
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                userInput = input("Write a sentence: ")
                replacedString = userInput.replace(" ", "-")
                print("The sentence after replacing white spaces with hyphen is: ", replacedString)

            else :
                print("Invalid choice...\nProgram terminates...")


    def P19(jak):
        if (jak.UserInput == 19):
            print("19 : Printing the count of occurences of an element\n")
            print("print : To print the nineteenth code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        list1 = []
                        inp = int(input("Enter the number of list elements: "))
                        print("Enter", inp, "numbers")
                        for i in range(inp):
                            a = int(input(f"Enter the number {i+1} : "))
                            list1.append(a)
                        print("The given numbers for list are: ", list1)
                        element = int(input("Enter the element to count its occurrences: "))
                        count = list1.count(element)
                        print("The count of occurrences of", element, "is:", count)''')
            
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                list1 = []
                inp = int(input("Enter the number of list elements: "))
                print("Enter", inp, "numbers")
                for i in range(inp):
                    a = int(input(f"Enter the number {i+1} : "))
                    list1.append(a)
                print("The given numbers for list are: ", list1)
                element = int(input("Enter the element to count its occurrences: "))
                count = list1.count(element)
                print("The count of occurrences of", element, "is:", count)

            else :
                print("Invalid choice...\nProgram terminates...")


    def P20(jak):
        if (jak.UserInput == 20):
            print("20 : Program to print the largest element of the list passed as a parameter by the user\n")
            print("print : To print the twentieth code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        list1 = []
                        inp = int(input("Enter the number of list elements: "))
                        print("Enter", inp, "numbers")
                        for i in range(inp):
                            a = int(input(f"Enter the number {i+1} : "))
                            list1.append(a)
                        print("The given numbers for list are: ", list1)
                        largest = max(list1)
                        print("The largest element in the list is:", largest)''')
            
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                list1 = []
                inp = int(input("Enter the number of list elements: "))
                print("Enter", inp, "numbers")
                for i in range(inp):
                    a = int(input(f"Enter the number {i+1} : "))
                    list1.append(a)
                print("The given numbers for list are: ", list1)
                largest = max(list1)
                print("The largest element in the list is:", largest)

            else :
                print("Invalid choice...\nProgram terminates...")


    def P21(jak):
        if (jak.UserInput == 21):
            print("21 : Program To delete all the duplicate elements in the list\n")
            print("print : To print the twenty-first code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        list1 = []
                        inp = int(input("Enter the number of list elements: "))
                        print("Enter", inp, "numbers")
                        for i in range(inp):
                            a = int(input(f"Enter the number {i+1} : "))
                            list1.append(a)
                        print("The given numbers for list are: ", list1)
                        NewList = []
                        for i in range(len(list1)):
                            if list1[i] not in NewList:
                                NewList.append(list1[i])
                        print("List without duplicate numbers is:", NewList)''')
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                list1 = []
                inp = int(input("Enter the number of list elements: "))
                print("Enter", inp, "numbers")
                for i in range(inp):
                    a = int(input("Enter the next number: "))
                list1.append(a)
            print("The given numbers for list are:", list1)
            NewList = []
            for i in range(len(list1)):
                if list1[i] not in NewList:
                    NewList.append(list1[i])
            print("List without duplicate numbers is:", NewList)

            
    def P22(jak):
        if (jak.UserInput == 22):
            print("22 : Program to store the email IDs in a tuple and printing only the Usernames and domains in tuple\n")
            print("print : To print the twenty-second code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        emailIDs = tuple()
                        n = int(input("Enter the number of email IDs: "))
                        for i in range(n):
                            email = input(f"Enter email ID {i+1}: ")
                            emailIDs = emailIDs + (email,)
                        print("\nThe email IDs stored in the tuple are:")
                        print(emailIDs)
                        usernames = tuple()
                        domains = tuple()
                        for email in emailIDs:
                            username, domain = email.split("@")
                            usernames = usernames + (username,)
                            domains = domains + (domain,)
                        print("\nUsernames in the tuple are:")
                        print(usernames)
                        print("\nDomains in the tuple are:")
                        print(domains)''')
            
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                emailIDs = tuple()
                n = int(input("Enter the number of email IDs: "))
                for i in range(n):
                    email = input(f"Enter email ID {i+1}: ")
                    emailIDs = emailIDs + (email,)
                print("\nThe email IDs stored in the tuple are:")
                print(emailIDs)
                usernames = tuple()
                domains = tuple()
                for email in emailIDs:
                    username, domain = email.split("@")
                    usernames = usernames + (username,)
                    domains = domains + (domain,)
                print("\nUsernames in the tuple are:")
                print(usernames)
                print("\nDomains in the tuple are:")
                print(domains)

            else :
                print("Invalid choice...\nProgram terminates...")

    def P23(jak):
        if (jak.UserInput == 23):
            print("23 : Program to store the names of students and find the name of the student if the name is present in the tuple or not\n")
            print("print : To print the twenty-third code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        studentNames = tuple()
                        n = int(input("Enter the number of students: "))
                        for i in range(n):
                            name = input(f"Enter the name of student {i+1}: ")
                            studentNames = studentNames + (name,)
                        print("\nThe names of students stored in the tuple are:")
                        print(studentNames)
                        searchName = input("\nEnter the name of the student to search: ")
                        if searchName in studentNames:
                            print(searchName, "is present in the tuple.")
                        else:
                            print(searchName, "is not present in the tuple.")''')
            
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                studentNames = tuple()
                n = int(input("Enter the number of students: "))
                for i in range(n):
                    name = input(f"Enter the name of student {i+1}: ")
                    studentNames = studentNames + (name,)
                print("\nThe names of students stored in the tuple are:")
                print(studentNames)
                searchName = input("\nEnter the name of the student to search: ")
                if searchName in studentNames:
                    print(searchName, "is present in the tuple.")
                else:
                    print(searchName, "is not present in the tuple.")

            else :
                print("Invalid choice...\nProgram terminates...")


    def P24(jak):
        if (jak.UserInput == 24):
            print("24 : Program to print the count of all the characters used in the string\n")
            print("print : To print the twenty-fourth code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        userInput = input("Write a sentence: ")
                        charCount = {}
                        for char in userInput:
                            if char in charCount:
                                charCount[char] += 1
                            else:
                                charCount[char] = 1
                        print("The count of all characters in the string is:")
                        for char, count in charCount.items():
                            print(f"'{char}': {count}")''')
            
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                userInput = input("Write a sentence: ")
                charCount = {}
                for char in userInput:
                    if char in charCount:
                        charCount[char] += 1
                    else:
                        charCount[char] = 1
                print("The count of all characters in the string is:")
                for char, count in charCount.items():
                    print(f"'{char}': {count}")

            else :
                print("Invalid choice...\nProgram terminates...")


    def P25(jak):
        if (jak.UserInput == 25):
            print("25 : Program to store the name, roll number and marks of students in a dictionary and print the names of those students who scored above 75\n")
            print("print : To print the twenty-fifth code")
            print("exe : to execute the program in this program itself")
            choice = input("Enter your choice : ")
            if choice == 'print':
                print('''
                        Program : \n\n
                        studentData = {}
                        n = int(input("Enter the number of students: "))
                        for i in range(n):
                            name = input(f"Enter the name of student {i+1}: ")
                            rollNumber = input(f"Enter the roll number of student {i+1}: ")
                            marks = float(input(f"Enter the marks of student {i+1}: "))
                            studentData[name] = {"rollNumber": rollNumber, "marks": marks}
                        print("\nThe names of students who scored above 75 are:")
                        for name, data in studentData.items():
                            if data["marks"] > 75:
                                print(name)''')
            
            elif choice == 'exe':
                print("Program will be executed...\n\n")
                studentData = {}
                n = int(input("Enter the number of students: "))
                for i in range(n):
                    name = input(f"Enter the name of student {i+1}: ")
                    rollNumber = input(f"Enter the roll number of student {i+1}: ")
                    marks = float(input(f"Enter the marks of student {i+1}: "))
                    studentData[name] = {"rollNumber": rollNumber, "marks": marks}
                print("\nThe names of students who scored above 75 are:")
                for name, data in studentData.items():
                    if data["marks"] > 75:
                        print(name)

            else :
                print("Invalid choice...\nProgram terminates...")


LM = LabManual()
LM.UserInput()
LM.Verification()
LM.P1()
LM.P2()
LM.P3()
LM.P4()
LM.P5()
LM.P6()
LM.P7()
LM.P8()
LM.P9()
LM.P10()
LM.P11()
LM.P12()
LM.P13()
LM.P14()
LM.P15()
LM.P16()
LM.P17()
LM.P18()
LM.P19()
LM.P20()
LM.P21()
LM.P22()
LM.P23()
LM.P24()
LM.P25()