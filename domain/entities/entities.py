class KHS:
    def __init__(self, nim, nama, matakuliah, uts, uas, praktek, latihan):
        self.nim = nim
        self.nama = nama
        self.matakuliah = matakuliah
        self.uts = uts
        self.uas = uas
        self.praktek = praktek
        self.latihan = latihan
        self.nilai_akhir = self.hitung_nilai()

    def hitung_nilai(self):
        return round(
            (self.uts * 0.25) +
            (self.uas * 0.35) +
            (self.praktek * 0.2) +
            (self.latihan * 0.2), 2
        )

