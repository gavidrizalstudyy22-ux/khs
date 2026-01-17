from flask import Blueprint, render_template, request, redirect, url_for
from application.usecase import KHSUseCase
from infrastructure.sqlite_db.repositories.khs_repository_sqlite import KHSRepositorySQLite

dosen_bp = Blueprint("dosen", __name__, url_prefix="/dosen")

repo = KHSRepositorySQLite()
usecase = KHSUseCase(repo)

@dosen_bp.route("/input", methods=["GET", "POST"])
def input_nilai():
    if request.method == "POST":
        usecase.simpan_nilai(
            request.form["nim"],
            request.form["nama"],
            request.form["matakuliah"],
            int(request.form["uts"]),
            int(request.form["uas"]),
            int(request.form["praktek"]),
            int(request.form["latihan"])
        )
        return redirect("/dosen/input")

    return render_template("dosen/input_nilai.html")


@dosen_bp.route("/edit/<nim>/<matakuliah>", methods=["GET", "POST"])
def edit_nilai(nim, matakuliah):
    data = repo.get_by_nim_mk(nim, matakuliah)

    if request.method == "POST":
        usecase.update_nilai(
            nim,
            matakuliah,
            int(request.form["uts"]),
            int(request.form["uas"]),
            int(request.form["praktek"]),
            int(request.form["latihan"])
        )
        return redirect(url_for("mahasiswa.lihat_khs", nim=nim))

    return render_template("dosen/edit_nilai.html", k=data)


@dosen_bp.route("/hapus/<nim>/<matakuliah>")
def hapus_nilai(nim, matakuliah):
    usecase.hapus_nilai(nim, matakuliah)
    return redirect(url_for("mahasiswa.lihat_khs", nim=nim))
