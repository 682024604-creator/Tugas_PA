from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from config import Config
from model import get_db_connection

app = Flask(__name__, 
            template_folder='.', 
            static_folder='Frontend')

app.config.from_object(Config)

# Import Blueprint Admin lu yang sudah ada
from Backend.admin.login import login_bp
from Backend.admin.dashboard import dashboard_bp

app.register_blueprint(login_bp)
app.register_blueprint(dashboard_bp)


# ================= ROUTE UTAMA PORTOFOLIO =================
@app.route('/')
def index():
    conn = get_db_connection()
    skills = []
    experiences = []
    projects = []
    profil = None
    
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM profil LIMIT 1")
            profil = cursor.fetchone()

            cursor.execute("SELECT * FROM skills")
            skills = cursor.fetchall()
            
            cursor.execute("SELECT * FROM experiences ORDER BY id DESC")
            experiences = cursor.fetchall()
            
            cursor.execute("SELECT * FROM projects ORDER BY id DESC")
            projects = cursor.fetchall()
    except Exception as e:
        print(f"Gagal mengambil data portofolio: {e}")
    finally:
        conn.close()
        
    return render_template('index.html', profil=profil, skills=skills, experiences=experiences, projects=projects)


# ================= CRUD ADMIN: UBAH PROFIL =================
@app.route('/admin/update-profil', methods=['POST'])
def update_profil():
    nama = request.form.get('nama')
    jabatan = request.form.get('jabatan')
    email = request.form.get('email')
    telepon = request.form.get('telepon')
    lokasi = request.form.get('lokasi')
    bio = request.form.get('bio')

    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                UPDATE profil 
                SET nama=%s, jabatan=%s, email=%s, telepon=%s, lokasi=%s, bio=%s 
                WHERE id=1
            """, (nama, jabatan, email, telepon, lokasi, bio))
            conn.commit()
        return jsonify({"status": "success", "message": "Profil berhasil diperbarui!"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
    finally:
        conn.close()


# ================= CRUD ADMIN: KELOLA SKILLS =================
@app.route('/admin/get-skill/<int:id>', methods=['GET'])
def get_skill(id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM skills WHERE id=%s", (id,))
            skill = cursor.fetchone()
        if skill:
            return jsonify({
                "id": skill['id'], 
                "nama_skill": skill['nama_skill'], 
                "deskripsi": skill['deskripsi']
            })
        return jsonify({"status": "error", "message": "Data skill tidak ditemukan"}), 404
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
    finally:
        conn.close()

@app.route('/admin/add-skill', methods=['POST'])
def add_skill():
    nama_skill = request.form.get('nama_skill')
    deskripsi = request.form.get('deskripsi')

    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                INSERT INTO skills (nama_skill, deskripsi) 
                VALUES (%s, %s)
            """, (nama_skill, deskripsi))
            conn.commit()
        return jsonify({"status": "success", "message": "Skill baru berhasil ditambahkan!"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
    finally:
        conn.close()

@app.route('/admin/update-skill', methods=['POST'])
def update_skill():
    skill_id = request.form.get('skill_id')
    nama_skill = request.form.get('nama_skill')
    deskripsi = request.form.get('deskripsi')

    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                UPDATE skills 
                SET nama_skill=%s, deskripsi=%s 
                WHERE id=%s
            """, (nama_skill, deskripsi, skill_id))
            conn.commit()
        return jsonify({"status": "success", "message": "Skill berhasil diperbarui!"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
    finally:
        conn.close()


# ================= CRUD ADMIN: PENGALAMAN =================
@app.route('/admin/get-pengalaman/<int:id>', methods=['GET'])
def get_pengalaman(id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM experiences WHERE id=%s", (id,))
            exp = cursor.fetchone()
        if exp:
            return jsonify({
                "id": exp['id'], 
                "tahun": exp['tahun'], 
                "judul": exp['judul'], 
                "tipe": exp['tipe']
            })
        return jsonify({"status": "error", "message": "Data pengalaman tidak ditemukan"}), 404
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
    finally:
        conn.close()

@app.route('/admin/add-pengalaman', methods=['POST'])
def add_pengalaman():
    judul = request.form.get('judul')
    tipe = request.form.get('tipe')
    tahun = request.form.get('tahun')

    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                INSERT INTO experiences (tahun, judul, tipe) 
                VALUES (%s, %s, %s)
            """, (tahun, judul, tipe))
            conn.commit()
        return jsonify({"status": "success", "message": "Pengalaman baru berhasil ditambahkan!"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
    finally:
        conn.close()

@app.route('/admin/update-pengalaman', methods=['POST'])
def update_pengalaman():
    judul = request.form.get('judul')
    tipe = request.form.get('tipe')
    tahun = request.form.get('tahun')
    exp_id = request.form.get('exp_id')

    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                UPDATE experiences
                SET tahun=%s, judul=%s, tipe=%s
                WHERE id=%s
            """, (tahun, judul, tipe, exp_id))
            conn.commit()
        return jsonify({"status": "success", "message": "Pengalaman berhasil diperbarui!"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
    finally:
        conn.close()


# ================= CRUD ADMIN: KELOLA PROJECT =================
@app.route('/admin/get-project/<int:id>', methods=['GET'])
def get_project(id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM projects WHERE id=%s", (id,))
            project = cursor.fetchone()
        if project:
            return jsonify({
                "id": project['id'], 
                "nama_project": project['nama_project'], 
                "tags": project['tags']
            })
        return jsonify({"status": "error", "message": "Data project tidak ditemukan"}), 404
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
    finally:
        conn.close()

@app.route('/admin/add-project', methods=['POST'])
def add_project():
    nama_project = request.form.get('nama_project')
    tags = request.form.get('tags')

    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                INSERT INTO projects (nama_project, tags) 
                VALUES (%s, %s)
            """, (nama_project, tags))
            conn.commit()
        return jsonify({"status": "success", "message": "Project baru berhasil ditambahkan!"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
    finally:
        conn.close()

@app.route('/admin/update-project', methods=['POST'])
def update_project():
    project_id = request.form.get('project_id')
    nama_project = request.form.get('nama_project')
    tags = request.form.get('tags')

    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                UPDATE projects 
                SET nama_project=%s, tags=%s 
                WHERE id=%s
            """, (nama_project, tags, project_id))
            conn.commit()
        return jsonify({"status": "success", "message": "Project berhasil diperbarui!"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
    finally:
        conn.close()


if __name__ == '__main__':
    app.run(debug=True, port=5000)