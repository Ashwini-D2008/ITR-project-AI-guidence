# ============================================================
# AI Career & Study Path Assistant
# Recommendation Engine
# ============================================================

import random

from datasets.careers import CAREERS
from datasets.skills import SKILLS
from datasets.courses import COURSES
from datasets.certifications import CERTIFICATIONS


def get_recommendation(career_category):
    """
    Returns complete recommendation for a predicted career category.
    """

    # ---------------------------------------------------------
    # Career
    # ---------------------------------------------------------

    career = random.choice(CAREERS[career_category])

    # ---------------------------------------------------------
    # Skills
    # ---------------------------------------------------------

    skills = random.sample(
        SKILLS[career_category],
        min(5, len(SKILLS[career_category]))
    )

    # ---------------------------------------------------------
    # Course
    # ---------------------------------------------------------

    course = random.choice(
        COURSES[career_category]
    )

    # ---------------------------------------------------------
    # Certification
    # ---------------------------------------------------------

    certification = random.choice(
        CERTIFICATIONS[career_category]
    )

    # ---------------------------------------------------------
    # Salary
    # ---------------------------------------------------------

    salary = random.choice([

        "3 - 5 LPA",

        "5 - 8 LPA",

        "8 - 12 LPA",

        "12 - 18 LPA",

        "18 - 30 LPA"

    ])

    # ---------------------------------------------------------
    # Roadmap
    # ---------------------------------------------------------

    roadmap = [

        "Learn Fundamentals",

        "Master Required Skills",

        "Build Real Projects",

        "Complete Internship",

        "Earn Certifications",

        "Build Strong Resume",

        "Prepare for Interviews",

        "Apply for Jobs"

    ]

    # ---------------------------------------------------------
    # Return
    # ---------------------------------------------------------

    return {

        "career_category": career_category,

        "career": career,

        "skills": skills,

        "course": course,

        "certification": certification,

        "salary": salary,

        "roadmap": roadmap

    }