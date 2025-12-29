#fake hacking in python 
import time , random 
print("connecting...")
time.sleep(1)
print("connected to 192.2168."+str(random.randint(0,255))+"."+str(random.randint(1,254)))
time.sleep(1)
print("Bypassing firewall..")
time.sleep(2)
print("firewall bypassed ")
time.sleep(1)
print("creaking password...")
time.sleep(1)
print("Password found: " + random.choice(["123456","admin","letmein"]))
time.sleep(1)
print("Downloading files..")
for i in range(5):
    print(f"- file_{random.randint(100,999)}.txt")
print("Done")