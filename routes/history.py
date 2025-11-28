from flask import Blueprint, render_template
from flask_login import login_required, current_user
from models.history import History

history_bp = Blueprint("history", __name__, url_prefix="/")

@history_bp.route("/historial")
@login_required
def historial():
    data = History.query.filter_by(user_id=current_user.id).order_by(History.fecha.desc()).all()
    return render_template("history.html", historial=data)
