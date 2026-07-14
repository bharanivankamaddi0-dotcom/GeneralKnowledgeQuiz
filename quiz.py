print("====================================")
print("     GENERAL KNOWLEDGE QUIZ")
print("====================================")

score = 0

# Question 1
answer = input("\n1. What is the capital of France? ")

if answer.lower() == "paris":
    print("✅ Correct!")
    score += 1
else:
    print("❌ Wrong! The correct answer is Paris.")

# Question 2
answer = input("\n2. Which planet is known as the Red Planet? ")

if answer.lower() == "mars":
    print("✅ Correct!")
    score += 1
else:
    print("❌ Wrong! The correct answer is Mars.")

# Question 3
answer = input("\n3. How many days are there in a week? ")

if answer == "7":
    print("✅ Correct!")
    score += 1
else:
    print("❌ Wrong! The correct answer is 7.")

print("\n====================================")
print("           QUIZ COMPLETED")
print("====================================")
print(f"Your Final Score: {score}/3")

if score == 3:
    print("Excellent! You got all answers correct.")
elif score == 2:
    print("Good Job!")
elif score == 1:
    print("Keep Practicing!")
else:
    print("Better Luck Next Time!")