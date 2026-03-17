from flask import Flask, render_template, request, session, redirect
import random

app = Flask(__name__)
app.secret_key = "secret123"

MAX_ATTEMPTS = 7

@app.route("/", methods=["GET", "POST"])
def game():

    if "number" not in session:
        session["number"] = random.randint(1, 100)
        session["attempts"] = 0

    message = ""
    hint = ""

    if request.method == "POST":

        guess = int(request.form["guess"])
        session["attempts"] += 1

        number = session["number"]
        attempts = session["attempts"]

        if guess == number:
            message = f"🎉 Correct! The number was {number}. You guessed it in {attempts} attempts."
            session.pop("number")
            session.pop("attempts")

        elif attempts >= MAX_ATTEMPTS:
            message = f"❌ Game Over! The number was {number}."
            session.pop("number")
            session.pop("attempts")

        elif guess < number:
            hint = "📈 Too low! Try higher."

        else:
            hint = "📉 Too high! Try lower."

    attempts = session.get("attempts", 0)
    progress = int((attempts / MAX_ATTEMPTS) * 100)

    return render_template(
        "game.html",
        message=message,
        hint=hint,
        attempts=attempts,
        max_attempts=MAX_ATTEMPTS,
        progress=progress
    )


@app.route("/restart")
def restart():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)