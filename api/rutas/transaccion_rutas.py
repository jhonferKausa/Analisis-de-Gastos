from flask import Blueprint, request, jsonify
from dao.transaccion_dao import TransaccionDao
from modelos.transaccion import Transaccion
from servicios.transaccion_servicio import TransaccionServicio

transaccion_bp = Blueprint('transaccion_bp', __name__, url_prefix='/transaccion')
dao = TransaccionDao()
servicio = TransaccionServicio()

@transaccion_bp.route('', methods=['POST'])
def insertar_transaccion():
    data = request.get_json()
    resultado, codigo = servicio.insertar_transaccion(data)
    return jsonify(resultado), codigo

@transaccion_bp.route('/<int:id>', methods=['GET'])
def buscar_transaccion(id):
    resultado, codigo = servicio.buscar_transaccion(id)
    return jsonify(resultado), codigo

@transaccion_bp.route('/<int:id>', methods=['PUT'])
def actualizar_transaccion(id):
    data = request.get_json()
    resultado, codigo = servicio.actualizar_transaccion(id, data)
    return jsonify(resultado), codigo

@transaccion_bp.route('/<int:id>', methods=['DELETE'])
def eliminar_transaccion(id):
    resultado, codigo = servicio.eliminar_transaccion(id)
    return jsonify(resultado), codigo

@transaccion_bp.route('/balance/<int:id_usuario>/<int:anio>/<int:mes>', methods=['GET'])
def cal_balance(id_usuario, anio, mes):
    resultado = servicio.cal_balance(id_usuario, anio, mes)
    return jsonify(resultado)

@transaccion_bp.route('/filtrar', methods=['GET'])
def filtrar_trans():
    id_usuario = request.args.get('id_usuario', type=int)
    categoria = request.args.get('nombre_categoria')
    tipo = request.args.get('tipo_categoria')
    fecha_inicio = request.args.get('fecha_inicio')
    fecha_fin = request.args.get('fecha_fin')
    resultados = servicio.filtrar_trans(id_usuario, categoria, tipo, fecha_inicio, fecha_fin)
    return jsonify({
        "exito": True,
        "transacciones": resultados
    })