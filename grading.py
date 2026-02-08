maths=int(input("What is your maths score in percentage?"))
geography=int(input("What is your geography score in percentage?"))
english=int(input("What is your english score in percentage?"))
history=int(input("What is your history score in percentage?"))
science=int(input("What is your science score in percentage?"))
average=int((maths+geography+english+history+science)/5)
if average >= 75:
    print("Your score is A")
elif average >= 50:
    print("Your score is B")
elif average >= 25:
    print("Your score is C")
else:
    print("Your score is D")