# ============================================================
# AI Career & Study Path Assistant
# Study Path
# ============================================================

import streamlit as st

st.title("📚 Career Study Roadmap")

st.markdown("---")

career = st.selectbox(

    "Select Career Category",

    [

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

)

st.markdown("---")

roadmaps = {

    "Artificial Intelligence":[
        "Learn Python",
        "Learn Mathematics",
        "Learn Machine Learning",
        "Learn Deep Learning",
        "Build AI Projects",
        "Complete Internship",
        "Get AI Certification",
        "Apply for AI Jobs"
    ],

    "Technology":[
        "Learn Programming",
        "Learn DSA",
        "Build Projects",
        "Learn Git & GitHub",
        "Complete Internship",
        "Prepare Resume",
        "Apply for Jobs"
    ],

    "Cloud Computing":[
        "Learn Linux",
        "Networking Basics",
        "AWS / Azure / GCP",
        "Docker",
        "Kubernetes",
        "Cloud Projects",
        "Certification"
    ],

    "Cyber Security":[
        "Networking",
        "Linux",
        "Ethical Hacking",
        "Penetration Testing",
        "CTF Practice",
        "Security Certification"
    ],

    "Data Analytics":[
        "Excel",
        "SQL",
        "Python",
        "Power BI",
        "Tableau",
        "Projects"
    ],

    "Engineering":[
        "Core Subjects",
        "CAD Tools",
        "Mini Project",
        "Major Project",
        "Internship",
        "Placement"
    ],

    "Medical":[
        "Medical Studies",
        "Clinical Practice",
        "Hospital Training",
        "Internship",
        "License"
    ],

    "Finance":[
        "Accounting",
        "Taxation",
        "Excel",
        "Financial Analysis",
        "Certification"
    ],

    "Law":[
        "Legal Studies",
        "Case Studies",
        "Court Internship",
        "Practice"
    ],

    "Design":[
        "Photoshop",
        "Illustrator",
        "Figma",
        "Portfolio",
        "Freelancing"
    ],

    "Media":[
        "Photography",
        "Video Editing",
        "Content Creation",
        "Portfolio"
    ],

    "Business":[
        "Management",
        "Marketing",
        "Finance",
        "Startup",
        "Leadership"
    ],

    "Marketing":[
        "SEO",
        "Digital Marketing",
        "Social Media",
        "Google Ads",
        "Projects"
    ],

    "Aviation":[
        "Flight Training",
        "Simulator",
        "DGCA Exam",
        "License"
    ],

    "Agriculture":[
        "Modern Farming",
        "Soil Science",
        "Agri Technology",
        "Projects"
    ],

    "Science":[
        "Research",
        "Laboratory",
        "Projects",
        "Higher Studies"
    ],

    "Education":[
        "Teaching Skills",
        "B.Ed",
        "Classroom Practice",
        "Certification"
    ],

    "Defence":[
        "Physical Fitness",
        "Written Exam",
        "Medical Test",
        "Training"
    ],

    "Government Jobs":[
        "Competitive Exam",
        "Reasoning",
        "GK",
        "Interview"
    ],

    "Hospitality":[
        "Communication",
        "Hotel Training",
        "Internship",
        "Placement"
    ]

}

st.subheader(f"📌 Roadmap for {career}")

for i, step in enumerate(roadmaps[career], start=1):

    st.write(f"{i}. {step}")

st.success("Follow this roadmap to achieve your career goal.")