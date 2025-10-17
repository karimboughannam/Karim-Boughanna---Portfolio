from flask import Flask, render_template, jsonify, request, send_from_directory
import json
from datetime import datetime
import os

app = Flask(__name__)

# Portfolio data
portfolio_data = {
    "personal_info": {
        "name": "Karim Boughannam",
        "title": "Quality Assurance Analyst",
        "location": "Beirut, Lebanon",
        "email": "karim.boughannam2@gmail.com",
        "phone": "+96176619958",
        "linkedin": "in/karim-boughannam-918977230",
        "portfolio": "karimboughannam-portfolio.tiiny.site",
        "summary": "Hi, I'm Karim! 👋 A passionate Quality Assurance Analyst & Automation Engineer dedicated to ensuring software excellence. I thrive on breaking things (in the best way possible!) to make sure users get smooth, high-quality experiences.",
        "objective": "Quality Assurance Analyst with 3+ years of expertise in automation and manual testing, combined with project management skills. Seeking opportunities to leverage my technical QA skills and business mindset to deliver exceptional software quality and drive team success."
    },
    "skills": {
        "Technical": [
            "Quality Assurance Testing & Engineering",
            "Python, Selenium, Playwright, Pytest",
            "CI/CD: Jenkins, GitHub Actions, Azure Pipelines",
            "API Testing & Load Testing",
            "JavaScript, HTML/CSS, SQL",
            "Oracle Database, MySQL, Microsoft SQL Server"
        ],
        "Project Management": [
            "SDLC: Agile, Kanban, Waterfall",
            "Jira, DevOps, TeamCity",
            "Process Improvement",
            "Documentation & Reporting"
        ],
        "Soft Skills": [
            "Leadership & Team Collaboration",
            "Communication & Stakeholder Management",
            "Problem Solving & Decision Making",
            "Time Management & Organization"
        ]
    },
    "projects": [
        {
            "name": "QA Central",
            "company": "Vocantas",
            "description": "Developed a comprehensive Python-based centralized QA hub providing real-time access to live development sites, server specifications, database configurations, and integrated QA tools with an AI-powered knowledge base chatbot.",
            "technologies": ["Python", "Flask", "AI Chatbot", "MySQL", "REST API"],
            "achievements": [
                "Real-time monitoring of live development sites with software version tracking",
                "Centralized access to server specs and database configurations",
                "Integrated AI knowledge base chatbot for instant QA support and documentation",
                "One-stop portal for all day-to-day QA tools and resources",
                "Streamlined testing workflow and reduced setup time by 50%"
            ],
            "icon": "fa-network-wired"
        },
        {
            "name": "QA Test Management System",
            "company": "Vocantas",
            "description": "Built an in-house Python-based test management system to replace Zephyr Scale, providing comprehensive test planning, test case management, and automated test execution capabilities.",
            "technologies": ["Python", "Django", "PostgreSQL", "Selenium", "Pytest"],
            "achievements": [
                "Complete replacement for Zephyr Scale, saving licensing costs",
                "Integrated test planning and test case management in one platform",
                "Automated test execution with real-time reporting",
                "Managed 1000+ test cases with full traceability",
                "Improved team collaboration and test visibility by 40%"
            ],
            "icon": "fa-clipboard-check"
        }
    ],
    "experience": [
        {
            "title": "Quality Assurance Analyst",
            "company": "Vocantas",
            "location": "Canada",
            "period": "January 2024 – Current",
            "achievements": [
                "Developed QA Central and QA Test Management System using Python, streamlining QA processes and improving team efficiency by 40%",
                "Spearheading automation test development with Selenium, Playwright, Python, and Pytest, seamlessly integrating workflows with Jenkins and GitHub Actions",
                "Designed and executed 200+ test cases monthly, achieving a 95% defect detection rate pre-production",
                "Generating detailed automation reports to provide clear insights into software quality",
                "Conducting manual testing across Webservers, IVR, Database, UI, websites, and applications",
                "Leading software deployment and implementation using web servers and TeamCity"
            ]
        },
        {
            "title": "QA Engineer",
            "company": "Journey Mentor",
            "location": "Cyprus",
            "period": "June 2024 - Current",
            "achievements": [
                "Enhanced quality deliverables across Agent Mentor, Trip Mentor, Money Mentor, and Luxury Mentor systems",
                "Conducted comprehensive testing across multiple airline and payment gateway sites",
                "Utilized both manual and automated testing methods, emphasizing Python",
                "Collaborated with UI/UX team to validate and refine modern, user-centric designs",
                "Maintained direct communication with clients and stakeholders"
            ]
        },
        {
            "title": "QA Mentor & Project Manager (Volunteer)",
            "company": "Xpertbot",
            "location": "Lebanon",
            "period": "July 2024 – January 2025",
            "achievements": [
                "Volunteering on weekends as a QA Mentor, coaching aspiring QA professionals on testing best practices and automation frameworks",
                "Led a team of 10+ members to deliver real-world software projects successfully",
                "Implemented agile project management methodologies, enhancing team efficiency by 20%",
                "Mentored team members on quality assurance processes, testing strategies, and automation tools",
                "Coordinated cross-functional teams, reducing project bottlenecks by 15%"
            ]
        },
        {
            "title": "Technical Support Agent",
            "company": "Vocantas",
            "location": "Canada",
            "period": "January 2023 – January 2024",
            "achievements": [
                "Diagnosed and resolved client issues related to company software and networks",
                "Managed diverse communication channels for prompt technical support",
                "Led team projects including Knowledge Base creation and customer audits",
                "Maintained highest customer satisfaction rating on the team"
            ]
        },
        {
            "title": "CS Quality Control",
            "company": "Maids.cc",
            "location": "Abu Dhabi",
            "period": "April 2022 – June 2023",
            "achievements": [
                "Monitored services to ensure compliance with production standards",
                "Evaluated messages and calls for quality assurance purposes",
                "Developed and implemented training programs for customer service employees",
                "Recommended adjustments based on customer feedback and report analysis"
            ]
        }
    ],
    "education": {
        "degree": "Bachelor of Science in Administration Business Computer",
        "institution": "Lebanese Official University Faculty of Technology",
        "location": "Alay, Mont Lebanon",
        "period": "October 2019 - September 2022"
    },
    "certifications": [
        {
            "name": "Project Management",
            "issuer": "Google",
            "date": "January 2024"
        },
        {
            "name": "Microsoft Certified: Azure Fundamentals",
            "issuer": "Microsoft",
            "date": "October 2023"
        },
        {
            "name": "Customer Focus",
            "issuer": "Harvard Business Review",
            "date": "October 2023"
        },
        {
            "name": "Google IT Support",
            "issuer": "Google",
            "date": "July 2022"
        }
    ]
}

@app.route('/')
def index():
    return render_template('index.html', data=portfolio_data)

@app.route('/resume')
def download_resume():
    resume_path = os.path.join(app.root_path, 'static', 'images')
    resume_file = 'Karim_Boughannam_Resume.pdf'
    
    # Check if file exists
    if os.path.exists(os.path.join(resume_path, resume_file)):
        return send_from_directory(resume_path, resume_file, as_attachment=True)
    else:
        return jsonify({"error": "Resume not found. Please add your resume PDF to static/images folder."}), 404

@app.route('/api/contact', methods=['POST'])
def contact():
    data = request.get_json()
    # Here you would typically send an email or save to database
    # For now, just return success
    return jsonify({"status": "success", "message": "Thank you for your message!"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
