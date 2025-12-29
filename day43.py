#this vdo is show you how to make a bingo game 
import random 
card = random.sample(range(1,26),25)
card[12] = "FREE"
def print_card():
    for i in range(0,25,5):
        print(card[i:i+5])
print("Your bingo card")
print_card()
called=[]
while True:
    input("Press enter to draw...")
    num = random.randint(1,25)
    if num not in called:
        called.append(num)
        print(f"Drawn :{num}")
        if num in card:
            ind = card.index(num)
            card[ind] = "X"
            print_card()
        if card.count("X") + (1 if "FREE" in card else 0) >=5 :
            print("BINGO")
            break