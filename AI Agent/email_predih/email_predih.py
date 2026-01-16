# main.py
from transformers import pipeline

# Load the model locally (zero-shot classification)
classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli", device=-1)  # CPU

# The labels we want to classify emails into
VALID_LABELS = ["Work", "Personal", "Newsletter", "Spam"]

def classify_email(subject, body):
    # Few-shot style instruction
    text = f"""
You are an email classifier. Only choose one label from: Work, Personal, Newsletter, Spam.

Example 1:
Subject: Team meeting tomorrow
Body: Reminder about the team meeting at 10am.
Label: Work

Example 2:
Subject: Weekly AI Newsletter
Body: Your AI newsletter is here.
Label: Newsletter

Now classify this email:
Subject: {subject}
Body: {body}
"""
    result = classifier(text, candidate_labels=VALID_LABELS)
    label = result['labels'][0]
    return label


if __name__ == "__main__":
    emails = []
    print("Enter emails. Type 'done' as subject when finished.\n")
    
    while True:
        subject = input("Email subject: ")
        if subject.lower() == "done":
            break
        body = input("Email body: ")
        emails.append((subject, body))
    
    print("\n--- Predictions ---")
    for i, (subject, body) in enumerate(emails, 1):
        label = classify_email(subject, body)
        print(f"{i}. Subject: {subject}")
        print(f"   Predicted label: {label}\n")
