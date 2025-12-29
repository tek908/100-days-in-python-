user_id=int(input("Please input your ID :"))
match user_id :
    case 1001:
        print("""
            My name is john 
            i'm 19 years old
            i study at nations university of managermant 
            i wanna be a programmer""")
    case 1002:
        print("""
            My name is havert
            i'm 20 years old
            i study at havert 
            i wanna be a web  developer""")
    case _:
        print("No data of your ID !!! Please try again!!")