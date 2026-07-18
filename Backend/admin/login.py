from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from config import Config

# Mempertahankan nama blueprint dan folder template sesuai kodemu
login_bp = Blueprint('admin_login', __name__, template_folder='Frontend')

@login_bp.route('/login', methods=['GET', 'POST'])
def login():
    # Jika sudah login, langsung lempar ke dashboard
    if session.get('logged_in'):
        return redirect(url_for('admin_dashboard.dashboard'))

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        try:
            # VALIDASI: Langsung mencocokkan input form dengan data dari file .env
            if username == Config.ADMIN_USERNAME and password == Config.ADMIN_PASSWORD:
                session['logged_in'] = True
                session['user_id'] = 1  # Hardcode ID dummy karena tidak lewat database
                session['username'] = username
                session['role'] = 'admin'  # Set default role sebagai admin
                
                flash('Login Berhasil!', 'success')
                return redirect(url_for('admin_dashboard.dashboard'))
            else:
                flash('Username atau Password salah!', 'danger')
                
        except Exception as e:
            flash(f'Error Aplikasi: {e}', 'danger')
            
    # Diarahkan lengkap ke Frontend/admin/login.html sesuai kodemu
    return render_template('Frontend/admin/login.html')

@login_bp.route('/logout')
def logout():
    session.clear()
    flash('Anda telah logout.', 'info')
    return redirect(url_for('admin_login.login'))