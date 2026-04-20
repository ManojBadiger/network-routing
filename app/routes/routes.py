from flask import Blueprint, request, jsonify
from ..models import db, Node, Edge, RouteHistory
from ..services.graph_service import shortest_path
import json

route_bp = Blueprint('routes', __name__)

@route_bp.route('/routes/shortest', methods=['POST'])
def shortest_route():
    data = request.get_json()
    source = data.get('source')
    destination = data.get('destination')

    if not source or not destination:
        return jsonify({"error": "Invalid input"}), 400

    nodes = Node.query.all()
    edges = Edge.query.all()

    graph = {node.name: [] for node in nodes}

    for edge in edges:
        src = Node.query.get(edge.source_id)
        dst = Node.query.get(edge.destination_id)
        graph[src.name].append((dst.name, edge.latency))

    cost, path = shortest_path(graph, source, destination)

    if cost is None:
        return jsonify({"error": f"No path exists between {source} and {destination}"}), 404

    history = RouteHistory(
        source=source,
        destination=destination,
        total_latency=cost,
        path=json.dumps(path)
    )
    db.session.add(history)
    db.session.commit()

    return jsonify({
        "total_latency": cost,
        "path": path
    })

@route_bp.route('/routes/history', methods=['GET'])
def history():
    source = request.args.get('source')
    destination = request.args.get('destination')
    limit = request.args.get('limit', type=int)

    query = RouteHistory.query

    if source:
        query = query.filter_by(source=source)
    if destination:
        query = query.filter_by(destination=destination)

    query = query.order_by(RouteHistory.created_at.desc())

    if limit:
        query = query.limit(limit)

    results = query.all()

    output = []
    for r in results:
        output.append({
            "id": r.id,
            "source": r.source,
            "destination": r.destination,
            "total_latency": r.total_latency,
            "path": json.loads(r.path),
            "created_at": r.created_at.isoformat()
        })

    return jsonify(output)
