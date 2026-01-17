from flask import Flask, render_template
from flask_app.routes.dosen_routes import dosen_bp
from flask_app.routes.mahasiswa_routes import mahasiswa_bp

app = Flask(__name__)
app.secret_key = "khs-secret"

@app.route("/")
def home():
    return """
    <h2>Selamat Datang di Sistem KHS</h2>
    <ul>
      <li><a href='/dosen/input'>Input Nilai Dosen</a></li>
      <li><a href='/mahasiswa/khs/123456'>Lihat KHS Mahasiswa</a></li>
    </ul>
    """

app.register_blueprint(dosen_bp)
app.register_blueprint(mahasiswa_bp)
