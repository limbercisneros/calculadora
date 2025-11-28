from flask import Blueprint, render_template, request, jsonify
from flask_login import current_user
from models.db import db
from models.history import History

calc_bp = Blueprint("calc", __name__)

@calc_bp.route("/")
def index():
    return render_template("index.html")

@calc_bp.route("/operar", methods=["POST"])
def operar():
    expresion = request.form.get("expresion", "")
    # Seguridad: permitimos solo caracteres seguros básicos
    allowed_chars = "0123456789+-*/(). %"
    if any(ch not in allowed_chars for ch in expresion):
        return "Error"

    try:
        # Evaluación controlada: usar eval con precaución; aquí es básico
        resultado = str(eval(expresion, {"__builtins__": None}, {}))
    except Exception:
        return "Error"

    # Guardar historial si hay usuario logueado
    if current_user.is_authenticated:
        h = History(user_id=current_user.id, operacion=expresion, resultado=resultado)
        db.session.add(h)
        db.session.commit()

    return resultado
