# ============================================================
# AI Career & Study Path Assistant
# mappings.py
# ============================================================

import random
from careers import CAREERS


def get_career(education, interest, skill_level, preferred_field, cgpa):

    # ===============================
    # Artificial Intelligence
    # ===============================
    if (
        "AIML" in education
        or interest == "Artificial Intelligence"
        or preferred_field == "Artificial Intelligence"
    ):
        return random.choice(CAREERS["Artificial Intelligence"])

    # ===============================
    # Technology
    # ===============================
    elif (
        "Computer" in education
        or "IT" in education
        or "CSE" in education
        or interest in [
            "Software Development",
            "Web Development",
            "App Development"
        ]
        or preferred_field == "Technology"
    ):
        return random.choice(CAREERS["Technology"])

    # ===============================
    # Data Analytics
    # ===============================
    elif interest in [
        "Data Analytics",
        "Data Science"
    ]:
        return random.choice(CAREERS["Data Analytics"])

    # ===============================
    # Cloud Computing
    # ===============================
    elif (
        interest == "Cloud Computing"
        or preferred_field == "Cloud Computing"
    ):
        return random.choice(CAREERS["Cloud Computing"])

    # ===============================
    # Cyber Security
    # ===============================
    elif (
        interest == "Cyber Security"
        or preferred_field == "Cyber Security"
    ):
        return random.choice(CAREERS["Cyber Security"])

    # ===============================
    # Engineering
    # ===============================
    elif (
        "Mechanical" in education
        or "Civil" in education
        or "Electrical" in education
        or "Electronics" in education
    ):
        return random.choice(CAREERS["Engineering"])

    # ===============================
    # Medical
    # ===============================
    elif (
        education in [
            "MBBS",
            "BDS",
            "BAMS",
            "BHMS",
            "B.Pharm",
            "B.Sc Nursing"
        ]
        or interest == "Medical"
    ):
        return random.choice(CAREERS["Medical"])

    # ===============================
    # Finance
    # ===============================
    elif (
        education == "B.Com"
        or interest == "Finance"
    ):
        return random.choice(CAREERS["Finance"])

    # ===============================
    # Law
    # ===============================
    elif (
        education == "LLB"
        or interest == "Law"
    ):
        return random.choice(CAREERS["Law"])

    # ===============================
    # Design
    # ===============================
    elif (
        education in ["B.Des", "BFA"]
        or interest in [
            "Graphic Design",
            "UI UX Design",
            "Fashion Design"
        ]
    ):
        return random.choice(CAREERS["Design"])

    # ===============================
    # Media
    # ===============================
    elif interest in [
        "Journalism",
        "Photography"
    ]:
        return random.choice(CAREERS["Media"])

    # ===============================
    # Business
    # ===============================
    elif (
        education == "BBA"
        or interest in [
            "Business",
            "Entrepreneurship"
        ]
    ):
        return random.choice(CAREERS["Business"])

    # ===============================
    # Marketing
    # ===============================
    elif interest == "Marketing":
        return random.choice(CAREERS["Marketing"])

    # ===============================
    # Aviation
    # ===============================
    elif interest == "Aviation":
        return random.choice(CAREERS["Aviation"])

    # ===============================
    # Agriculture
    # ===============================
    elif (
        education == "B.Agri"
        or interest == "Agriculture"
    ):
        return random.choice(CAREERS["Agriculture"])

    # ===============================
    # Science
    # ===============================
    elif (
        education.startswith("BSc")
        or interest == "Science"
    ):
        return random.choice(CAREERS["Science"])

    # ===============================
    # Education
    # ===============================
    elif (
        education == "B.Ed"
        or interest == "Education"
    ):
        return random.choice(CAREERS["Education"])

    # ===============================
    # Defence
    # ===============================
    elif interest == "Defence":
        return random.choice(CAREERS["Defence"])

    # ===============================
    # Government
    # ===============================
    elif interest == "Government Jobs":
        return random.choice(CAREERS["Government"])

    # ===============================
    # Hospitality
    # ===============================
    elif (
        education == "BHM"
        or interest == "Hotel Management"
    ):
        return random.choice(CAREERS["Hospitality"])

    # ===============================
    # High CGPA Rule
    # ===============================
    elif cgpa >= 9.0:
        return random.choice(CAREERS["Artificial Intelligence"])

    # ===============================
    # Default
    # ===============================
    else:
        return random.choice(CAREERS["Technology"])