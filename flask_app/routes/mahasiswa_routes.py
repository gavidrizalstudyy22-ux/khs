from flask import Blueprint, render_template
from infrastructure.sqlite_db.repositories.khs_repository_sqlite import KHSRepositorySQLite

mahasiswa_bp = Blueprint("mahasiswa", __name__, url_prefix="/mahasiswa")
repo = KHSRepositorySQLite()

@mahasiswa_bp.route("/khs/<nim>")
def lihat_khs(nim):
    data = repo.get_by_nim(nim)   # ✅ SUDAH BENAR
    return render_template("mahasiswa/khs.html", khs=data)
