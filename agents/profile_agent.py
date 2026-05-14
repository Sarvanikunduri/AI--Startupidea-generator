def profile_agent():
    skills = input("Enter your skills: ").lower().split(",")
    interests = input("Enter your interests: ").lower().split(",")
    budget = int(input("Enter your budget (₹): "))

    return {
        "skills": [s.strip() for s in skills],
        "interests": [i.strip() for i in interests],
        "budget": budget
    }
