from flask import Blueprint, render_template, redirect, url_for, session, request, flash
from model import PortfolioModel

experience_bp = Blueprint('experience_backend', __name__)

@experience_bp.route('/admin/experience', methods=['GET', 'POST'])
def experience():
    if not session.get('logged_in'):
        return redirect(url_for('login_backend.login'))
        
    if request.method == 'POST':
        # Tempat untuk tambah/edit data pengalaman kamu nanti
        flash('Fitur simpan pengalaman siap!', 'success')

    experiences = PortfolioModel.get_experiences()
    return render_template('admin/experience.html', experiences=experiences)