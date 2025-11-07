from flask import Blueprint, request, jsonify
from dao.usuario_dao import UsuarioDAO
from modelos.usuario import Usuario
from servicios.usuario_servicio import UsuarioServicio

usuario_bp = Blueprint('usuario_bp', __name__, url_prefix='/usuarios')
dao = UsuarioDAO()
servicio = UsuarioServicio()

@usuario_bp.route('', methods=['POST'])
def insertar_usuario():
    data = request.get_json()
    resultado, codigo = servicio.insertar_usuario(data)
    return jsonify(resultado), codigo

@usuario_bp.route('/<int:id>', methods=['GET'])
def buscar_usuario(id):
    resultado, codigo = servicio.buscar_usuario(id)
    return jsonify(resultado), codigo

@usuario_bp.route('/<int:id>', methods=['PUT'])
def actualizar_usuario(id):
    data = request.get_json()
    resultado, codigo = servicio.actualizar_usuario(id, data)
    return jsonify(resultado), codigo

@usuario_bp.route('/<int:id>', methods=['DELETE'])
def eliminar_usuario(id):
    resultado, codigo = servicio.eliminar_usuario(id)
    return jsonify(resultado), codigo