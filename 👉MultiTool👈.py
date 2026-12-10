# Project: MultiTool
# Version: 2.3.3
# Author: Reza Mohaddesi

from Settings import get_name, save_name
name3 = get_name()

from Settings import get_password, save_password
pas1 = get_password()

pas2=input("Enter Your Password: ")
run=True
if pas1 == pas2 :
    print("")
else :
    print("Incorrect Password🔒")
    print("Bye👋")
    run=False

if run:
    for i in range (100) :
        print("Welcome".center(60))

        print("1.Diagnosis Avg Or Score:\n2.Placing❤ Between Names:\n3.Personal details:\n4.Diagnosis Age:")
        print("5.Avg of 3 Score:\n6.Calculator:\n7.Diagnosis Even/Odd:\n8.Convert Units:\n9.Exit:\n10.Settings:")
        adad=input("1 Or 2 Or 3 Or 4 Or 5 Or 6 Or 7 Or 8 Or 9 Or 10: ")

        if adad == '1' :                                       # تشخیص نمرات و معدل
            print(f"\nHello {name3}🙋")

            try :
                num1=float(input("Enter Your Average Or Score: "))
                if 0<= num1 <=10 :
                    print("Zaiif🟥")
                elif 10< num1 <=17 :
                    print("Motvaset🟨")
                elif 17< num1 <=20 :
                    print("Alliy🟩")
                else :
                    print("Please Enter A Valid Number")
            except ValueError :
                print("Please Enter A Number")

            print(f"Bye {name3}👋")
            
        elif adad == '2' :                                      # گزاشتن ❤ بین اسم
            print(f"\nHello {name3}🙋")

            name1=input("Enter Name1: ")
            name2=input("Enter Name2: ")
            print(f"{name1}❤ {name2}")

            print(f"Bye {name3}👋")

        elif adad == '3' :                                      # مرتب سازی مشخصات فرد
            print(f"\nHello {name3}🙋")

            name1=input("Enter Your Name: ")
            name2=input("Enter Your Last Name: ")
            k=input("Enter Your National ID: ")
            t=input("Enter Your Date: ")
            print(f"\nName: {name1}\t\tLast Name: {name2}\nNational ID: {k}\t\tDate: {t}")

            print(f"Bye {name3}👋")

        elif adad == '4' :                                         # تشخیص سن از روی تاریخ تولد
            print(f"\nHello {name3}🙋")
            
            print("1.Iran:\n2.America:")
            adad1=input("1 Or 2: ")

            if adad1 == '1' :
                try :
                    tarikh1=int(input("\nEnter Your Birth Year: "))
                    if 1300 <= tarikh1 <= 1405 :
                        age=1405 - tarikh1
                        print(age)
                    else :
                        print("Please Enter Valid Date Of Birth")
                except ValueError :
                    print("Please Enter A Number")

            elif adad1 == '2' :
                try :
                    tarikh=int(input("\nEnter Your Birth Year: "))
                    if 1900 <= tarikh <= 2027 :
                        age=2027 - tarikh
                        print(age)
                    else :
                        print("Please Enter Valid Date Of Birth")
                except ValueError :
                        print("Please Enter A Number")
            else :
                print("\nInvalid Choice!")

            print(f"Bye {name3}👋")

        elif adad == '5' :                                         # گرفتن 3 نمره گفتن معدل
            print(f"\nHello {name3}🙋")

            try :
                num1=float(input("Enter Score1: "))
                if 0 <= num1 <= 20 :
                    num2=float(input("Enter Score2: "))
                    if 0 <= num2 <= 20 :
                        num3=float(input("Enter Score3: "))
                        if 0 <= num3 <= 20:
                            avg1=(num1 + num2 + num3)
                            avg2=(avg1 / 3)
                            print(f"Your Avg: {avg2}")
                        else :
                            print("Please Enter A Valid Number")
                    else :
                        print("Please Enter A Valid Number")
                else :
                    print("Please Enter A Valid Number")
            except ValueError :
                print("Please Enter A Number")

            print(f"Bye {name3}👋")

        elif adad == '6' :                                          # ماشین حساب
            print(f"\nHello {name3}🙋")
            
            print("1.+:\t2.-:")
            print("3.*:\t4./:")
            adad=input("1 Or 2 Or 3 Or 4: ")

            if adad == '1' :
                try :
                    num1=float(input("\nEnter Number1: "))
                    num2=float(input("Enter Number2: "))
                    j1=num1 + num2
                    print(j1)
                except ValueError :
                    print("Please Enter A Number")

            elif adad == '2' :
                try :
                    num3=float(input("\nEnter Number1: "))
                    num4=float(input("Enter Number2: "))
                    j2=num3 - num4
                    print(j2)
                except ValueError :
                    print("Please Enter A Number")

            elif adad == '3' :
                try :
                    num5=float(input("\nEnter Number1: "))
                    num6=float(input("Enter Number2: "))
                    j3=num5 * num6
                    print(j3)
                except ValueError :
                    print("Please Enter A Number")

            elif adad == '4' :
                try :
                    num7=float(input("\nEnter Number1: "))
                    num8=float(input("Enter Number2: "))
                    if num8 == 0 :
                        print("Cannot Divide By Zero")
                        print(f"Bye {name3}👋")
                        print("_"* 80)
                        continue
                    j4=num7 / num8
                    print(j4)
                except ValueError :
                    print("Please Enter A Number")

            else :
                print("\nInvalid Choice!")

            print(f"Bye {name3}👋")

        elif adad == '7' :                                              # تشخیص زوج یا فرد عدد
            print(f"\nHello {name3}🙋")

            try :
                adad2=float(input("Enter A Number: "))

                if adad2 % 2 == 0 :
                    print("Even")
                else :
                    print("Odd") 
            except ValueError :
                print("Please Enter A Number")

            print(f"Bye {name3}👋")

        elif adad == '8' :                                               # تبدیل واحد ها
            print(f"\nHello {name3}🙋")
            
            print("1.g/cm3 ➔ kg/m3:\t3.cm ➔ m:")
            print("2.kg/m3 ➔ g/cm3:\t4.m ➔ cm:")
            adad3=input("1 Or 2 Or 3 Or 4: ")
        
            if adad3 == '1' :
                try :
                    a=float(input("\nEnter Number g/cm3: "))
                    a1=(a*1000)
                    print(f"{a1} kg/m3")
                except ValueError :
                    print("Please Enter A Number")
        
            elif adad3 == '2' :
                try :
                    a2=float(input("\nEnter Number kg/m3: "))
                    a3=(a2/1000)
                    print(f"{a3} g/cm3")
                except ValueError :
                    print("Please Enter A Number")
        
            elif adad3 == '3' :
                try :
                    a4=float(input("\nEnter Number cm: "))
                    a5=(a4*10**-2)
                    print(f"{a5} m")    
                except ValueError :
                    print("Please Enter A Number")
        
            elif adad3 == '4' :
                try :
                    a6=float(input("\nEnter Number m: "))
                    a7=(a6*10**2)
                    print(f"{a7} cm")
                except ValueError :
                    print("Please Enter A Number")

            else :
                print("\nInvalid Choice!")

            print(f"Bye {name3}👋")

        elif adad == '9' :                                      # خروج
            print(f"\nBye {name3}👋")
            break
        
        elif adad == '10' :                                     # تنظیمات
            print("_"* 80)
            print("⚙ Settings ⚙\n".center(60))

            print("1.Set Name For Hello And Bye:\n2.Set Password:\n3.About")
            adad4=input("1 Or 2 Or 3: ")

            if adad4 == '1' :
                name3=input("\nEnter A Name For Hello and Bye: ")

                save_name(name3)
                
                print("Done ✔")

            elif adad4 == '2' :
                pas3=input("\nEnter Your Current Password: ")

                if pas3 == pas1 :
                    print("Ok🔓")

                    pas1=input("\nEnter Your New Password: ")

                    save_password(pas1)

                    print("Done ✔")

                else :
                    print("Incorrect Password🔒")

            elif adad4 == '3' :
                print("\n# Project: MultiTool     # Author: Reza Mohaddesi")
                print("# Version: 2.3.3         # GitHub Link: https://github.com/Reza-Io/MultiTool")
            
            else :
                print("\nInvalid Choice!")
                print(f"Bye {name3}👋")
        
        else :
            print("\nInvalid Choice!")
            print(f"Bye {name3}👋")

        print("_"* 80)

input("\nPress Enter To Close...")
