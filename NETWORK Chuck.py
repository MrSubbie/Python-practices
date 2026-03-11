
print("Wlcome to Quiz Royale")
    
print ("Answer the following questions with the correct answer to win the game!")
score = 0
playing = input("Do you want to play? ")
if playing.lower() != "yes":
    quit()
answer = input("What does RAM stand for? ").lower()
if answer == "random access memory":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")
answer = input("What does CPU stand for? ").lower()
if answer == "central processing unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")
answer = input("What does GPU stand for? ").lower()
if answer == "graphics processing unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

    print("You got " + str(score) + " questions correct!")
    print("You got " + str((score / 3) * 100) + "%.")