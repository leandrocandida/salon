from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from .models import Appointment, Service, User
from .forms import AppointmentForm
from .extensions import db
from datetime import datetime
from .timezone_utils import from_iso

appointments_bp = Blueprint('appointments', __name__, url_prefix='/appointments')


@appointments_bp.route('/')
@login_required
def list_appointments():
    items = Appointment.query.order_by(Appointment.start_time).all()
    return render_template('appointments_list.html', items=items)


@appointments_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create_appointment():
    form = AppointmentForm()
    services = Service.query.order_by(Service.name).all()
    form.service_id.choices = [(s.id, f"{s.name} ({s.duration_minutes}m)") for s in services]
    
    users = User.query.order_by(User.username).all()
    form.user_id.choices = [(u.id, u.username) for u in users]

    # pre-fill from querystring when present (clicking calendar)
    if request.method == 'GET':
        start_q = request.args.get('start')
        end_q = request.args.get('end')
        from datetime import datetime
        try:
            if start_q:
                form.start_time.data = datetime.fromisoformat(start_q)
            if end_q:
                form.end_time.data = datetime.fromisoformat(end_q)
        except Exception:
            pass
        # Preencher com usuário atual por padrão
        form.user_id.data = current_user.id

    if form.validate_on_submit():
        selected_service = Service.query.get(form.service_id.data) if form.service_id.data else None
        a = Appointment(
            client_name=form.client_name.data,
            service=selected_service.name if selected_service else None,
            service_id=selected_service.id if selected_service else None,
            user_id=form.user_id.data,
            start_time=form.start_time.data,
            end_time=form.end_time.data,
            notes=form.notes.data,
        )
        db.session.add(a)
        db.session.commit()
        flash('Agendamento criado', 'success')
        return redirect(url_for('appointments.list_appointments'))
    return render_template('appointment_form.html', form=form)


@appointments_bp.route('/events')
@login_required
def events():
    items = Appointment.query.order_by(Appointment.start_time).all()
    events = []
    for it in items:
        title = f"{it.client_name} - {it.service or ''}".strip(' -')
        events.append({
            'id': it.id,
            'title': title,
            'start': it.start_time.isoformat(),
            'end': it.end_time.isoformat(),
        })
    from flask import jsonify
    return jsonify(events)


@appointments_bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete_appointment(id):
    a = Appointment.query.get_or_404(id)
    db.session.delete(a)
    db.session.commit()
    flash('Agendamento excluído', 'info')
    return redirect(url_for('appointments.list_appointments'))


def check_overlap(start_time, end_time, exclude_id=None):
    """Check if there's any overlapping appointment."""
    query = Appointment.query.filter(
        Appointment.start_time < end_time,
        Appointment.end_time > start_time
    )
    if exclude_id:
        query = query.filter(Appointment.id != exclude_id)
    return query.first() is not None


@appointments_bp.route('/api/services')
@login_required
def api_services():
    """Return all services as JSON for modal select."""
    services = Service.query.order_by(Service.name).all()
    return jsonify([{
        'id': s.id,
        'name': s.name,
        'duration_minutes': s.duration_minutes,
        'price': float(s.price)
    } for s in services])


@appointments_bp.route('/api/create', methods=['POST'])
@login_required
def api_create():
    """Create appointment via AJAX."""
    try:
        data = request.get_json()
        
        # Parse datetimes with timezone support
        start_time = from_iso(data['start_time'])
        end_time = from_iso(data['end_time'])
        
        # Validate times
        if end_time <= start_time:
            return jsonify({'error': 'Horário de fim deve ser posterior ao início'}), 400
        
        # Validate overlap
        if check_overlap(start_time, end_time):
            return jsonify({'error': 'Horário conflita com outro agendamento'}), 400
        
        # Get service
        service = Service.query.get(data['service_id']) if data.get('service_id') else None
        
        # Create appointment
        appointment = Appointment(
            client_name=data['client_name'],
            service=service.name if service else None,
            service_id=service.id if service else None,
            start_time=start_time,
            end_time=end_time,
            notes=data.get('notes', '')
        )
        
        db.session.add(appointment)
        db.session.commit()
        
        return jsonify({
            'id': appointment.id,
            'message': 'Agendamento criado com sucesso'
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@appointments_bp.route('/api/update/<int:id>', methods=['PUT'])
@login_required
def api_update(id):
    """Update appointment via AJAX."""
    try:
        appointment = Appointment.query.get_or_404(id)
        data = request.get_json()
        
        # Parse datetimes with timezone support
        start_time = from_iso(data['start_time'])
        end_time = from_iso(data['end_time'])
        
        # Validate times
        if end_time <= start_time:
            return jsonify({'error': 'Horário de fim deve ser posterior ao início'}), 400
        
        # Validate overlap (excluding current appointment)
        if check_overlap(start_time, end_time, exclude_id=id):
            return jsonify({'error': 'Horário conflita com outro agendamento'}), 400
        
        # Get service
        service = Service.query.get(data['service_id']) if data.get('service_id') else None
        
        # Update fields
        appointment.client_name = data['client_name']
        appointment.service = service.name if service else None
        appointment.service_id = service.id if service else None
        appointment.start_time = start_time
        appointment.end_time = end_time
        appointment.notes = data.get('notes', '')
        
        db.session.commit()
        
        return jsonify({
            'id': appointment.id,
            'message': 'Agendamento atualizado com sucesso'
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@appointments_bp.route('/api/delete/<int:id>', methods=['DELETE'])
@login_required
def api_delete(id):
    """Delete appointment via AJAX."""
    try:
        appointment = Appointment.query.get_or_404(id)
        db.session.delete(appointment)
        db.session.commit()
        return jsonify({'message': 'Agendamento excluído com sucesso'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@appointments_bp.route('/api/get/<int:id>')
@login_required
def api_get(id):
    """Get single appointment details for editing."""
    appointment = Appointment.query.get_or_404(id)
    return jsonify({
        'id': appointment.id,
        'client_name': appointment.client_name,
        'service_id': appointment.service_id,
        'start_time': appointment.start_time.isoformat(),
        'end_time': appointment.end_time.isoformat(),
        'notes': appointment.notes or ''
    })

