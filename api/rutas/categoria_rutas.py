from flask import Blueprint, request, jsonify
from dao.categoria_dao import CategoriaDAO
from modelos.categoria import Categoria
from servicios.categoria_servicio import CategoriaServicio

categoria_bp = Blueprint('categoria_bp', __name__, url_prefix='/categorias')
dao = CategoriaDAO()
servicio = CategoriaServicio()

@categoria_bp.route('', methods=['POST'])
def insertar_categoria():
    data = request.get_json()
    resultado, codigo = servicio.insertar_categoria(data)
    return jsonify(resultado), codigo

@categoria_bp.route('/<int:id>', methods=['GET'])
def buscar_categoria(id):
    resultado, codigo = servicio.buscar_categoria(id)
    return jsonify(resultado), codigo

@categoria_bp.route('/<int:id>', methods=['PUT'])
def actualizar_categoria(id):
    data = request.get_json()
    resultado, codigo = servicio.actualizar_categoria(id, data)
    return jsonify(resultado), codigo

@categoria_bp.route('/<int:id>', methods=['DELETE'])
def eliminar_categoria(id):
    resultado, codigo = servicio.eliminar_categoria(id)
    return jsonify(resultado), codigo