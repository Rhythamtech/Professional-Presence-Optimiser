import os
import sys
from agent import agent_executor
from read_resume import read_pdf


def main():

    # Maintain message history
    history = [("user", "")]
    
    # Load the resume
    resume_path = "Aarav_Patel_Resume.pdf"
    pdf_text = read_pdf(resume_path)
    history.append(("user", "Resume: \n```text\n" + pdf_text + "\n```"))

    history.append(("assistant", "I am ready to help you optimize your professional presence. What would you like me to do?"))

    #menu to choose
    print("\nWhat would you like me to do? (e.g., 'Enhance my resume', 'Draft a cover letter', etc.)")
    print("1. Enhance my resume")
    print("2. Draft a cover letter")
    print("3. Enhance my LinkedIn about section")
    print("4. Generate interview questions")
    print("5. Transform skills for transition")
    print("6. Draft a recruiter message")
    print("7. Draft a follow-up email")
    print("8. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        history.append(("user", "Enhance my resume"))
    elif choice == "2":
        history.append(("user", "Draft a cover letter"))
    elif choice == "3":
        history.append(("user", "Enhance my LinkedIn about section"))
    elif choice == "4":
        history.append(("user", "Generate interview questions"))
    elif choice == "5":
        history.append(("user", "Transform skills for transition"))
    elif choice == "6":
        history.append(("user", "Draft a recruiter message"))
    elif choice == "7":
        history.append(("user", "Draft a follow-up email"))
    elif choice == "8":
        sys.exit()
    else:
        print("Invalid choice. Please try again.")


    while True:
        try:
            # Stream the output
            events = agent_executor.stream(
                {"messages": history},
                stream_mode="values"
            )

            final_message = None
            for event in events:
                if "messages" in event:
                    final_message = event["messages"][-1]

            if final_message:
                print(final_message.content)

        except Exception as e:
            print(f"An unexpected error occurred: {e}")

        user_input = input("You: ")
        history.append(("user", user_input))

        if user_input.lower() == "exit":
            break

if __name__ == "__main__":
    main()
