from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from .models import Product
from .forms import ProductForm
from .extensions import db

inventory_bp = Blueprint('inventory', __name__, url_prefix='/inventory')


@inventory_bp.route('/')
@login_required
def list_products():
    products = Product.query.order_by(Product.name).all()
    return render_template('inventory_list.html', products=products)


@inventory_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create_product():
    form = ProductForm()
    if form.validate_on_submit():
        p = Product(name=form.name.data, description=form.description.data, quantity=form.quantity.data, price=form.price.data)
        db.session.add(p)
        db.session.commit()
        flash('Produto criado', 'success')
        return redirect(url_for('inventory.list_products'))
    return render_template('product_form.html', form=form)


@inventory_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit_product(id):
    p = Product.query.get_or_404(id)
    form = ProductForm(obj=p)
    if form.validate_on_submit():
        p.name = form.name.data
        p.description = form.description.data
        p.quantity = form.quantity.data
        p.price = form.price.data
        db.session.commit()
        flash('Produto atualizado', 'success')
        return redirect(url_for('inventory.list_products'))
    return render_template('product_form.html', form=form, product=p)


@inventory_bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete_product(id):
    p = Product.query.get_or_404(id)
    db.session.delete(p)
    db.session.commit()
    flash('Produto excluído', 'info')
    return redirect(url_for('inventory.list_products'))
