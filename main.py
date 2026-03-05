from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/sumbit", methods=["POST"])
def sumbit():
    user_message = request.form.get("message", "")

    if not user_message.strip():
        reply = "Ты ничего не ввёл - напиши что-нибудь!"
    else:
        reply = f"Я получил твой текст: {user_message}. Отлично! Скоро добавим AI!!!"

    return render_template("result.html", user_message=user_message, reply=reply)

if __name__ == "__main__":
    app.run(debug=True)

    