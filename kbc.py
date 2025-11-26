questions = ('Who is the prime minister of India?', 'How many union teritories are there in india','What is the Capital of Punjab?')
answers = ('Narendra Modi', '8',"Chandigarh")

## Printing questions and answers 
# print(questions)
# print(answers)


## zipping both 

zipped = zip(questions,answers)
qa_pairs = tuple(zipped)
# print(qa_pairs)

# Now we'll ask questions from user and check if their answers match the pairs or not


n = len(qa_pairs)

print(n)

score = 0
for i in range(n):
    user_input = input(qa_pairs[i][0] + " ")


    if (user_input == qa_pairs[i][1]):
        print("Correct \n")
        score+=1
    else:
        print("Off!! You have Lost ;-;")
        break
    print()


print("Final Score", score)

# Giving Prize According to Score

if (score<1):
    print("Sorry, But you haven't won anything :(")
elif(score==1):
     print("You have won rs 1000")
else:
    print("Congrats, You Won !")
    print("You have won rs 2000")
