#This vdo is show u how to make a quiz game 
score = 0 
qna = [
    ["What is 5 + 3 ","B",["A.7","B.8","C.9","D.10"]],
    ["Capital of japan","A",["A.Tokyo","B.Kyoto","C.Osaka","D.Nagoya"]]
]
for q,ans,opts in qna :
    print(q,*opts,sep="\n")
    if input("Your answer:").strip().upper() == ans:
        print("correct!\n");score+=1
    else :
        print("Wrong!\n")
print(f"Score: {score}/{len(qna)}")