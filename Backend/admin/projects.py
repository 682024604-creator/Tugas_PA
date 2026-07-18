from flask import Blueprint, render_template, redirect, url_for, session, request, flash
from model import PortfolioModel

projects_bp = Blueprint('projects_backend', __name__)

@projects_bp.route('/admin/projects', methods=['GET', 'POST'])
def projects():
    if not session.get('logged_in'):
        return redirect(url_for('login_backend.login'))
        
    if request.method == 'POST':
        # Tempat untuk nambah project baru kamu nanti
        flash('Fitur simpan project siap!', 'success')

    projects = PortfolioModel.get_projects()
    return render_template('admin/projects.html', projects=projects)