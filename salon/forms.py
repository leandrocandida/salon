from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, IntegerField, DecimalField, TextAreaField, DateField, DateTimeField, SelectField
from wtforms.validators import DataRequired, Email, EqualTo, Length, NumberRange


class LoginForm(FlaskForm):
    username = StringField('Usuário', validators=[DataRequired()])
    password = PasswordField('Senha', validators=[DataRequired()])
    submit = SubmitField('Entrar')


class RegisterForm(FlaskForm):
    username = StringField('Usuário', validators=[DataRequired(), Length(min=3)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Senha', validators=[DataRequired(), Length(min=6)])
    password2 = PasswordField('Repita a senha', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Registrar')


class ProductForm(FlaskForm):
    name = StringField('Nome do produto', validators=[DataRequired()])
    description = TextAreaField('Descrição')
    quantity = IntegerField('Quantidade', validators=[DataRequired(), NumberRange(min=0)])
    price = DecimalField('Preço', validators=[DataRequired()])
    submit = SubmitField('Salvar')


class AccountForm(FlaskForm):
    kind = SelectField('Tipo', choices=[('payable', 'A pagar'), ('receivable', 'A receber')], validators=[DataRequired()])
    description = StringField('Descrição', validators=[DataRequired()])
    amount = DecimalField('Valor', validators=[DataRequired()])
    due_date = DateField('Data de vencimento', validators=[DataRequired()], format='%Y-%m-%d')
    submit = SubmitField('Salvar')


class AppointmentForm(FlaskForm):
    client_name = StringField('Nome do cliente', validators=[DataRequired()])
    service_id = SelectField('Serviço', coerce=int, validators=[DataRequired()])
    user_id = SelectField('Profissional', coerce=int, validators=[DataRequired()])
    start_time = DateTimeField('Início', validators=[DataRequired()], format='%Y-%m-%d %H:%M')
    end_time = DateTimeField('Fim', validators=[DataRequired()], format='%Y-%m-%d %H:%M')
    notes = TextAreaField('Observações')
    submit = SubmitField('Agendar')
