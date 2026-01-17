from infrastructure.sqlite_db.conek import get_db_connection

class KHSRepositorySQLite:

    def insert(self, khs):
        conn = get_db_connection()
        conn.execute("""
            INSERT OR REPLACE INTO khs
            (nim, nama, matakuliah, uts, uas, praktek, latihan, nilai_akhir)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            khs.nim,
            khs.nama,
            khs.matakuliah,
            khs.uts,
            khs.uas,
            khs.praktek,
            khs.latihan,
            khs.nilai_akhir
        ))
        conn.commit()
        conn.close()

    def get_by_nim(self, nim):
        conn = get_db_connection()
        data = conn.execute(
            "SELECT * FROM khs WHERE nim = ?",
            (nim,)
        ).fetchall()
        conn.close()
        return data

    def get_by_nim_mk(self, nim, matakuliah):
        conn = get_db_connection()
        data = conn.execute(
            "SELECT * FROM khs WHERE nim=? AND matakuliah=?",
            (nim, matakuliah)
        ).fetchone()
        conn.close()
        return data

    def update(self, khs):
        conn = get_db_connection()
        conn.execute("""
            UPDATE khs SET
              uts=?, uas=?, praktek=?, latihan=?, nilai_akhir=?
            WHERE nim=? AND matakuliah=?
        """, (
            khs.uts,
            khs.uas,
            khs.praktek,
            khs.latihan,
            khs.nilai_akhir,
            khs.nim,
            khs.matakuliah
        ))
        conn.commit()
        conn.close()

    def delete(self, nim, matakuliah):
        conn = get_db_connection()
        conn.execute(
            "DELETE FROM khs WHERE nim=? AND matakuliah=?",
            (nim, matakuliah)
        )
        conn.commit()
        conn.close()
