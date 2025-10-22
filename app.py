from flask import Flask, render_template, redirect, url_for, request
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, EmailField
from wtforms.validators import DataRequired, Email
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'superhemmelig'

# Bruk SQLite som lokal database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///contacts.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# --- Database-modell ---
class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), nullable=False)
    title = db.Column(db.String(120), nullable=False)
    theme = db.Column(db.String(50), nullable=False)
    message = db.Column(db.Text, nullable=False)
    date = db.Column(db.DateTime, default=datetime.now)
    status = db.Column(db.String(20), default="Åpen")  # Statusfelt

class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    contact_id = db.Column(db.Integer, db.ForeignKey('contact.id'), nullable=False)
    note = db.Column(db.Text, nullable=False)
    date = db.Column(db.DateTime, default=datetime.now)

    # Relasjon til Contact
    contact = db.relationship('Contact', backref=db.backref('messages', lazy=True))

# --- WTForms skjema ---
class ContactForm(FlaskForm):
    email = EmailField('E-post', validators=[DataRequired(), Email()])
    title = StringField('Tittel', validators=[DataRequired()])
    theme = SelectField('Tema', choices=[
        ('Teknisk support', 'Teknisk support'),
        ('Salg', 'Salg'),
        ('Annen henvendelse', 'Annen henvendelse')
    ])
    message = TextAreaField('Melding', validators=[DataRequired()])

# --- Ruter ---
@app.route('/')
def home():
    return render_template('home.html')

@app.route('/add_message/<int:id>', methods=['POST'])
def add_message(id):
    contact = Contact.query.get_or_404(id)
    note = request.form.get('note')
    if note:
        new_msg = Message(contact_id=contact.id, note=note)
        db.session.add(new_msg)
        db.session.commit()
    return redirect(url_for('submissions'))

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    form = ContactForm()
    if form.validate_on_submit():
        new_contact = Contact(
            email=form.email.data,
            title=form.title.data,
            theme=form.theme.data,
            message=form.message.data
        )
        db.session.add(new_contact)
        db.session.commit()
        return render_template('thankyou.html', title=form.title.data)
    return render_template('contact.html', form=form)

@app.route('/submissions')
def submissions():
    contacts = Contact.query.order_by(Contact.date.desc()).all()
    return render_template('submissions.html', contacts=contacts)

# --- Rute for å oppdatere status ---
@app.route('/update_status/<int:id>', methods=['POST'])
def update_status(id):
    contact = Contact.query.get_or_404(id)
    new_status = request.form.get('status')
    if new_status:
        contact.status = new_status
        db.session.commit()
    return redirect(url_for('submissions'))

# --- Kjør app ---
if __name__ == "__main__":
    with app.app_context():
        db.create_all()  # Lager databasen med statusfelt
    app.run(debug=True)
