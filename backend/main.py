import ollama
import os
import json
from pypdf import PdfReader

FILE_NAME = "Career.json"
def load_details():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME,"r") as file:
            return json.load(file)
    return {}
def save_details(details):
    with open(FILE_NAME,"w") as file:
        json.dump(details,file,indent=4)
# ==============**To Read Resume**==========
def read_resume_file(file_path):
    if file_path.endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    elif file_path.endswith(".pdf"):
        reader = PdfReader(file_path)
        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        return text

    else:
        return "Unsupported file type. Use .txt or .pdf"
    #-----ADDING USERS------
def add_profile(details):
    file_path = input("Enter resume file path: ")
    resume = read_resume_file(file_path)

    skills = input("Enter your skills: ")
    goal = input("Enter your career goal: ")

    details["resume"] = resume
    details["skills"] = skills
    details["goal"] = goal

    save_details(details)
    print("\nResume uploaded and profile saved successfully!")
    #------ASK AI AGENT-------
def ask_career_twin(details):
    if not details:
        print("No profile found. Please upload resume first.")
        return

    question = input("Enter your career decision question: ")

    prompt = f"""
You are my AI Career Twin.

Resume:
{details["resume"]}

Skills:
{details["skills"]}

Career Goal:
{details["goal"]}

Question:
{question}

Give answer in this format:

Profile Summary:
Strengths:
Weak Areas:
Decision Analysis:
Recommendation:
Reason:
30-Day Action Plan:
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    print("\nAI Career Twin Response:\n")
    print(response["message"]["content"])


def show_profile(details):
    if not details:
        print("No profile found.")
        return

    print("\nSaved Profile")
    print("Skills:", details.get("skills", ""))
    print("Goal:", details.get("goal", ""))
    print("Resume uploaded: Yes")


details = load_details()

while True:
    print("\nAI Career Twin")
    print("1. Upload Resume / Add Profile")
    print("2. Ask Career Question")
    print("3. Show Profile")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        add_profile(details)
    elif choice == "2":
        ask_career_twin(details)
    elif choice == "3":
        show_profile(details)
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
                