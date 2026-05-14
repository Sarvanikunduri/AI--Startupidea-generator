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
        Suggest a profitable startup idea for someone with:

        Skill: {skill}
        Interest: {interest}
        Budget: ₹{budget}

        Provide:
        - Business idea name
        - Description
        - How to start
        - Monetization strategy
        """

        output = generate_ai_ideas(prompt)

    return render_template("index.html", output=output)


if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)

