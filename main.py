from core.score import calculate_score
from core.classifier import classify_student
from core.file_handler import save_candidate,load_candidates

def add_candidate():
    name = input("Enter name of candidates : ")
    skills = input("Enter your skills (Require Skills are: Java,SQL,JDBC): ").split(",")
    experience = int(input("Enter your experience : "))
    education = input("Enter your education(Required BE) : ")
    ctc = float(input("Enter CTC : "))
    score = calculate_score(skills,experience,ctc,education)
    status = classify_student(score)
    data = [name,skills,experience,ctc,education,score,status]

    # Save Candidates
    save_candidate(data)
    print("Candidate Added Successfully")

def view_candidate():
    candidates = load_candidates()
    candidates.sort(key=lambda x: x[5],reverse = True)

    print("----------*** RANKED CANDIDATES ***------------ ")
    print("Name \t\t Score \t\t Status")
    for c in candidates:
        print(c[0],"\t",c[5],"\t",c[6])

def main():
    while True:
        print("*** SmartRecruit AI ***")
        print("1. Add Candidate")
        print("2. Load Candidates")
        print("3. Exit")
        choice = int(input("Select option : "))

        if choice == 1:
            add_candidate()
        elif choice == 2:
            view_candidate()
        elif choice == 3:
            print("Exxiting")
            break
        else:
            print("Invalid Option ! Try Again")

main()

    
    










