from flask import Blueprint, render_template, jsonify
from model import PortfolioModel

# Membuat blueprint untuk mengatur rute halaman utama portofolio
utama_bp = Blueprint('utama', __name__)

@utama_bp.route('/')
def index():
    try:
        # Mengambil semua data dari database lewat model
        profile = PortfolioModel.get_profile()
        experiences = PortfolioModel.get_experiences()
        projects = PortfolioModel.get_projects()
        skills = PortfolioModel.get_skills()
        
        # Sesuai struktur asdos, kita arahkan ke template atau kita handle render-nya nanti
        # Untuk sementara kita pastikan fungsi ini siap melempar data ke frontend
        return f"<h1>Halaman Utama Portofolio</h1><p>Data Profile: {profile}</p>"
    except Exception as e:
        return f"Terjadi kesalahan: {str(e)}", 500