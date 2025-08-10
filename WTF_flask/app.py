from flask import Flask, render_template
from flask_wtf import *
from wtforms import *
from wtforms.validators import *

app = Flask(__name__)
app.config['SECRET_KEY'] = 'mykey'  # Required for CSRF

class MyForm(FlaskForm):
    name = StringField('Username')
    passw = PasswordField('Password')
    email = StringField('Email')
    Phone = IntegerField('Phone No:')
    gender = SelectField('Gender', choices=[('male', 'Male'), ('female', 'Female')])
    submit = SubmitField('Submit')

@app.route('/', methods=['POST', 'GET'])
def home():
    f1 = MyForm()
    if f1.validate_on_submit():
        return "Registration Successful!!"
    return render_template('home.html', f1=f1)

if __name__ == '__main__':
    app.run(debug=True)
