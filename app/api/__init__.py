# app/api/__init__.py
from flask import Blueprint, jsonify
from flask import request, jsonify, abort

from ..helpers.helper import date_to_unix_ms
from ..models import Author
from ..models.base import db
from .utils import model_to_dict, paginate_query

api_bp = Blueprint("api", __name__, url_prefix="/api")


@api_bp.get("/health")
def health():
    """Health check endpoint
    ---
    tags:
      - Health
    responses:
      200:
        description: OK
        schema:
          type: object
          properties:
            status:
              type: string
              example: ok
    """
    return jsonify({"status": "ok"})


# IMPORTANT: importing modules registers their routes on api_bp
from . import authors  # noqa: F401


