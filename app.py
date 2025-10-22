from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return "Hei, dette er Flask-appen din!"

@app.route('/contact')
def contact():
    return render_template('contact.html')

from datetime import datetime

@app.route('/submit', methods=['POST'])
def submit():
    email = request.form['email']
    title = request.form['title']
    theme = request.form['theme']
    message = request.form['message']

    # Lagre i fil med dato og tid
    with open("submissions.txt", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} | {email} | {title} | {theme} | {message}\n")

    return render_template('thankyou.html', title=title)


    # Foreløpig viser vi bare takk-siden
    return render_template('thankyou.html', title=title)

if __name__ == "__main__":
    app.run(debug=True)

@app.route('/submissions')
def submissions():
    with open("submissions.txt", "r", encoding="utf-8") as f:
        data = f.readlines()
    return "<br>".join(data)


