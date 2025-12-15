# frontend/app/routes.py
from flask import Blueprint, render_template

# Define a Blueprint for organizing routes
bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    """
    Renders the main chat interface page.
    """
    return render_template('index.html')

# If you needed an "About" page, you would add another route here:
# @bp.route('/about')
# def about():
#     return render_template('about.html')