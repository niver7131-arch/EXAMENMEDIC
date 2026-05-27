from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models import Cita, Medico, Paciente

bp_citas = Blueprint('citas', __name__)

@bp_citas.route('/')
def lista():
    citas = Cita.query.all()
    return render_template('citas/lista.html', citas=citas)

@bp_citas.route('/crear', methods=['GET', 'POST'])
def crear():
    if request.method == 'POST':
        c = Cita(
            fecha=request.form['fecha'],
            hora=request.form['hora'],
            medico_id=request.form['medico_id'],
            paciente_id=request.form['paciente_id']
        )
        db.session.add(c)
        db.session.commit()
        return redirect(url_for('citas.lista'))
    medicos = Medico.query.all()
    pacientes = Paciente.query.all()
    return render_template('citas/crear.html', medicos=medicos, pacientes=pacientes)

@bp_citas.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    c = Cita.query.get_or_404(id)
    if request.method == 'POST':
        c.fecha = request.form['fecha']
        c.hora = request.form['hora']
        c.medico_id = request.form['medico_id']
        c.paciente_id = request.form['paciente_id']
        db.session.commit()
        return redirect(url_for('citas.lista'))
    medicos = Medico.query.all()
    pacientes = Paciente.query.all()
    return render_template('citas/editar.html', cita=c, medicos=medicos, pacientes=pacientes)

@bp_citas.route('/eliminar/<int:id>')
def eliminar(id):
    c = Cita.query.get_or_404(id)
    db.session.delete(c)
    db.session.commit()
    return redirect(url_for('citas.lista'))