from flask import Blueprint, request, jsonify
from ..models import db, Node, Edge

edge_bp = Blueprint('edges', __name__)

@edge_bp.route('/edges', methods=['POST'])
def add_edge():
    data = request.get_json()

    source_name = data.get('source')
    dest_name = data.get('destination')
    latency = data.get('latency')

    if not source_name or not dest_name or latency is None:
        return jsonify({"error": "Invalid input"}), 400

    if latency <= 0:
        return jsonify({"error": "Latency must be positive"}), 400

    source = Node.query.filter_by(name=source_name).first()
    dest = Node.query.filter_by(name=dest_name).first()

    if not source or not dest:
        return jsonify({"error": "Node not found"}), 400

    existing = Edge.query.filter_by(
        source_id=source.id,
        destination_id=dest.id
    ).first()

    if existing:
        return jsonify({"error": "Duplicate edge"}), 400

    edge = Edge(source_id=source.id, destination_id=dest.id, latency=latency)
    db.session.add(edge)
    db.session.commit()

    return jsonify({
        "id": edge.id,
        "source": source.name,
        "destination": dest.name,
        "latency": edge.latency
    }), 201
