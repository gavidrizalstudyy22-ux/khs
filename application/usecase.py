from domain.entities.entities import KHS

class KHSUseCase:
    def __init__(self, repository):
        self.repository = repository

    def simpan_nilai(self, nim, nama, matakuliah, uts, uas, praktek, latihan):
        khs = KHS(nim, nama, matakuliah, uts, uas, praktek, latihan)
        self.repository.insert(khs)
        return khs

    def update_nilai(self, nim, matakuliah, uts, uas, praktek, latihan):
        khs = KHS(nim, "", matakuliah, uts, uas, praktek, latihan)
        self.repository.update(khs)

    def hapus_nilai(self, nim, matakuliah):
        self.repository.delete(nim, matakuliah)
