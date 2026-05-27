from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models import Paciente

bp_pacientes = Blueprint('pacientes', __name__)

@bp_pacientes.route('/')
def lista():
    pacientes = Paciente.query.all()
    return render_template('pacientes/lista.html', pacientes=pacientes)

@bp_pacientes.route('/crear', methods=['GET', 'POST'])
def crear():
    if request.method == 'POST':
        p = Paciente(nombre=request.form['nombre'], telefono=request.form['telefono'])
        db.session.add(p)
        db.session.commit()
        return redirect(url_for('pacientes.lista'))
    return render_template('pacientes/crear.html')

@bp_pacientes.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    p = Paciente.query.get_or_404(id)
    if request.method == 'POST':
        p.nombre = request.form['nombre']
        p.telefono = request.form['telefono']
        db.session.commit()
        return redirect(url_for('pacientes.lista'))
    return render_template('pacientes/editar.html', paciente=p)

@bp_pacientes.route('/eliminar/<int:id>')
def eliminar(id):
    p = Paciente.query.get_or_404(id)
    db.session.delete(p)
    db.session.commit()
    return redirect(url_for('pacientes.lista'))