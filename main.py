# ===========================================================
# DEFINISI DAN SPESIFIKASI TYPE BENTUKAN
# ===========================================================

# DEFINISI DAN SPESIFIKASI TYPE BENTUKAN BANTUAN
"""type Cred = <usn: string, pw: string>
   {<usn, pw> adalah kredensial yang terdiri dari username usn dan password pw}"""
type Cred = tuple[str, str]

"""type Coupon = <nama: string, jenis_paket: string, durasi: integer [1, 12], kadaluwarsa: integer [1, 12]>
   {<nama, jenis_paket, durasi, kadaluwarsa> adalah kupon yang berlaku untuk jenis paket dan durasi tertentu (dalam bulan), serta kadaluwarsa kupon (dalam bulan)}"""
type Coupon = tuple[str, str, int, int]

"""type UsageHistory = <input: string, output: string, kuota_terpakai: real>
   {<input, output, kuota_terpakai> adalah catatan penggunaan pada satu percakapan}"""
type UsageHistory = tuple[str, str, float]

# DEFINISI DAN SPESIFIKASI TYPE BENTUKAN AKUN
"""type Account = <Cred: Cred, Bal: real, Type: string, Qta: integer, Cop: list[Coupon],
                  Hst: list[UsageHistory], Sdp: integer, Fs: integer, Tk: integer,
                  Sjp: integer, Ps: integer>
   {Account berisi kredensial, saldo, tipe akun, kuota, daftar kupon, riwayat penggunaan,
    sisa durasi paket, free streak, total kupon, sisa jam periode, dan period streak}"""
type Account = tuple[
    Cred,
    float,
    str,
    int,
    list[Coupon],
    list[UsageHistory],
    int,
    int,
    int,
    int,
    int,
]

"""type Database = list[Account]
   {Database adalah list yang setiap elemennya merupakan satu Account}"""
type Database = list[Account]


# ===========================================================
# DEFINISI DAN SPESIFIKASI SELEKTOR
# ===========================================================

# DEFINISI DAN SPESIFIKASI SELEKTOR CRED
def getUsername(cred: Cred) -> str:
    """getUsername(cred) memberikan username usn dari Cred <usn, pw>"""
    return cred[0]

def getPassword(cred: Cred) -> str:
    """getPassword(cred) memberikan password pw dari Cred <usn, pw>"""
    return cred[1]

# DEFINISI DAN SPESIFIKASI SELEKTOR COUPON
def getNamaKupon(coupon: Coupon) -> str:
    """getNamaKupon(coupon) memberikan nama kupon dari Coupon <nama, jenis_paket, durasi, kadaluwarsa>"""
    return coupon[0]

def getJenisPaket(coupon: Coupon) -> str:
    """getJenisPaket(coupon) memberikan jenis paket kupon dari Coupon <nama, jenis_paket, durasi, kadaluwarsa>"""
    return coupon[1]

def getDurasiPaket(coupon: Coupon) -> int:
    """getDurasiPaket(coupon) memberikan durasi paket kupon dari Coupon <nama, jenis_paket, durasi, kadaluwarsa>"""
    return coupon[2]

def getKadaluwarsa(coupon: Coupon) -> int:
    """getKadaluwarsa(coupon) memberikan masa kadaluwarsa kupon dari Coupon <nama, jenis_paket, durasi, kadaluwarsa>"""
    return coupon[3]

# DEFINISI DAN SPESIFIKASI SELEKTOR USAGE HISTORY
def getInputHistory(history: UsageHistory) -> str:
    """getInput(history) memberikan input dari UsageHistory <input, output, kuota_terpakai>"""
    return history[0]

def getOutputHistory(history: UsageHistory) -> str:
    """getOutput(history) memberikan output dari UsageHistory <input, output, kuota_terpakai>"""
    return history[1]

def getKuotaTerpakaiHistory(history: UsageHistory) -> float:
    """getKuotaTerpakai(history) memberikan kuota_terpakai dari UsageHistory <input, output, kuota_terpakai>"""
    return history[2]


# DEFINISI DAN SPESIFIKASI SELEKTOR AKUN
def getCred(akun: Account) -> Cred:
    """getCred(akun) memberikan kredensial Cred dari Account <Cred, Bal, Type, Qta, Cop, Hst, Ph, Sdp, Fs, Tk, Sjp, Ps>"""
    return akun[0]

def getSaldo(akun: Account) -> float:
    """getSaldo(akun) memberikan saldo Bal dari Account <Cred, Bal, Type, Qta, Cop, Hst, Ph, Sdp, Fs, Tk, Sjp, Ps>"""
    return akun[1]

def getTipeAkun(akun: Account) -> str:
    """getTipeAkun(akun) memberikan tipe akun Type dari Account <Cred, Bal, Type, Qta, Cop, Hst, Ph, Sdp, Fs, Tk, Sjp, Ps>"""
    return akun[2]

def getKuota(akun: Account) -> int:
    """getKuota(akun) memberikan kuota tersedia Qta dari Account <Cred, Bal, Type, Qta, Cop, Hst, Ph, Sdp, Fs, Tk, Sjp, Ps>"""
    return akun[3]

def getKupon(akun: Account) -> list[Coupon]:
    """getKupon(akun) memberikan daftar kupon Cop dari Account <Cred, Bal, Type, Qta, Cop, Hst, Ph, Sdp, Fs, Tk, Sjp, Ps>"""
    return akun[4]

def getRiwayatPenggunaan(akun: Account) -> list[UsageHistory]:
    """getRiwayatPenggunaan(akun) memberikan daftar riwayat penggunaan Hst dari Account <Cred, Bal, Type, Qta, Cop, Hst, Ph, Sdp, Fs, Tk, Sjp, Ps>"""
    return akun[5]

def getSisaDurasi(akun: Account) -> int:
    """getSisaDurasi(akun) memberikan sisa durasi paket Sdp dari Account <Cred, Bal, Type, Qta, Cop, Hst, Sdp, Fs, Tk, Sjp, Ps>"""
    return akun[6]

def getFreeStreak(akun: Account) -> int:
    """getFreeStreak(akun) memberikan free streak Fs dari Account <Cred, Bal, Type, Qta, Cop, Hst, Sdp, Fs, Tk, Sjp, Ps>"""
    return akun[7]

def getTotalKupon(akun: Account) -> int:
    """getTotalKupon(akun) memberikan total kupon Tk dari Account <Cred, Bal, Type, Qta, Cop, Hst, Sdp, Fs, Tk, Sjp, Ps>"""
    return akun[8]

def getSisaJamPeriode(akun: Account) -> int:
    """getSisaJamPeriode(akun) memberikan sisa jam periode penggunaan Sjp dari Account <Cred, Bal, Type, Qta, Cop, Hst, Sdp, Fs, Tk, Sjp, Ps>"""
    return akun[9]

def getPeriodStreak(akun: Account) -> int:
    """getPeriodStreak(akun) memberikan rangkaian periode penggunaan berturut-turut Ps dari Account <Cred, Bal, Type, Qta, Cop, Hst, Sdp, Fs, Tk, Sjp, Ps>"""
    return akun[10]

# ===========================================================
# DEFINISI DAN SPESIFIKASI KONSTRUKTOR
# ===========================================================

# DEFINISI DAN SPESIFIKASI KONSTRUKTOR CRED
def makeCred(username: str, password: str) -> Cred:
    """makeCred(username, password) membentuk Cred <username, password>"""
    return (username, password)

# DEFINISI DAN SPESIFIKASI KONSTRUKTOR COUPON
def makeCoupon(nama: str, jenis_paket: str, durasi: int, kadaluwarsa: int) -> Coupon:
    """makeCoupon(nama, jenis_paket, durasi, kadaluwarsa) membentuk Coupon <nama, jenis_paket, durasi, kadaluwarsa>"""
    return (nama, jenis_paket, durasi, kadaluwarsa)

# DEFINISI DAN SPESIFIKASI KONSTRUKTOR USAGE HISTORY
def makeUsageHistory(input: str, output: str, kuota_terpakai: float) -> UsageHistory:
    """makeUsageHistory(input, output, kuota_terpakai) membentuk UsageHistory <input, output, kuota_terpakai>"""
    return (input, output, kuota_terpakai)

# DEFINISI DAN SPESIFIKASI KONSTRUKTOR AKUN
def makeAccount(
    cred: Cred,
    saldo: float = 0.0,
    tipe_akun: str = "Free",
    kuota: int = 1000,
    kupon: list[Coupon] = [],
    riwayat_penggunaan: list[UsageHistory] = [],
    sisa_durasi_paket: int = 0,
    free_streak: int = 0,
    total_kupon: int = 0,
    sisa_jam_periode: int = 5,
    period_streak: int = 0,
) -> Account:
    """makeAccount(cred, saldo, tipe_akun, kuota, kupon, riwayat_penggunaan, sisa_durasi_paket, free_streak, total_kupon, sisa_jam_periode, period_streak) membentuk Account <Cred, Bal, Type, Qta, Cop, Hst, Sdp, Fs, Tk, Sjp, Ps>."""
    return (
        cred,
        saldo,
        tipe_akun,
        kuota,
        kupon,
        riwayat_penggunaan,
        sisa_durasi_paket,
        free_streak,
        total_kupon,
        sisa_jam_periode,
        period_streak,
    )


# ===========================================================
# DEFINISI DAN SPESIFIKASI FUNGSI PREDIKAT DAN BANTUAN
# ===========================================================
def Konso(e, L: list) -> list:
    """Konso(e, L) menambahkan e sebagai elemen pertama pada L."""
    return [e] + L

def Konsi(L: list, e) -> list:
    """Konsi(L, e) menambahkan e sebagai elemen terakhir pada L."""
    return L + [e]

def FirstElmt(L: list):
    """FirstElmt(L) menghasilkan elemen pertama dari L."""
    return L[0]

def Tail(L: list) -> list:
    """Tail(L) menghasilkan L tanpa elemen pertamanya."""
    return L[1:]

def IsEmpty(L: list) -> bool:
    """IsEmpty(L) bernilai True jika L kosong."""
    return L == []

def ElmtKeN(N: int, L: list):
    """ElmtKeN(N, L) menghasilkan elemen ke-N dari L, dengan N dimulai dari 1."""
    if N == 1:
        return FirstElmt(L)
    else:
        return ElmtKeN(N - 1, Tail(L))

def isUsernameAda(akun: Account, database: Database) -> bool:
    """isUsernameAda(akun, database) mencari username secara rekursif dan mengembalikan True jika sudah ada pada database, atau False jika belum."""
    if IsEmpty(database):
        return False
    elif getUsername(getCred(akun)) == getUsername(getCred(FirstElmt(database))):
        return True
    else:
        return isUsernameAda(akun, Tail(database))
    
def getKuotaPenuh(tipe_akun: str) -> int:
    """getKuotaPenuh(tipe_akun) memberikan kapasitas kuota penuh sesuai tipe akun (100000 untuk Premium, 1000 untuk Free)."""
    if tipe_akun == "Premium":
        return 100000
    else:
        return 1000

def countKuponJenis(daftar_kupon: list[Coupon], jenis: str) -> int:
    """countKuponJenis(daftar_kupon, jenis) menghitung banyaknya kupon dengan jenis_paket tertentu di dalam daftar_kupon secara rekursif."""
    if IsEmpty(daftar_kupon):
        return 0
    elif getJenisPaket(FirstElmt(daftar_kupon)) == jenis:
        return 1 + countKuponJenis(Tail(daftar_kupon), jenis)
    else:
        return countKuponJenis(Tail(daftar_kupon), jenis)

def isAdaKuponJenis(daftar_kupon: list[Coupon], jenis: str) -> bool:
    """isAdaKuponJenis(daftar_kupon, jenis) mengembalikan True jika terdapat kupon dengan jenis_paket tertentu di dalam daftar_kupon."""
    if IsEmpty(daftar_kupon):
        return False
    elif getJenisPaket(FirstElmt(daftar_kupon)) == jenis:
        return True
    else:
        return isAdaKuponJenis(Tail(daftar_kupon), jenis)

def hapusSatuKuponJenis(daftar_kupon: list[Coupon], jenis: str) -> list[Coupon]:
    """hapusSatuKuponJenis(daftar_kupon, jenis) menghapus kemunculan pertama kupon dengan jenis_paket tertentu dari daftar_kupon secara rekursif."""
    if IsEmpty(daftar_kupon):
        return []
    elif getJenisPaket(FirstElmt(daftar_kupon)) == jenis:
        return Tail(daftar_kupon)
    else:
        return Konso(FirstElmt(daftar_kupon), hapusSatuKuponJenis(Tail(daftar_kupon), jenis))

def hitungPanjangString(teks: str) -> int:
    """hitungPanjangString(teks) menghitung banyaknya karakter dalam string teks (termasuk spasi dan tanda baca) secara rekursif."""
    if teks == "":
        return 0
    else:
        return 1 + hitungPanjangString(teks[1:])

def buatJawabanMeow(n: int) -> str:
    """buatJawabanMeow(n) menghasilkan string jawaban simulasi MeowGPT berupa pengulangan kata 'meow' sebanyak n kali sehingga panjangnya tepat 4n karakter."""
    if n <= 0:
        return ""
    else:
        return "meow" + buatJawabanMeow(n - 1)

    
# ===========================================================
# DEFINISI DAN SPESIFIKASI FUNGSI PENDAFTARAN
# ===========================================================
def Register(akun: Account, database: Database) -> Database | str:
    """Register(akun, database) mendaftarkan akun baru dengan tipe akun Free, kuota penuh 1000 karakter, tanpa kupon dan riwayat, serta memulai periode penggunaan 5 jam sejak pendaftaran ke dalam database jika username belum digunakan. Jika sudah digunakan, pendaftaran ditolak disertai alasan dan database tidak berubah."""
    if isUsernameAda(akun, database):
        return "Pendaftaran ditolak: Username sudah digunakan, akun gagal dibuat."
    else:
        return Konsi(
            database,
            makeAccount(
                getCred(akun),
                getSaldo(akun),
                "Free",
                1000,
                [],
                [],
                0,
                0,
                0,
                5,
                0,
            ),
        )


# ===========================================================
# DEFINISI DAN SPESIFIKASI FUNGSI BANTUAN AKUN
# ===========================================================
def changeAccountType(akun: Account, type: str) -> Account:
    if type == "Free":
        return makeAccount(
            getCred(akun),
            getSaldo(akun),
            type,
            1000,
            getKupon(akun),
            getRiwayatPenggunaan(akun),
            0,
            0,
            getTotalKupon(akun),
            5,
            0,
        )
    else:
        return makeAccount(
            getCred(akun),
            getSaldo(akun) - 500000.0,
           "Premium",
            100000,
            getKupon(akun),
            getRiwayatPenggunaan(akun),
            1,
            0,
            getTotalKupon(akun),
            5,
            0,
        )


# ===========================================================
# DEFINISI DAN SPESIFIKASI FUNGSI PAKET DAN KUPON
# ===========================================================
def buyPaketPremium(
    akun: Account,
) -> Account | str:
    """buyPaketPremium(akun) mengaktivasi paket Premium selama 1 bulan dengan kuota penuh 100000 karakter jika tipe akun saat ini bukan Premium dan saldo mencukupi."""
    if getTipeAkun(akun) == "Premium":
        return "Aktivasi ditolak: Tipe akun berbayar masih aktif, tidak dapat memilih tipe akun yang sedang aktif."
    elif getSaldo(akun) < 500000.0:
        return "Aktivasi ditolak: Saldo anda tidak cukup."
    else:
        return changeAccountType(akun, "Premium")

def deletePaketPremium(akun: Account) -> Account | str:
    """deletePaketPremium(akun) mengganti tipe akun dari Premium ke Free sebelum masa aktif berakhir tanpa pengembalian uang. Pergantian tipe akun yang berhasil mengembalikan kuota penuh (1000 karakter), membatalkan periode berjalan (sisa jam periode kembali 5), dan memutus rangkaian perolehan kupon reset (period streak = 0) tanpa menghapus kupon tersimpan. Jika tipe akun sudah Free, pergantian ditolak."""
    if getTipeAkun(akun) == "Free":
        return "Pergantian tipe akun ditolak: Tipe akun gratis sedang aktif, tidak dapat memilih tipe akun yang sedang aktif."
    else:
        return changeAccountType(akun, "Free")

def redeemKupon(akun: Account) -> Account | str:
    """redeemKupon(akun) menukarkan kupon aktivasi paket berbayar (Premium) selama 1 bulan seharga Rp0 saat tipe akun adalah gratis (Free)."""
    if getTipeAkun(akun) != "Free":
        return "Redeem ditolak: Redeem kupon paket berbayar hanya diperbolehkan saat tipe akun gratis."
    elif not isAdaKuponJenis(getKupon(akun), "Premium"):
        return "Redeem ditolak: Akun tidak memiliki kupon aktivasi paket berbayar yang tersimpan."
    else:
        return makeAccount(
            getCred(akun),
            getSaldo(akun),
            "Premium",
            100000,
            hapusSatuKuponJenis(getKupon(akun), "Premium"),
            getRiwayatPenggunaan(akun),
            1,
            0,
            getTotalKupon(akun),
            5,
            0,
        )

def redeemKuponReset(akun: Account) -> Account | str:
    """redeemKuponReset(akun) menggunakan satu kupon reset pada tipe akun apa pun (Free maupun Premium) jika kupon reset tersedia dan kuota belum penuh. Redeem menghabiskan satu kupon reset, mengembalikan kuota penuh sesuai tipe akun, membatalkan periode berjalan (memulai periode 5 jam baru), dan memutus rangkaian perolehan kupon reset (period streak = 0)."""
    if not isAdaKuponJenis(getKupon(akun), "Reset"):
        return "Redeem kupon reset ditolak: Akun tidak memiliki kupon reset yang tersimpan."
    elif getKuota(akun) >= getKuotaPenuh(getTipeAkun(akun)):
        return "Redeem kupon reset ditolak: Kuota akun masih penuh."
    else:
        return makeAccount(
            getCred(akun),
            getSaldo(akun),
            getTipeAkun(akun),
            getKuotaPenuh(getTipeAkun(akun)),
            hapusSatuKuponJenis(getKupon(akun), "Reset"),
            getRiwayatPenggunaan(akun),
            getSisaDurasi(akun),
            getFreeStreak(akun),
            getTotalKupon(akun),
            5,
            0,
        )



# ===========================================================
# DEFINISI DAN SPESIFIKASI FUNGSI SIMULASI BULAN UNTUK SATU AKUN
# ===========================================================
def simulasiSatuBulanAkun(akun: Account) -> Account:
    """simulasiSatuBulanAkun(akun) menyimulasikan berjalannya waktu 1 bulan pada satu akun secara konsisten:
    - Berlalunya satu bulan mengembalikan kuota penuh, membatalkan periode berjalan (sisa jam periode = 5), dan memutus rangkaian perolehan kupon reset (period streak = 0), tanpa menggunakan atau menghapus kupon tersimpan.
    - Berakhirnya satu bulan tipe akun Premium mengembalikan tipe akun ke Free dengan kuota penuh 1000 karakter dan tidak dihitung sebagai bulan gratis (free streak = 0).
    - Setiap satu bulan penuh dengan tipe akun gratis diperhitungkan untuk bonus kupon aktivasi paket berbayar (free streak bertambah 1).
    - Setiap menyelesaikan 5 bulan gratis berturut-turut (free streak mencapai 5), rangkaian 5 bulan baru dimulai (free streak kembali 0). Jika belum ada kupon paket berbayar yang tersimpan (maksimal 1 kupon aktivasi paket berbayar tersimpan) dan total pemberian kupon paket berbayar kurang dari 5, akun mendapat 1 kupon aktivasi paket Premium 1 bulan tanpa kedaluwarsa dan total pemberian kupon bertambah 1."""
    if getTipeAkun(akun) == "Premium":
        if getSisaDurasi(akun) - 1 <= 0:
            return changeAccountType(akun, "Free")
        else:
            return makeAccount(
                getCred(akun),
                getSaldo(akun),
                "Premium",
                100000,
                getKupon(akun),
                getRiwayatPenggunaan(akun),
                getSisaDurasi(akun) - 1,
                0,
                getTotalKupon(akun),
                5,
                0,
            )
    else:
        if getFreeStreak(akun) + 1 == 5:
            if countKuponJenis(getKupon(akun), "Premium") == 0 and getTotalKupon(akun) < 5:
                return makeAccount(
                    getCred(akun),
                    getSaldo(akun),
                    "Free",
                    1000,
                    Konsi(getKupon(akun), makeCoupon("Kupon Gratis 1 Bulan", "Premium", 1, 0)),
                    getRiwayatPenggunaan(akun),
                    0,
                    0,
                    getTotalKupon(akun) + 1,
                    5,
                    0,
                )
            else:
                return changeAccountType(akun, "Free")
        else:
            return makeAccount(
                getCred(akun),
                getSaldo(akun),
                "Free",
                1000,
                getKupon(akun),
                getRiwayatPenggunaan(akun),
                0,
                getFreeStreak(akun) + 1,
                getTotalKupon(akun),
                5,
                0,
            )

def simulasiBulanAkun(akun: Account, bulan: int) -> Account | str:
    """simulasiBulanAkun(akun, bulan) menyimulasikan berjalannya waktu sebanyak bulan (bulan >= 0) secara bertahap per bulan pada satu akun tanpa menunggu waktu nyata dan tanpa tanggal kalender."""
    if bulan < 0:
        return "Simulasi ditolak: Jumlah bulan simulasi tidak boleh negatif."
    elif bulan == 0:
        return akun
    else:
        return simulasiBulanAkun(simulasiSatuBulanAkun(akun), bulan - 1)

# ===========================================================
# DEFINISI DAN SPESIFIKASI FUNGSI SIMULASI JAM UNTUK SATU AKUN
# ===========================================================
def simulasiSatuPeriodeAkun(akun: Account) -> Account:
    """simulasiSatuPeriodeAkun(akun) menyimulasikan berakhirnya satu periode penggunaan (5 jam) pada satu akun:
    - Jika pada akhir periode kuota masih tersisa (kuota > 0), rangkaian periode berturut-turut bertambah 1.
    - Jika mencapai 5 periode berturut-turut dengan kuota selalu tersisa, rangkaian direset menjadi 0 untuk memulai perhitungan 5 periode baru, dan akun mendapat 1 kupon reset tanpa kedaluwarsa jika jumlah kupon reset yang tersimpan saat ini kurang dari 5.
    - Jika periode berakhir dengan kuota habis (kuota == 0), rangkaian periode terputus (period streak = 0).
    - Setelah periode 5 jam berakhir, kuota kembali penuh sesuai tipe akun dan periode 5 jam berikutnya dimulai."""
    if getKuota(akun) > 0:
        if getPeriodStreak(akun) + 1 == 5:
            if countKuponJenis(getKupon(akun), "Reset") < 5:
                return makeAccount(
                    getCred(akun),
                    getSaldo(akun),
                    getTipeAkun(akun),
                    getKuotaPenuh(getTipeAkun(akun)),
                    Konsi(
                        getKupon(akun),
                        makeCoupon("Kupon Reset Kuota", "Reset", 0, 0),
                    ),
                    getRiwayatPenggunaan(akun),
                    getSisaDurasi(akun),
                    getFreeStreak(akun),
                    getTotalKupon(akun),
                    5,
                    0,
                )
            else:
                return makeAccount(
                    getCred(akun),
                    getSaldo(akun),
                    getTipeAkun(akun),
                    getKuotaPenuh(getTipeAkun(akun)),
                    getKupon(akun),
                    getRiwayatPenggunaan(akun),
                    getSisaDurasi(akun),
                    getFreeStreak(akun),
                    getTotalKupon(akun),
                    5,
                    0,
                )
        else:
            return makeAccount(
                getCred(akun),
                getSaldo(akun),
                getTipeAkun(akun),
                getKuotaPenuh(getTipeAkun(akun)),
                getKupon(akun),
                getRiwayatPenggunaan(akun),
                getSisaDurasi(akun),
                getFreeStreak(akun),
                getTotalKupon(akun),
                5,
                getPeriodStreak(akun) + 1,
            )
    else:
        return makeAccount(
            getCred(akun),
            getSaldo(akun),
            getTipeAkun(akun),
            getKuotaPenuh(getTipeAkun(akun)),
            getKupon(akun),
            getRiwayatPenggunaan(akun),
            getSisaDurasi(akun),
            getFreeStreak(akun),
            getTotalKupon(akun),
            5,
            0,
        )

def simulasiPeriodeAkun(akun: Account, periode: int) -> Account | str:
    """simulasiPeriodeAkun(akun, periode) menyimulasikan berakhirnya periode lima jam sebanyak periode (periode >= 0) secara bertahap pada satu akun."""
    if periode < 0:
        return "Simulasi ditolak: Jumlah periode simulasi tidak boleh negatif."
    elif periode == 0:
        return akun
    else:
        return simulasiPeriodeAkun(simulasiSatuPeriodeAkun(akun), periode - 1)

def simulasiSatuJamAkun(akun: Account) -> Account:
    """simulasiSatuJamAkun(akun) menyimulasikan berjalannya waktu 1 jam pada periode penggunaan akun. Jika sisa jam periode mencapai 0 (5 jam telah berlalu), maka periode penggunaan berakhir dan dievaluasi melalui simulasiSatuPeriodeAkun."""
    if getSisaJamPeriode(akun) - 1 <= 0:
        return simulasiSatuPeriodeAkun(akun)
    else:
        return makeAccount(
            getCred(akun),
            getSaldo(akun),
            getTipeAkun(akun),
            getKuota(akun),
            getKupon(akun),
            getRiwayatPenggunaan(akun),
            getSisaDurasi(akun),
            getFreeStreak(akun),
            getTotalKupon(akun),
            getSisaJamPeriode(akun) - 1,
            getPeriodStreak(akun),
        )

def simulasiJamAkun(akun: Account, jam: int) -> Account | str:
    """simulasiJamAkun(akun, jam) menyimulasikan berjalannya waktu sebanyak jam (jam >= 0) secara bertahap per jam pada satu akun."""
    if jam < 0:
        return "Simulasi ditolak: Jumlah jam simulasi tidak boleh negatif."
    elif jam == 0:
        return akun
    else:
        return simulasiJamAkun(simulasiSatuJamAkun(akun), jam - 1)

    
# ===========================================================
# DEFINISI DAN SPESIFIKASI FUNGSI SIMULASI BULAN UNTUK DATABASE
# ===========================================================

def simulasiSatuBulanDatabase(database: Database) -> Database:
    """simulasiSatuBulanDatabase(database) menyimulasikan berjalannya waktu selama 1 bulan untuk seluruh akun di dalam database secara rekursif."""
    if IsEmpty(database):
        return []
    else:
        return Konso(
            simulasiSatuBulanAkun(FirstElmt(database)),
            simulasiSatuBulanDatabase(Tail(database)),
        )

def simulasiBulan(database: Database, bulan: int) -> Database | str:
    """simulasiBulan(database, bulan) menyimulasikan berjalannya waktu sebanyak bulan (bulan >= 0) untuk seluruh akun di dalam database tanpa tanggal kalender dan tanpa menunggu waktu nyata."""
    if bulan < 0:
        return "Simulasi ditolak: Jumlah bulan simulasi tidak boleh negatif."
    elif bulan == 0:
        return database
    else:
        return simulasiBulan(simulasiSatuBulanDatabase(database), bulan - 1)

# ===========================================================
# DEFINISI DAN SPESIFIKASI FUNGSI SIMULASI JAM UNTUK DATABASE
# ===========================================================
def simulasiSatuPeriodeDatabase(database: Database) -> Database:
    """simulasiSatuPeriodeDatabase(database) menyimulasikan berakhirnya satu periode penggunaan (5 jam) untuk seluruh akun di dalam database secara rekursif."""
    if IsEmpty(database):
        return []
    else:
        return Konso(
            simulasiSatuPeriodeAkun(FirstElmt(database)),
            simulasiSatuPeriodeDatabase(Tail(database)),
        )

def simulasiPeriode(database: Database, periode: int) -> Database | str:
    """simulasiPeriode(database, periode) menyimulasikan berakhirnya periode penggunaan (5 jam) sebanyak periode (periode >= 0) untuk seluruh akun di dalam database."""
    if periode < 0:
        return "Simulasi ditolak: Jumlah periode simulasi tidak boleh negatif."
    elif periode == 0:
        return database
    else:
        return simulasiPeriode(simulasiSatuPeriodeDatabase(database), periode - 1)

def simulasiSatuJamDatabase(database: Database) -> Database:
    """simulasiSatuJamDatabase(database) menyimulasikan berjalannya waktu selama 1 jam untuk seluruh akun di dalam database secara rekursif."""
    if IsEmpty(database):
        return []
    else:
        return Konso(
            simulasiSatuJamAkun(FirstElmt(database)),
            simulasiSatuJamDatabase(Tail(database)),
        )

def simulasiJam(database: Database, jam: int) -> Database | str:
    """simulasiJam(database, jam) menyimulasikan berjalannya waktu sebanyak jam (jam >= 0) untuk seluruh akun di dalam database."""
    if jam < 0:
        return "Simulasi ditolak: Jumlah jam simulasi tidak boleh negatif."
    elif jam == 0:
        return database
    else:
        return simulasiJam(simulasiSatuJamDatabase(database), jam - 1)

# ===========================================================
# DEFINISI DAN SPESIFIKASI FUNGSI CHAT MEOWGPT
# ===========================================================
def chatMeowGPT(akun: Account, pesan: str) -> Account | str:
    """chatMeowGPT(akun, pesan) menerima string pesan sepanjang n karakter (termasuk spasi dan tanda baca), menghasilkan jawaban simulasi 'meow' sepanjang 4n karakter, menghabiskan 5n karakter kuota, dan melanjutkan periode 5 jam yang sedang berjalan."""
    if pesan == "":
        return "Chat ditolak: Input pesan tidak boleh kosong."
    elif getKuota(akun) < (5 * hitungPanjangString(pesan)):
        return "Chat ditolak: Kuota tidak mencukupi. Silakan tunggu pemulihan kuota atau gunakan kupon reset."
    else:
        return makeAccount(
            getCred(akun),
            getSaldo(akun),
            getTipeAkun(akun),
            getKuota(akun) - (5 * hitungPanjangString(pesan)),
            getKupon(akun),
            Konsi(
                getRiwayatPenggunaan(akun),
                makeUsageHistory(
                    pesan,
                    buatJawabanMeow(hitungPanjangString(pesan)),
                    float(5 * hitungPanjangString(pesan)),
                ),
            ),
            getSisaDurasi(akun),
            getFreeStreak(akun),
            getTotalKupon(akun),
            getSisaJamPeriode(akun),
            getPeriodStreak(akun),
        )

# ===========================================================
# DEFINISI DAN SPESIFIKASI FUNGSI REEDEM KUPON
# ===========================================================
def redeemKupon(akun: Account) -> Account | str:
    """redeemKupon(akun) menukarkan kupon aktivasi paket berbayar (Premium) selama 1 bulan seharga Rp0 saat tipe akun adalah gratis (Free)."""
    if getTipeAkun(akun) != "Free":
        return "Redeem ditolak: Redeem kupon paket berbayar hanya diperbolehkan saat tipe akun gratis."
    elif not isAdaKuponJenis(getKupon(akun), "Premium"):
        return "Redeem ditolak: Akun tidak memiliki kupon aktivasi paket berbayar yang tersimpan."
    else:
        return makeAccount(
            getCred(akun),
            getSaldo(akun),
            "Premium",
            100000,
            hapusSatuKuponJenis(getKupon(akun), "Premium"),
            getRiwayatPenggunaan(akun),
            1,
            0,
            getTotalKupon(akun),
            5,
            0,
        )

def redeemKuponReset(akun: Account) -> Account | str:
    """redeemKuponReset(akun) menggunakan satu kupon reset pada tipe akun apa pun (Free maupun Premium) jika kupon reset tersedia dan kuota belum penuh. Redeem menghabiskan satu kupon reset, mengembalikan kuota penuh sesuai tipe akun, membatalkan periode berjalan (memulai periode 5 jam baru), dan memutus rangkaian perolehan kupon reset (period streak = 0)."""
    if not isAdaKuponJenis(getKupon(akun), "Reset"):
        return "Redeem kupon reset ditolak: Akun tidak memiliki kupon reset yang tersimpan."
    elif getKuota(akun) >= getKuotaPenuh(getTipeAkun(akun)):
        return "Redeem kupon reset ditolak: Kuota akun masih penuh."
    else:
        return makeAccount(
            getCred(akun),
            getSaldo(akun),
            getTipeAkun(akun),
            getKuotaPenuh(getTipeAkun(akun)),
            hapusSatuKuponJenis(getKupon(akun), "Reset"),
            getRiwayatPenggunaan(akun),
            getSisaDurasi(akun),
            getFreeStreak(akun),
            getTotalKupon(akun),
            5,
            0,
        )


# ===========================================================
# APLIKASI
# ===========================================================
database = [
    makeAccount(makeCred("nana", "rahasia"), saldo=600000.0),
    makeAccount(makeCred("budi", "rahasia"), saldo=100000.0),
    makeAccount(makeCred("cici", "rahasia"), tipe_akun="Premium", kuota=50000, sisa_durasi_paket=1),
    makeAccount(
        makeCred("dedi", "rahasia"),
        kuota=500,
        kupon=[
            makeCoupon("Kupon Premium", "Premium", 1, 0),
            makeCoupon("Kupon Reset", "Reset", 0, 0),
        ],
        riwayat_penggunaan=[
            makeUsageHistory("halo", "meowmeowmeowmeow", 20.0),
        ],
    ),
    makeAccount(
        makeCred("eka", "rahasia"),
        kuota=500,
        kupon=[makeCoupon("Kupon Reset", "Reset", 0, 0)],
    ),
    makeAccount(makeCred("fina", "rahasia"), free_streak=4),
    makeAccount(makeCred("gita", "rahasia"), kuota=500, period_streak=4),
    makeAccount(makeCred("hadi", "rahasia"), kuota=0),
]

akun = FirstElmt(database)
akun_saldo_kurang = ElmtKeN(2, database)
akun_premium = ElmtKeN(3, database)
akun_dengan_kupon = ElmtKeN(4, database)
akun_reset = ElmtKeN(5, database)
akun_streak = ElmtKeN(6, database)
akun_streak_periode = ElmtKeN(7, database)
akun_kuota_tipis = ElmtKeN(8, database)
kupon_premium = FirstElmt(getKupon(akun_dengan_kupon))
kupon_reset = FirstElmt(Tail(getKupon(akun_dengan_kupon)))
riwayat = FirstElmt(getRiwayatPenggunaan(akun_dengan_kupon))

def tampilkanAplikasi(keterangan: str, hasil) -> None:
    print(f"\n{keterangan}")
    print("Hasil:", hasil)

tampilkanAplikasi("getUsername mengambil username dari kredensial akun.", getUsername(getCred(akun)))
tampilkanAplikasi("getPassword mengambil password dari kredensial akun.", getPassword(getCred(akun)))
tampilkanAplikasi("getNamaKupon mengambil nama kupon.", getNamaKupon(kupon_premium))
tampilkanAplikasi("getJenisPaket mengambil jenis paket yang berlaku pada kupon.", getJenisPaket(kupon_premium))
tampilkanAplikasi("getDurasiPaket mengambil durasi paket dari kupon.", getDurasiPaket(kupon_premium))
tampilkanAplikasi("getKadaluwarsa mengambil masa berlaku kupon.", getKadaluwarsa(kupon_premium))
tampilkanAplikasi("getInputHistory mengambil pesan yang dicatat pada riwayat penggunaan.", getInputHistory(riwayat))
tampilkanAplikasi("getOutputHistory mengambil jawaban yang dicatat pada riwayat penggunaan.", getOutputHistory(riwayat))
tampilkanAplikasi("getKuotaTerpakaiHistory mengambil jumlah kuota yang dipakai.", getKuotaTerpakaiHistory(riwayat))
tampilkanAplikasi("getCred mengambil kredensial akun.", getCred(akun))
tampilkanAplikasi("getSaldo mengambil saldo akun.", getSaldo(akun))
tampilkanAplikasi("getTipeAkun mengambil tipe akun yang sedang aktif.", getTipeAkun(akun))
tampilkanAplikasi("getKuota mengambil sisa kuota akun.", getKuota(akun))
tampilkanAplikasi("getKupon mengambil daftar kupon milik akun.", getKupon(akun))
tampilkanAplikasi("getRiwayatPenggunaan mengambil riwayat penggunaan akun.", getRiwayatPenggunaan(akun_dengan_kupon))
tampilkanAplikasi("getSisaDurasi mengambil sisa durasi paket.", getSisaDurasi(akun_premium))
tampilkanAplikasi("getFreeStreak mengambil jumlah bulan gratis berturut-turut.", getFreeStreak(akun_streak))
tampilkanAplikasi("getTotalKupon mengambil jumlah kupon Premium yang pernah diberikan.", getTotalKupon(akun_streak))
tampilkanAplikasi("getSisaJamPeriode mengambil sisa jam pada periode penggunaan.", getSisaJamPeriode(akun))
tampilkanAplikasi("getPeriodStreak mengambil jumlah periode penggunaan berturut-turut.", getPeriodStreak(akun_streak_periode))

tampilkanAplikasi("makeCred membuat kredensial akun dari username dan password.", makeCred("sari", "123"))
tampilkanAplikasi("makeCoupon membuat data kupon Premium.", kupon_premium)
tampilkanAplikasi("makeUsageHistory membuat catatan satu penggunaan chat.", riwayat)
tampilkanAplikasi("makeAccount menghasilkan struktur data akun.", akun)
tampilkanAplikasi("isUsernameAda memeriksa apakah username sudah terdaftar.", isUsernameAda(akun, database))
tampilkanAplikasi("getKuotaPenuh mengambil kapasitas kuota akun Free.", getKuotaPenuh("Free"))
tampilkanAplikasi("getKuotaPenuh mengambil kapasitas kuota akun Premium.", getKuotaPenuh("Premium"))
tampilkanAplikasi("countKuponJenis menghitung kupon Premium pada daftar.", countKuponJenis([kupon_premium, kupon_reset], "Premium"))
tampilkanAplikasi("isAdaKuponJenis memeriksa keberadaan kupon Reset.", isAdaKuponJenis([kupon_premium, kupon_reset], "Reset"))
tampilkanAplikasi("hapusSatuKuponJenis menghapus satu kupon Premium dari daftar.", hapusSatuKuponJenis([kupon_premium, kupon_reset], "Premium"))
tampilkanAplikasi("hitungPanjangString menghitung jumlah karakter pesan.", hitungPanjangString("halo"))
tampilkanAplikasi("buatJawabanMeow membuat jawaban simulasi MeowGPT.", buatJawabanMeow(2))

tampilkanAplikasi("Register menambahkan akun baru ke hasil database jika username belum terdaftar.", Register(makeAccount(makeCred("sari", "rahasia")), database))
tampilkanAplikasi("Register menolak akun dengan username yang sudah terdaftar.", Register(akun, database))
tampilkanAplikasi("Database utama tetap berisi data awal karena hasil Register tidak disimpan.", database)
tampilkanAplikasi("changeAccountType mengubah tipe akun Free menjadi Premium.", changeAccountType(akun, "Premium"))
tampilkanAplikasi("changeAccountType mengubah tipe akun Premium menjadi Free.", changeAccountType(changeAccountType(akun, "Premium"), "Free"))
tampilkanAplikasi("buyPaketPremium membeli paket Premium dengan saldo cukup.", buyPaketPremium(akun))
tampilkanAplikasi("buyPaketPremium menolak pembelian jika saldo kurang.", buyPaketPremium(akun_saldo_kurang))
tampilkanAplikasi("deletePaketPremium mengubah akun Premium menjadi Free.", deletePaketPremium(changeAccountType(akun, "Premium")))
tampilkanAplikasi("deletePaketPremium menolak perubahan jika akun sudah Free.", deletePaketPremium(akun))
tampilkanAplikasi("redeemKupon menukar kupon Premium yang dimiliki akun.", redeemKupon(akun_dengan_kupon))
tampilkanAplikasi("redeemKupon menolak penukaran jika akun tidak memiliki kupon Premium.", redeemKupon(akun))
tampilkanAplikasi("redeemKuponReset menukar kupon Reset untuk memulihkan kuota.", redeemKuponReset(akun_reset))
tampilkanAplikasi("redeemKuponReset menolak penukaran jika kupon Reset tidak tersedia.", redeemKuponReset(akun))

tampilkanAplikasi("simulasiSatuBulanAkun mengakhiri masa Premium dan mengubah akun menjadi Free.", simulasiSatuBulanAkun(akun_premium))
tampilkanAplikasi("simulasiSatuBulanAkun memberi kupon setelah streak Free mencapai lima bulan.", simulasiSatuBulanAkun(akun_streak))
tampilkanAplikasi("simulasiBulanAkun menjalankan simulasi dua bulan untuk satu akun.", simulasiBulanAkun(akun, 2))
tampilkanAplikasi("simulasiBulanAkun menolak jumlah bulan negatif.", simulasiBulanAkun(akun, -1))
tampilkanAplikasi("simulasiSatuPeriodeAkun mengakhiri periode dan memberi kupon Reset saat syarat tercapai.", simulasiSatuPeriodeAkun(akun_streak_periode))
tampilkanAplikasi("simulasiPeriodeAkun menjalankan dua periode penggunaan.", simulasiPeriodeAkun(akun, 2))
tampilkanAplikasi("simulasiPeriodeAkun menolak jumlah periode negatif.", simulasiPeriodeAkun(akun, -1))
tampilkanAplikasi("simulasiSatuJamAkun memajukan waktu akun satu jam.", simulasiSatuJamAkun(akun))
tampilkanAplikasi("simulasiJamAkun memajukan waktu akun dua jam.", simulasiJamAkun(akun, 2))
tampilkanAplikasi("simulasiJamAkun menolak jumlah jam negatif.", simulasiJamAkun(akun, -1))

tampilkanAplikasi("simulasiSatuBulanDatabase memajukan seluruh akun satu bulan.", simulasiSatuBulanDatabase(database))
tampilkanAplikasi("simulasiBulan memajukan seluruh akun dua bulan.", simulasiBulan(database, 2))
tampilkanAplikasi("simulasiBulan menolak jumlah bulan negatif.", simulasiBulan(database, -1))
tampilkanAplikasi("simulasiSatuPeriodeDatabase mengakhiri satu periode untuk seluruh akun.", simulasiSatuPeriodeDatabase(database))
tampilkanAplikasi("simulasiPeriode mengakhiri dua periode untuk seluruh akun.", simulasiPeriode(database, 2))
tampilkanAplikasi("simulasiPeriode menolak jumlah periode negatif.", simulasiPeriode(database, -1))
tampilkanAplikasi("simulasiSatuJamDatabase memajukan waktu seluruh akun satu jam.", simulasiSatuJamDatabase(database))
tampilkanAplikasi("simulasiJam memajukan waktu seluruh akun dua jam.", simulasiJam(database, 2))
tampilkanAplikasi("simulasiJam menolak jumlah jam negatif.", simulasiJam(database, -1))

tampilkanAplikasi("chatMeowGPT memproses pesan dan mengurangi kuota sesuai panjangnya.", chatMeowGPT(akun, "hai"))
tampilkanAplikasi("chatMeowGPT menolak pesan kosong.", chatMeowGPT(akun, ""))
tampilkanAplikasi("chatMeowGPT menolak pesan jika kuota tidak mencukupi.", chatMeowGPT(akun_kuota_tipis, "hai"))
tampilkanAplikasi("redeemKupon menukar kupon Premium dari akun contoh.", redeemKupon(akun_dengan_kupon))
tampilkanAplikasi("redeemKuponReset memulihkan kuota menggunakan kupon Reset.", redeemKuponReset(akun_reset))