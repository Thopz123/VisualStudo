from flask import Flask, render_template
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, EmailField
from wtforms.validators import DataRequired, Email
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'superhemmelig'  # Kreves for CSRF-beskyttelse

# --- WTForms skjema ---
class ContactForm(FlaskForm):
    email = EmailField('E-post', validators=[DataRequired(), Email()])
    title = StringField('Tittel', validators=[DataRequired()])
    theme = SelectField('Tema', choices=[
        ('Teknisk support','Teknisk support'),
        ('Salg','Salg'),
        ('Annen henvendelse','Annen henvendelse')
    ])
    message = TextAreaField('Melding', validators=[DataRequired()])

# --- Ruter ---
@app.route('/')
def home():
    return render_template('home.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    form = ContactForm()
    if form.validate_on_submit():
        # Lagre i fil med dato og tid
        with open("submissions.txt", "a", encoding="utf-8") as f:
            f.write(f"{datetime.now()} | {form.email.data} | {form.title.data} | {form.theme.data} | {form.message.data}\n")
        return render_template('thankyou.html', title=form.title.data)
    return render_template('contact.html', form=form)

# --- Submissions-filruting (valgfritt) ---
@app.route('/submissions')
def submissions():
    with open("submissions.txt", "r", encoding="utf-8") as f:
        data = f.read()
    return "<pre>" + data + "</pre>"

# --- Kjør app ---
if __name__ == "__main__":
    app.run(debug=True)
