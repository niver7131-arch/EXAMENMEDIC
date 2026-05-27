from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    
    # Configuración de base de datos SQLite
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///citas.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'tu-clave-secreta-para-sesiones'
    
    db.init_app(app)
    Migrate(app, db)
    
    from app.models import Medico, Paciente, Cita
    
    from app.blueprints.medicos import bp_medicos
    from app.blueprints.pacientes import bp_pacientes
    from app.blueprints.citas import bp_citas
    
    app.register_blueprint(bp_medicos, url_prefix='/medicos')
    app.register_blueprint(bp_pacientes, url_prefix='/pacientes')
    app.register_blueprint(bp_citas, url_prefix='/citas')
    
    # Ruta principal con diseño mejorado
    @app.route('/')
    def index():
        return render_template('index.html')
    
    return app