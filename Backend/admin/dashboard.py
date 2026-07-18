from flask import Blueprint, render_template, session, redirect, url_for

# Disamakan variabelnya menjadi dashboard_bp agar app.py tidak error
dashboard_bp = Blueprint('admin_dashboard', __name__, template_folder='Frontend')

@dashboard_bp.route('/dashboard')
def dashboard():
    if not session.get('logged_in'):
        return redirect(url_for('admin_login.login'))
    
    return render_template('Frontend/admin/dashboard.html')

@dashboard_bp.route('/dashboard/profile')
def profile():
    if not session.get('logged_in'):
        return redirect(url_for('admin_login.login'))
    return "<h3>Halaman Ubah Profil (Sedang dalam pengembangan)</h3>"

@dashboard_bp.route('/dashboard/skills')
def skills():
    if not session.get('logged_in'):
        return redirect(url_for('admin_login.login'))
    
    # Data dummy untuk simulasi tampilan sebelum kamu koneksikan ke database lagi
    skills_data = [
        {
            "icon": "fa-brands fa-html5", 
            "title": "HTML & CSS", 
            "desc": "Menyusun struktur dasar dan desain tampilan website yang rapi dan responsif.",
            "color": "#e34c26"
        },
        {
            "icon": "fa-brands fa-js", 
            "title": "JavaScript", 
            "desc": "Membuat website menjadi interaktif dengan logika dinamis dan manipulasi DOM.",
            "color": "#f7df1e"
        },
        {
            "icon": "fa-brands fa-python", 
            "title": "Python", 
            "desc": "Logika pemrograman dan fungsionalitas sistem untuk kebutuhan backend aplikasi.",
            "color": "#3776ab"
        },
        {
            "icon": "fa-solid fa-code", 
            "title": "Web Development", 
            "desc": "Integrasi keseluruhan komponen untuk membangun website yang fungsional dan lengkap.",
            "color": "#007acc"
        }
    ]
    
    return render_template('Frontend/admin/skills.html', skills=skills_data)

@dashboard_bp.route('/dashboard/experience')
def experience():
    if not session.get('logged_in'):
        return redirect(url_for('admin_login.login'))
    return "<h3>Halaman Kelola Pengalaman (Sedang dalam pengembangan)</h3>"

@dashboard_bp.route('/dashboard/projects')
def projects():
    if not session.get('logged_in'):
        return redirect(url_for('admin_login.login'))
    return "<h3>Halaman Kelola Project (Sedang dalam pengembangan)</h3>"