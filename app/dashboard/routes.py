from flask import Blueprint, render_template
from flask_login import login_required

from app.auth.forms import LogoutForm


dashboard_bp = Blueprint("dashboard", __name__, url_prefix="/dashboard")


@dashboard_bp.get("")
@dashboard_bp.get("/")
@login_required
def index():
    return render_template("dashboard/index.html", logout_form=LogoutForm())
