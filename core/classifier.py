# Classify STudents As per there Marks

def classify_student(score):
    if score >= 85:
        return "Immediately Hire"
    elif score >= 70:
        return "Hire"
    elif score >= 50:
        return "consider"
    else:
        return "reject"