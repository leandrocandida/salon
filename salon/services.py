from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required
from .models import Service
from .extensions import db
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, DecimalField, SubmitField
from wtforms.validators import DataRequired, NumberRange

services_bp = Blueprint('services', __name__, url_prefix='/services')


class ServiceForm(FlaskForm):
    name = StringField('Nome do serviço', validators=[DataRequired()])
    duration_minutes = IntegerField('Duração (min)', validators=[DataRequired(), NumberRange(min=1)])
    price = DecimalField('Preço', validators=[DataRequired()])
    submit = SubmitField('Salvar')


@services_bp.route('/')
@login_required
def list_services():
    items = Service.query.order_by(Service.name).all()
    return render_template('services_list.html', items=items)


@services_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create_service():
    form = ServiceForm()
    if form.validate_on_submit():
        s = Service(name=form.name.data, duration_minutes=form.duration_minutes.data, price=form.price.data)
        db.session.add(s)
        db.session.commit()
        flash('Serviço criado', 'success')
        return redirect(url_for('services.list_services'))
    return render_template('service_form.html', form=form)


@services_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit_service(id):
    s = Service.query.get_or_404(id)
    form = ServiceForm(obj=s)
    if form.validate_on_submit():
        s.name = form.name.data
        s.duration_minutes = form.duration_minutes.data
        s.price = form.price.data
        db.session.commit()
        flash('Serviço atualizado', 'success')
        return redirect(url_for('services.list_services'))
    return render_template('service_form.html', form=form, service=s)


@services_bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete_service(id):
    s = Service.query.get_or_404(id)
    db.session.delete(s)
    db.session.commit()
    flash('Serviço excluído', 'info')
    return redirect(url_for('services.list_services'))
