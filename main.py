from flask import Flask, render_template, request

import random

app = Flask(__name__)

# Dictionary with coutries: city pairs
countries_cities = {
    "Slovenia": "Ljubljana",
    "Austria": "Vienna",
    "Hungary": "Budapest", 
    "Croatia": "Zagreb",
    "Italy": "Rome",
    "Portugal": "Lisbon",
    "Spain": "Madrid",
    "Greece": "Athens",
    "France": "Paris",
    "Poland": "Warsaw",
    "Germany": "Berlin",
    "Belgium": "Brussels",
    "Finland": "Helsinki",
    "Sweden": "Stockholm",
    "Slovakia": "Bratislava",
    "Malta": "Valletta",
    "Czech Republic": "Prague",
    "Netherlands": "Amsterdam",
    }

@app.route("/", methods=["GET", "POST"])
def index():

    feedback = None


    if request.method == "POST":

        answer = request.form.get("answer")
        correct_answer = request.form.get("correct_answer")

        if answer.strip().lower() == correct_answer.lower():
            feedback = "Correct!"
        else:
            feedback = f"Wrong correct would be {correct_answer}!"

    country = random.choice(list(countries_cities.keys()))
    capital = countries_cities[country]

    question = f"What is the capital city of {country}?"


    return render_template("index.html", question=question, correct_answer=capital, feedback=feedback)

if __name__ == "__main__":
    app.run()