from model import Alumni, Lowongan


class ManajemenData:
    def __init__(self):
        self.data_alumni = {}
        self.data_lowongan = {}

    # ================= ALUMNI =================

    def tambah_alumni(self, nim, nama, tahun_lulus, status):
        nim = nim.strip()
        nama = nama.strip()
        status = status.strip()
        tahun_lulus = str(tahun_lulus).strip()

        if not all([nim, nama, tahun_lulus, status]):
            return False, "Semua field harus diisi."

        if nim in self.data_alumni:
            return False, "NIM sudah terdaftar."

        if not self._tahun_valid(tahun_lulus):
            return False, "Tahun lulus harus 4 digit angka."

        self.data_alumni[nim] = Alumni(
            nim, nama, int(tahun_lulus), status
        )

        return True, "Data alumni berhasil ditambahkan."

    def tampilkan_alumni(self):
        return list(self.data_alumni.values())

    def cari_alumni(self, kata_kunci):
        kata = kata_kunci.strip().lower()

        if not kata:
            return []

        return [
            alumni
            for alumni in self.data_alumni.values()
            if kata in alumni.nim.lower()
            or kata in alumni.nama.lower()
        ]

    def ubah_alumni(self, nim, nama=None, tahun_lulus=None, status=None):
        nim = nim.strip()
        alumni = self.data_alumni.get(nim)

        if alumni is None:
            return False, "Alumni tidak ditemukan."

        nama = (nama or "").strip()
        tahun_lulus = str(tahun_lulus or "").strip()
        status = (status or "").strip()

        if tahun_lulus and not self._tahun_valid(tahun_lulus):
            return False, "Tahun lulus harus 4 digit angka."

        if nama:
            alumni.nama = nama

        if tahun_lulus:
            alumni.tahun_lulus = int(tahun_lulus)

        if status:
            alumni.status = status

        return True, "Data alumni berhasil diperbarui."

    def hapus_alumni(self, nim):
        nim = nim.strip()

        if nim not in self.data_alumni:
            return False, "NIM tidak ditemukan."

        del self.data_alumni[nim]

        return True, "Data alumni berhasil dihapus."

    # ================= LOWONGAN =================

    def tambah_lowongan(self, kode, posisi, perusahaan, lokasi, deskripsi):
        kode = kode.strip().upper()
        posisi = posisi.strip()
        perusahaan = perusahaan.strip()
        lokasi = lokasi.strip()
        deskripsi = deskripsi.strip()

        if not all([kode, posisi, perusahaan, lokasi, deskripsi]):
            return False, "Semua data lowongan harus diisi."

        if kode in self.data_lowongan:
            return False, "Kode lowongan sudah terdaftar."

        self.data_lowongan[kode] = Lowongan(
            kode, posisi, perusahaan, lokasi, deskripsi
        )

        return True, "Data lowongan berhasil ditambahkan."

    def tampilkan_lowongan(self):
        return list(self.data_lowongan.values())

    def cari_lowongan(self, kata_kunci):
        kata = kata_kunci.strip().lower()

        if not kata:
            return []

        return [
            lowongan
            for lowongan in self.data_lowongan.values()
            if kata in lowongan.kode.lower()
            or kata in lowongan.posisi.lower()
            or kata in lowongan.perusahaan.lower()
            or kata in lowongan.lokasi.lower()
            or kata in lowongan.deskripsi.lower()
        ]

    # ================= VALIDASI =================

    @staticmethod
    def _tahun_valid(tahun):
        return tahun.isdigit() and len(tahun) == 4