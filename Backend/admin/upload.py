import os
from flask import Blueprint, request, jsonify, current_app
from werkzeug.utils import secure_filename

upload_bp = Blueprint('upload_backend', __name__)

# Ekstensi file yang diperbolehkan (gambar saja)
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@upload_bp.route('/admin/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'Tidak ada file yang dipilih'}), 400
        
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'Nama file kosong'}), 400
        
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        # Menentukan folder penyimpanan di Frontend/assets/upload/ (bisa disesuaikan nanti)
        upload_folder = os.path.join(current_app.root_path, 'Frontend', 'assets', 'upload')
        os.makedirs(upload_folder, exist_ok=True)
        
        file.save(os.path.join(upload_folder, filename))
        return jsonify({'success': True, 'filepath': f'/assets/upload/{filename}'}), 200
        
    return jsonify({'error': 'Format file tidak diizinkan'}), 400