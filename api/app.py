from flask import Flask
from flask_cors import CORS
from api.rutas.categoria_rutas import categoria_bp
from api.rutas.usuario_rutas import usuario_bp
from api.rutas.transaccion_rutas import transaccion_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(categoria_bp)
app.register_blueprint(usuario_bp)
app.register_blueprint(transaccion_bp)

@app.route('/')
def inicio():
    return {"mensaje": "Bienvenido a la API Analisis de Gastos"}

if __name__ == '__main__':
    app.run(debug=True)