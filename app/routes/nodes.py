from flask import Blueprint, request, jsonify
from ..models import db, Node

node_bp = Blueprint('nodes', __name__)

@node_bp.route('/nodes', methods=['POST'])
def add_node():
    data = request.get_json()
    name = data.get('name')

    if not name:
        return jsonify({"error": "Name required"}), 400

    if Node.query.filter_by(name=name).first():
        return jsonify({"error": "Duplicate node"}), 400

    node = Node(name=name)
    db.session.add(node)
    db.session.commit()

    return jsonify({"id": node.id, "name": node.name}), 201
