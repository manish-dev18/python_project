questions = [[],
    ["Who is the Prime Minister of India?", "Manish", "Aman", "Narendra Modi", "Rampal Yadav", 3],
    ["Who is the Prime Minister of India?", "Manish", "Aman", "Narendra Modi", "Rampal Yadav", 1],
    ["Who is the Prime Minister of India?", "Manish", "Aman", "Narendra Modi", "Rampal Yadav", 1],
    ["Who is the Prime Minister of India?", "Manish", "Aman", "Narendra Modi", "Rampal Yadav", 1],
    ["Who is the Prime Minister of India?", "Manish", "Aman", "Narendra Modi", "Rampal Yadav", 1],
    ["Who is the Prime Minister of India?", "Manish", "Aman", "Narendra Modi", "Rampal Yadav", 1],
    ["Who is the Prime Minister of India?", "Manish", "Aman", "Narendra Modi", "Rampal Yadav", 1],
    ["Who is the Prime Minister of India?", "Manish", "Aman", "Narendra Modi", "Rampal Yadav", 1],
    ["Who is the Prime Minister of India?", "Manish", "Aman", "Narendra Modi", "Rampal Yadav", 1],
    ["Who is the Prime Minister of India?", "Manish", "Aman", "Narendra Modi", "Rampal Yadav", 1],
    ["Who is the Prime Minister of India?", "Manish", "Aman", "Narendra Modi", "Rampal Yadav", 1],
    ["Who is the Prime Minister of India?", "Manish", "Aman", "Narendra Modi", "Rampal Yadav", 1],
]


levels = [[],1000, 2000, 3000, 4000, 5000, 10000, 50000, 100000, 200000, 5000000, 10000000, 70000000]

for i in range(1, len(questions)):
    question = questions[i]
    print(f"Question for {levels[i]}:")
    print(f"Quesetion {i}: {question[0]}")
    print(f"a. {question[1]}              b. {question[2]}")
    print(f"c. {question[3]}       c. {question[4]}")
    answer = int(input("Enter your answer(1 to 4):"))

    if answer == question[-1]:
        print("Correct Answer\n\n")
        if i == 4:
            print(f"You have won {levels[i]}\n\n")
        elif i == 7:
            print(f"You have won {levels[i]}\n\n")
        elif i == 10:
            print(f" You have won {levels[i]}\n\n")
        elif i == 12:
            print(f"You have won {levels[i]}\n\n")
    elif answer == 0 :
        print("You choosed to quit...\n")
        if 4 <= i < 7:
            print(f"You have won {levels[4]}")
        elif 7 <= i < 10:
            print(f"You have won {levels[7]}")
        elif 10 <= i < 12:
            print(f"You have won {levels[10]}")
            
            break
    else:
        print("Wrong Answer")
        break





