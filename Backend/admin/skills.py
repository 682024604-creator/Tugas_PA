from flask import Blueprint, render_template, redirect, url_for, session, request, flash
from model import PortfolioModel

skills_bp = Blueprint('skills_backend', __name__)

@skills_bp.route('/admin/skills', methods=['GET', 'POST'])
def skills():
    if not session.get('logged_in'):
        return redirect(url_for('login_backend.login'))
        
    if request.method == 'POST':
        # Tempat untuk tambah/edit keahlian kamu nanti
        flash('Fitur simpan skill siap!', 'success')

    skills = PortfolioModel.get_skills()
    return render_template('admin/skills.html', skills=skills)