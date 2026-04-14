print("WELCOME TO THE QUIZ GAME SELECT ANY ONE CATEGORY")
n=input()
score=0
if n=="HISTORY":
    print("1. Which event marked the beginning of World War I?\nA) Russian Revolution\nB) Assassination of Archduke Franz Ferdinand\nC) Treaty of Versailles\nD) German invasion of Poland")
    a=input()
    if a=="B":
        print("correct answer")
        score=score+1
    else:
        print("wrong answer")
    print("Who was the first Emperor of the Maurya Empire?\nA) Ashoka\nB) Bindusara\nC) Chandragupta Maurya\nD) Harsha")
    b=input()
    if a=="C":
        print("correct answer")
        score=score+1
    else:
        print("wrong answer")
else:
    print("1. 1. Which gas is most abundant in the Earth's atmosphere?\nA) Oxygen\nB) Nitrogen\nC) Carbon dioxide\nD) Hydrogen")
    c=input()
    if c=="B":
        print("correct answer")
        score=score+1
    else:
        print("wrong answer")
    print("2. What is the chemical formula of water?\nA) CO₂\nB) H₂O\nC) O₂\nD) H₂")
    d=input()
    if d=="B":
        print("correct answer")
        score=score+1
    else:
        print("wrong answer")
print("your score is",score)
