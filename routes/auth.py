from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.db import db
from models.user import User
from flask_login import login_user, logout_user, current_user

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

@auth_bp.route("/register", methods=["POST"])
def register():
    username = request.form.get("username").strip()
    password = request.form.get("password").strip()
    password2 = request.form.get("password2").strip()

    if not username or not password:
        flash("Completa usuario y contraseña.", "error")
        return redirect(url_for("calc.index"))

    if password != password2:
        flash("Las contraseñas no coinciden.", "error")
        return redirect(url_for("calc.index"))

    existing = User.query.filter_by(username=username).first()
    if existing:
        flash("El usuario ya existe.", "error")
        return redirect(url_for("calc.index"))

    user = User(username=username)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    flash("Registro exitoso. Ahora inicia sesión.", "success")
    return redirect(url_for("calc.index"))

@auth_bp.route("/login", methods=["POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("calc.index"))

    username = request.form.get("username").strip()
    password = request.form.get("password").strip()

    user = User.query.filter_by(username=username).first()
    if user and user.check_password(password):
        login_user(user)
        flash(f"Bienvenido, {user.username}!", "success")
        return redirect(url_for("calc.index"))
    flash("Usuario o contraseña incorrectos.", "error")
    return redirect(url_for("calc.index"))

@auth_bp.route("/logout")
def logout():
    logout_user()
    flash("Sesión cerrada.", "info")
    return redirect(url_for("calc.index"))
