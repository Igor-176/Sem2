from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, IntegerField, SubmitField
from wtforms.validators import DataRequired, NumberRange, InputRequired

class RegisterForm(FlaskForm):
    username = StringField('Логин', validators=[DataRequired()])
    password = PasswordField('Пароль', validators=[DataRequired()])
    submit = SubmitField('Зарегистрироваться')

class LoginForm(FlaskForm):
    username = StringField('Логин', validators=[DataRequired()])
    password = PasswordField('Пароль', validators=[DataRequired()])
    submit = SubmitField('Войти')

class PredictForm(FlaskForm):
    age = IntegerField('Возраст', validators=[DataRequired(), NumberRange(min=18, max=100)])
    income = IntegerField('Доход', validators=[DataRequired()])
    loan_amount = IntegerField('Сумма кредита', validators=[DataRequired()])
    loan_term = IntegerField('Срок (мес)', validators=[DataRequired()])
    credit_history = IntegerField('Кредитная история (1/0)', validators=[InputRequired(), NumberRange(min=0, max=1)])
    dependents = IntegerField('Иждивенцы', validators=[InputRequired()])
    monthly_payment = IntegerField('Текущие платежи', validators=[InputRequired()])
    submit = SubmitField('Оценить')