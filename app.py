from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return "Hei, dette er Flask-appen din!"

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/submit', methods=['POST'])
def submit():
    email = request.form['email']
    title = request.form['title']
    theme = request.form['theme']
    message = request.form['message']

    # Foreløpig viser vi bare takk-siden
    return render_template('thankyou.html', title=title)

if __name__ == "__main__":
    app.run(debug=True)

