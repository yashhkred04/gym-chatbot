#import csv
import csv
import weather

#Function - find_answer
def find_answer(question, answers):
    for keyword, answer in answers.items():
        if keyword in question.lower():
            return answer
    return None

#Function - save_unknown
def save_unknown(unknown):
    try:
        with open("unknown_questions.txt") as f:
            already = set(line.strip() for line in f)
    except FileNotFoundError:
        already = set()

    with open("unknown_questions.txt", "a") as f:
        for q in unknown:
            if q not in already:
                f.write(q + "\n")
                already.add(q)    
    
#Setup — load answers.csv, unknown = []

answers = {}
with open("answers.csv", newline="") as f:
    reader = csv.reader(f)
    for row in reader:
        answers[row[0]] = row[1]

       

unknown = []

#Main loop — while True: (runs again and again per question)
while True:
    question = input("Ask me something (type 'bye' to stop):")
    question = question.strip().lower()

    if "weather" in question:
        city = "Dallas"
        if " in " in question:
            city = question.split(" in ")[1].strip(" ?").title()
        print(weather.get_weather(city))
        continue
    
    ## --- 5. END: runs once when the chat ends ---
    if question == "bye":
        print("Goodbye!")
        print("Questions I couldn't answer:", unknown)
        save_unknown(unknown)
        print("Saved to unknown_questions.txt")
        break

    answer = find_answer(question, answers)

    if answer is not None:
        print(answer)          
    else:
        print("I don't know. Please ask the staff at help desk.")
        unknown.append(question)
