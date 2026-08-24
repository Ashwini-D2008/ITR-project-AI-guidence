# ============================================================
# AI Career & Study Path Assistant
# Dataset Generator
# ============================================================

import random
import pandas as pd
from faker import Faker

from careers import CAREERS
from skills import SKILLS
from courses import COURSES
from certifications import CERTIFICATIONS
from mappings import get_career

fake = Faker("en_IN")
random.seed(42)

# ============================================================
# Total Records
# ============================================================

TOTAL_RECORDS = 120679

# ============================================================
# Education List
# ============================================================

EDUCATION = [

    "Diploma AIML",
    "Diploma Computer",
    "Diploma IT",

    "B.Tech AIML",
    "B.Tech CSE",
    "B.Tech IT",

    "BCA",
    "MCA",

    "B.Com",
    "BBA",

    "LLB",

    "MBBS",
    "BDS",
    "B.Pharm",

    "BHM",

    "B.Sc Computer Science",

    "Mechanical Engineering",
    "Civil Engineering",
    "Electrical Engineering",
    "Electronics Engineering"
]

# ============================================================
# Skill Level
# ============================================================

SKILL_LEVEL = [
    "Beginner",
    "Intermediate",
    "Advanced"
]

# ============================================================
# Preferred Field
# ============================================================

PREFERRED_FIELD = list(CAREERS.keys())

# ============================================================
# Interest
# ============================================================

INTEREST = [

    "Artificial Intelligence",
    "Technology",
    "Cloud Computing",
    "Cyber Security",
    "Data Analytics",
    "Engineering",
    "Medical",
    "Finance",
    "Law",
    "Design",
    "Media",
    "Business",
    "Marketing",
    "Aviation",
    "Agriculture",
    "Science",
    "Education",
    "Defence",
    "Government Jobs",
    "Hospitality"
]

# ============================================================
# Dataset Container
# ============================================================

dataset = []

# ============================================================
# Generate Dataset
# ============================================================

for student_id in range(1, TOTAL_RECORDS + 1):

    age = random.randint(17, 28)

    education = random.choice(EDUCATION)

    cgpa = round(random.uniform(5.0, 10.0), 2)

    interest = random.choice(INTEREST)

    skill_level = random.choice(SKILL_LEVEL)

    preferred_field = random.choice(PREFERRED_FIELD)

    # --------------------------------------------------------
    # Career Prediction using Rules
    # --------------------------------------------------------

   # --------------------------------------------------------
# Career Prediction using Rules
# --------------------------------------------------------

recommended_career = get_career(
    education,
    interest,
    skill_level,
    preferred_field,
    cgpa
)

# --------------------------------------------------------
# Find Career Category
# --------------------------------------------------------

career_category = ""

for category, careers in CAREERS.items():

    if recommended_career in careers:

        career_category = category

        break


    # --------------------------------------------------------
    # Skills
    # --------------------------------------------------------

    required_skills = ", ".join(
        random.sample(SKILLS[career_category], 5)
    )

    # --------------------------------------------------------
    # Course
    # --------------------------------------------------------

    recommended_course = random.choice(
        COURSES[career_category]
    )

    # --------------------------------------------------------
    # Certification
    # --------------------------------------------------------

    certification = random.choice(
        CERTIFICATIONS[career_category]
    )

    # --------------------------------------------------------
    # Salary
    # --------------------------------------------------------

    salary = random.choice([
        "3-5 LPA",
        "5-8 LPA",
        "8-12 LPA",
        "12-18 LPA",
        "18-30 LPA"
    ])

    # --------------------------------------------------------
    # Match Score
    # --------------------------------------------------------

    match_score = random.randint(70, 100)

    # --------------------------------------------------------
    # Learning Roadmap
    # --------------------------------------------------------

    roadmap = (
        "Learn Fundamentals → "
        "Build Projects → "
        "Internship → "
        "Certification → "
        "Placement"
    )

    # --------------------------------------------------------
    # Save Record
    # --------------------------------------------------------

    dataset.append({

        "Student_ID": student_id,
        "Age": age,
        "Education": education,
        "CGPA": cgpa,
        "Interest": interest,
        "Skill_Level": skill_level,
        "Preferred_Field": preferred_field,

        "Recommended_Career": recommended_career,
        "Career_Category": career_category,

        "Required_Skills": required_skills,
        "Recommended_Course": recommended_course,
        "Certification": certification,

        "Salary_Range": salary,

        "Learning_Roadmap": roadmap,

        "Match_Score": match_score

    })


    # ============================================================
# Create DataFrame
# ============================================================

df = pd.DataFrame(dataset)

# ============================================================
# Show Preview
# ============================================================

print("\n================ FIRST 5 RECORDS ================\n")
print(df.head())

print("\n===============================================")
print(f"Dataset Shape : {df.shape}")
print("===============================================\n")

# ============================================================
# Save Dataset
# ============================================================

output_file = "career_dataset.csv"

df.to_csv(output_file, index=False)

print("✅ AI Career Dataset Generated Successfully")
print(f"📁 File Saved As : {output_file}")