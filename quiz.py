print("Welcome to the General Knowledge Quiz")
print("Answer the following questions.\n")

score = 0

answer1 = input("1. What is the capital of France? ")
answer1 = answer1.strip().lower()

if answer1 == "paris":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! Correct answer is Paris.\n")


answer2 = input("2. Which planet is known as the Red Planet? ")
answer2 = answer2.strip().lower()

if answer2 == "mars":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! Correct answer is Mars.\n")


answer3 = input("3. Who is known as the Father of Computer? ")

answer3 = answer3.strip().lower()

if answer3 == "charles babbage":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! Correct answer is Charles Babbage.\n")


print("Quiz Completed!")
print(f"Your final score is: {score}/3")