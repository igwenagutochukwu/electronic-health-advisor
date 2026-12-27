# Electronic Health Advisor - simple demo
# Not a medical diagnosis. Always seek care from a qualified clinician.

RULES = [
    {
        "condition": "Possible malaria",
        "symptoms": {"fever", "chills", "headache", "body pain", "sweating"},
        "advice": "Rest, drink fluids, and get a malaria test at a clinic or pharmacy today.",
        "warning": "Seek urgent care if fever is very high, you vomit repeatedly, or feel confused."
    },
    {
        "condition": "Possible typhoid",
        "symptoms": {"fever", "stomach pain", "weakness", "loss of appetite", "constipation"},
        "advice": "Drink clean water and see a clinician for testing. Do not self-medicate with antibiotics.",
        "warning": "Seek urgent care if stomach pain becomes severe or fever lasts over 3 days."
    },
    {
        "condition": "Possible flu / common cold",
        "symptoms": {"cough", "runny nose", "sore throat", "sneezing", "mild fever"},
        "advice": "Rest, drink warm fluids, and monitor symptoms for 2 to 3 days.",
        "warning": "Seek care if breathing becomes difficult or fever rises."
    },
    {
        "condition": "Possible diarrhoea / dehydration risk",
        "symptoms": {"diarrhoea", "vomiting", "stomach cramps", "thirst"},
        "advice": "Take oral rehydration solution (ORS) and drink clean water frequently.",
        "warning": "Seek urgent care if there is blood in stool, no urine, or extreme weakness."
    },
    {
        "condition": "Possible high blood pressure warning signs",
        "symptoms": {"severe headache", "dizziness", "chest pain", "blurred vision"},
        "advice": "Check your blood pressure immediately at a clinic or pharmacy.",
        "warning": "Chest pain or blurred vision is an emergency. Go to hospital now."
    },
]

def advise(user_input):
    symptoms = {s.strip().lower() for s in user_input.split(",")}
    best = None
    best_score = 0

    for rule in RULES:
        score = len(symptoms & rule["symptoms"])
        if score > best_score:
            best, best_score = rule, score

    if not best or best_score == 0:
        return "I could not match those symptoms. Please see a clinician, especially if symptoms are severe."

    return (
        f"\n{best['condition']} (matched {best_score} symptoms)\n"
        f"Advice: {best['advice']}\n"
        f"Warning: {best['warning']}\n"
        f"\nThis is health information only, not a diagnosis."
    )

if __name__ == "__main__":
    print("Electronic Health Advisor")
    print("Enter symptoms separated by commas, e.g. fever, headache, chills")
    print("Type 'quit' to exit.\n")
    while True:
        text = input("Your symptoms: ")
        if text.lower() == "quit":
            break
        print(advise(text))