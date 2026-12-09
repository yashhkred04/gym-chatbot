# AI-written chatbot — find the bugs
answers = {
    "timing": "We are open 6 AM to 10 PM.",
    "fee": "Fees start at $600 per month.",
}

unknown = []

while True:
    question = input("Ask me something (type 'bye' to stop): ")
    question = question.strip().lower()

    if question == "bye":
        print("Goodbye!")
        with open("unknown_questions.txt", "a") as f:
            for q in unknown:
                f.write(q + "\n")
        break

    found = None
    for keyword, answer in answers.items():
        if keyword in question:
            found = answer
            break

    if found is not None:
        print(found)
    else:
        print("I don't know. Please ask the staff at the desk.")
        unknown.append(question)