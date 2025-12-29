import re
import colorama

colorama.init()
password = input("PASSWORD :")
if re.search(r"[A-Z]", password) and \
   re.search(r"[a-z]", password) and \
   re.search(r"\d", password) and \
   re.search(r"[!@#%^&*]", password):
    print("strong password")
else:
    print(colorama.Fore.RED + "weak password")
