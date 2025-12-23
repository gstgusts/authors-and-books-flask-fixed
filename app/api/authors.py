from flask import request, jsonify
from . import api_bp, paginate_query, model_to_dict  # reuse the existing /api blueprint

from app.models import Author  # adjust import to your project


@api_bp.get("/authors")
def list_authors():
    """List authors
    ---
    tags:
      - Authors
    parameters:
      - name: page
        in: query
        type: integer
        required: false
        default: 1
      - name: per_page
        in: query
        type: integer
        required: false
        default: 20
      - name: q
        in: query
        type: string
        required: false
        description: Search by author name (contains)
    responses:
      200:
        description: A paginated list of authors
        schema:
          type: object
          properties:
            data:
              type: array
              items:
                type: object
            meta:
              type: object
    """
    page = int(request.args.get("page", 1))
    per_page = int(request.args.get("per_page", 20))

    query = Author.query
    q = request.args.get("q")
    if q:
        query = query.filter(Author.name.ilike(f"%{q}%"))

    items, meta = paginate_query(query, page, per_page)
    return jsonify({"data": [model_to_dict(a) for a in items], "meta": meta})


@api_bp.post("/authors")
def create_author():
    """Create author
    ---
    tags:
      - Authors
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required: [name]
          properties:
            name:
              type: string
              example: "J. K. Rowling"
    responses:
      201:
        description: Created
      400:
        description: Validation error
    """
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    if not name:
        return jsonify({"error": "name is required"}), 400

    author = Author(name=name)
    # if you use db.session:
    from app import db
    db.session.add(author)
    db.session.commit()

    return jsonify(model_to_dict(author)), 201
