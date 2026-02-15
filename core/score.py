require_skills = ["Java","SQL","JDBC"]
def calculate_score(skills,experience,ctc,education):
    score = 0

    # Skill Score(40 %)
    skill_match = 0
    for skill in require_skills:
        if skill in skills:
            skill_match += 1
    score += (skill_match/3)*40

    # Experience Score(25 %)
    if 2 <= experience <= 4:
        score += 25
    elif experience>4:
        score += 15

    # CTC Score (20 %)
    if ctc <= 10:
        score += 20
    elif ctc<=15:
        score += 10
    
    # Education Score (15 %)

    if education == "BE":
        score += 15
    
    return score

# s1 = calculate_score(["JDBd"],0,91,"BE")
# print(s1)

        
  

