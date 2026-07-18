// Inisialisasi Modal Bootstrap
const crudModal = new bootstrap.Modal(document.getElementById('modalEditCrud'));
const formModal = document.getElementById('form-modal-crud');
let currentType = '';

// 1. FUNGSI UNTUK MEMBUKA MODAL DAN FETCH DATA SPESIFIK
function bukaModalEdit(type, id) {
    currentType = type;
    const bodyContainer = document.getElementById('modalBodyDynamic');
    bodyContainer.innerHTML = '<p class="text-center">Memuat data...</p>';
    crudModal.show();

    if (type === 'skill') {
        document.getElementById('modalTitle').innerText = 'Edit Kompetensi Keahlian';
        fetch(`/admin/get-skill/${id}`)
            .then(res => res.json())
            .then(data => {
                bodyContainer.innerHTML = `
                    <input type="hidden" name="skill_id" value="${data.id}">
                    <div class="mb-3"><label class="form-label">Nama Skill</label><input type="text" class="form-control" name="title" value="${data.title}"></div>
                    <div class="mb-3"><label class="form-label">Deskripsi</label><textarea class="form-control" name="desc" rows="3">${data.desc}</textarea></div>`;
            });
    } else if (type === 'pengalaman') {
        document.getElementById('modalTitle').innerText = 'Edit Rekam Pengalaman';
        fetch(`/admin/get-pengalaman/${id}`)
            .then(res => res.json())
            .then(data => {
                bodyContainer.innerHTML = `
                    <input type="hidden" name="exp_id" value="${data.id}">
                    <div class="mb-3"><label class="form-label">Rentang Tahun</label><input type="text" class="form-control" name="tahun" value="${data.tahun}"></div>
                    <div class="mb-3"><label class="form-label">Judul Aktivitas</label><input type="text" class="form-control" name="judul" value="${data.judul}"></div>
                    <div class="mb-3"><label class="form-label">Kategori / Tipe</label><input type="text" class="form-control" name="tipe" value="${data.tipe}"></div>`;
            });
    }
}

// 2. SUBMIT DATA MODAL FORM KE BACKEND VIA FETCH
formModal.addEventListener('submit', function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    let targetUrl = currentType === 'skill' ? '/admin/update-skill' : '/admin/update-pengalaman';

    fetch(targetUrl, { method: 'POST', body: formData })
        .then(res => res.json())
        .then(data => {
            if (data.status === 'success') {
                alert(data.message);
                crudModal.hide();
                // Opsional: Perbarui element teks DOM secara langsung di sini tanpa reload halaman
            }
        });
});

// 3. SUBMIT DATA KHUSUS FORM TAB UBAH PROFIL
document.getElementById('form-ubah-profil') ? .addEventListener('submit', function(e) {
    e.preventDefault();
    fetch('/admin/update-profil', { method: 'POST', body: new FormData(this) })
        .then(res => res.json())
        .then(data => { if (data.status === 'success') alert(data.message); });
});