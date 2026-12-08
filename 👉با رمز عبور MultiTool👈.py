# Project: MultiTool
# Version: 2.0.3
# Author: Reza Mohaddesi

name3 = ""
pas1 = "1212"

pas2=input("Enter Your Passvord: ")
if pas1 == pas2:
    print("")
else:
    print("Wrong Passvord🔒")
    print("Bye👋")
    exit()

for i in range (100):
    print("Welcome".center(60))

    print("1.Diagnosis Avg Or Score:\n2.Placing❤ Between Names:\n3.Personal details:\n4.Diagnosis Age:")
    print("5.Avg of 3 Score:\n6.Calculator:\n7.Diagnosis Even/Odd:\n8.Convert Units:\n9.Exit:\n10.Setting:")
    adad=input("1 Or 2 Or 3 Or 4 Or 5 Or 6 Or 7 Or 8 Or 9 Or 10: ")

    if adad == '1' :                                       # تشخیص نمرات و معدل
        print(f"\nHello {name3}🙋")

        num1=float(input("Enter Your Avg Or Score: "))
        if 0<= num1 <=10:
            print('Zaiif🟥')
        elif 10< num1 <=17:
            print('Motvaset🟨')
        elif 17< num1 <=20:
            print('Alliy🟩')
        else:
            print('Error')

        print(f"Bye {name3}👋")
        
    elif adad == '2' :                                      # گزاشتن ❤ بین اسم
        print(f"\nHello {name3}🙋")

        name1=input("Enter Name1: ")
        name2=input("Enter Name2: ")
        print(f'{name1}❤ {name2}')

        print(f"Bye {name3}👋")

    elif adad == '3' :                                      # مرتب سازی مشخصات فرد
        print(f"\nHello {name3}🙋")

        name1=input("Enter Your Name: ")
        name2=input("Enter Your Family: ")
        k=input("Enter Your Kod Meli: ")
        t=input("Enter Your Tarikh: ")
        print(f"\nName: {name1}\t\t\tFamily: {name2}\nKodmeli: {k}\t\tTarikh: {t}")

        print(f"Bye {name3}👋")

    elif adad == '4' :                                         # تشخیص سن از روی تاریخ تولد
        print(f"\nHello {name3}🙋")
        
        print("1.Iran:\n2.Amrika:")
        adad1=input("1 Or 2: ")

        if adad1 == '1' :
            tarikh1=float(input("\nEnter Your Date Of Birth: "))
            if 1300 <= tarikh1 <= 1405:
                age=1405 - tarikh1
                print(age)
            else:
                print("Error")

        elif adad1 == '2' :
            tarikh=float(input("\nEnter Your Date Of Birth: "))
            if 1900 <= tarikh <= 2027:
                age=2027 - tarikh
                print(age)
            else:
                print("Error")
        else :
            print("\nWrong choice!")

        print(f"Bye {name3}👋")

    elif adad == '5' :                                         # گرفتن 3 نمره گفتن معدل
        print(f"\nHello {name3}🙋")
        
        num1=float(input("Enter Score1: "))
        if num1 <=20:
            num2=float(input("Enter Score2: "))
            if num2 <=20:
                num3=float(input("Enter Score3: "))
                if num3 <=20:
                    avg1=(num1 + num2 + num3)
                    avg2=(avg1 / 3)
                    print(f"Your Avg: {avg2}")
                else:
                    print("Error")
            else:
                print("Error")
        else:
            print("Error")

        print(f"Bye {name3}👋")

    elif adad == '6' :                                          # ماشین حساب
        print(f"\nHello {name3}🙋")
        
        print("1.+:\t2.-:")
        print("3.*:\t4./:")
        adad=input("1 or 2 Or 3 Or 4: ")

        if adad == '1':
            num1=float(input("\nEnter Number1: "))
            num2=float(input("Enter Number2: "))
            j1=num1 + num2
            print(j1)

        elif adad == '2':
            num3=float(input("\nEnter Number1: "))
            num4=float(input("Enter Number2: "))
            j2=num3 - num4
            print(j2)

        elif adad == '3':
            num5=float(input("\nEnter Number1: "))
            num6=float(input("Enter Number2: "))
            j3=num5 * num6
            print(j3)

        elif adad == '4':
            num7=float(input("\nEnter Number1: "))
            num8=float(input("Enter Number2: "))
            if num8 == 0:
                print("No Zero")
                print(f"Bye {name3}👋")
                print("_"* 80)
                continue
            j4=num7 / num8
            print(j4)

        else :
            print("\nWrong choice!")

        print(f"Bye {name3}👋")

    elif adad == '7' :                                              # تشخیص زوج یا فرد عدد
        print(f"\nHello {name3}🙋")
        
        adad2=float(input("Enter Your Number: "))

        if adad2 % 2 == 0 :
            print("Even")
        else:
            print("Odd")

        print(f"Bye {name3}👋")

    elif adad == '8' :                                               # تبدیل واحد ها
        print(f"\nHello {name3}🙋")
        
        print("1.g/cm3 ➔ kg/m3:\t3.cm ➔ m:")
        print("2.kg/m3 ➔ g/cm3:\t4.m ➔ cm:")
        adad3=input("1 Or 2 Or 3 Or 4: ")
    
        if adad3 == '1' :
            a=float(input("\nEnter Number g/cm3: "))
            a1=(a*1000)
            print(f"{a1} kg/m3")
    
        elif adad3 == '2' :
            a2=float(input("\nEnter Number kg/m3: "))
            a3=(a2/1000)
            print(f"{a3} g/cm3")
    
        elif adad3 == '3' :
            a4=float(input("\nEnter Number cm: "))
            a5=(a4*10**-2)
            print(f"{a5} m")        
    
        elif adad3 == '4' :
            a6=float(input("\nEnter Number m: "))
            a7=(a6*10**2)
            print(f"{a7} cm")

        else:
            print("\nWrong choice!")

        print(f"Bye {name3}👋")

    elif adad == '9' :                                      # خروج
        print(f"\nBye {name3}👋")
        break
    
    elif adad == '10' :                                     # تنظیمات
        print("_"* 80)
        print("⚙ Setting ⚙\n".center(60))

        print("1.Placing The Name In Hello And Bye:\n2.About:")
        adad4=input("1 Or 2: ")

        if adad4 == '1':
            name3=input("\nA Name For Hello and Bye: ")
            print("Ok ✔")
            
        elif adad4 == '2':
            print("\n# Project: MultiTool     # Author: Reza Mohaddesi")
            print("# Version: 2.0.3         # GitHub Link: https://github.com/Reza-Io/MultiTool")
        
        else:
            print("\nWrong choice!")
            print(f"Bye {name3}👋")
    
    else :
        print("\nWrong choice!")
        print(f"Bye {name3}👋")

    print("_"* 80)
