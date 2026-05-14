from flask import Flask, render_template, request
from agents.idea_agent import generate_ai_ideas

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    output = None

    if request.method == "POST":
        skill = request.form.get("skill")
        interest = request.form.get("interest")
        budget = request.form.get("budget")

        prompt = f"""
You are a startup consultant.

Generate a startup idea for:

Skill: {skill}
Interest: {interest}
Budget: ₹{budget}

Provide:

1. Startup Name
2. Short Description
3. Revenue Model
4. SWOT Analysis (Strengths, Weaknesses, Opportunities, Threats)
5. Risks & Limitations
6. 6-Month Action Plan

Keep it concise and practical.
"""

        output = generate_ai_ideas(prompt)

    return render_template("index.html", output=output)


if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)
