#fake virus in python 
import time,sys,random 
messages = [
    "Scanning C:\\Windows\\System32...",
    "Finding malicious files..........",
    "Quarantining user documents .....",
    "Contacting command and control server.....",
]
def slow_print(s,delay=0.3):
    for ch in s :
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()
slow_print("Starting system scan.....\n",0.04)
for i in range(1,6):
    slow_print(f"[{i*20}%]" + random.choice(messages),0.02)
    time.sleep(1.0)
slow_print("\n!! CRITICAL ERROR : system compromised !!!\n",0.04)
time.sleep(1.2)
slow_print("just kidding - this is a harmless demo. :",0.05)