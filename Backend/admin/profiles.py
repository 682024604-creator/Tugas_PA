from flask import Blueprint, render_template, redirect, url_for, session, request, flash
from model import PortfolioModel

profiles_bp = Blueprint('profiles_backend', __name__)

@profiles_bp.route('/admin/profiles', methods=['GET', 'POST'])
def profiles():
    if not session.get('logged_in'):
        return redirect(url_for('login_backend.login'))
        
    if request.method == 'POST':
        # Bagian ini dikosongkan dulu, nanti dipakai pas input data asli kamu bro!
        flash('Fitur simpan profil siap!', 'success')
        
    profile = PortfolioModel.get_profile()
    return render_template('admin/profiles.html', profile=profile)