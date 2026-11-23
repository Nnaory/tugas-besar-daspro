# ===========================================================
# DEFINISI DAN SPESIFIKASI TYPE BENTUKAN
# ===========================================================

from list import *

# DEFINISI DAN SPESIFIKASI TYPE BENTUKAN BANTUAN
"""type Timestamp = <h: integer, d: integer, m: integer, y: integer>
   {<h, d, m, y> adalah catatan waktu (timestamp) dengan jam h, hari d, bulan m, dan tahun y}"""
type Timestamp = tuple[int, int, int, int]

"""type Cred = <usn: string, pw: string>
   {<usn, pw> adalah kredensial yang terdiri dari username usn dan password pw}"""
type Cred = tuple[str, str]

"""type Coupon = <nama: string, jenis_paket: string, durasi: integer [1, 12], kadaluwarsa: integer [1, 12]>
   {<nama, jenis_paket, durasi, kadaluwarsa> adalah kupon yang berlaku untuk jenis paket dan durasi tertentu}"""
type Coupon = tuple[str, str, int, int]

"""type UsageHistory = <timestamp: Timestamp, input: string, output: string, kuota_terpakai: real>
   {<timestamp, input, output, kuota_terpakai> adalah catatan penggunaan pada timestamp tertentu}"""
type UsageHistory = tuple[Timestamp, str, str, float]

"""type PurchaseHistory = <nama_paket: string, timestamp: Timestamp>
   {<nama_paket, timestamp> adalah catatan pembelian paket pada timestamp tertentu}"""
type PurchaseHistory = tuple[str, Timestamp]

# DEFINISI DAN SPESIFIKASI TYPE BENTUKAN AKUN
"""type Account = <Cred: Cred, Bal: real, Pack: string, Qta: integer, Cop: list[Coupon],
                   Hst: list[UsageHistory], Ph: list[PurchaseHistory], Sdp: integer,
                   Fs: integer, Tk: integer>
   {Account berisi kredensial, saldo, jenis paket, kuota, daftar kupon, riwayat penggunaan,
    riwayat pembelian, sisa durasi paket, free streak, dan total kupon}"""
type Account = tuple[
    Cred,
    float,
    str,
    int,
    list[Coupon],
    list[UsageHistory],
    list[PurchaseHistory],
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

# DEFINISI DAN SPESIFIKASI SELEKTOR TIMESTAMP
def getHour(timestamp: Timestamp) -> int:
    """getHour(timestamp) memberikan jam h dari Timestamp <h, d, m, y>"""
    return timestamp[0]

def getDay(timestamp: Timestamp) -> int:
    """getDay(timestamp) memberikan hari d dari Timestamp <h, d, m, y>"""
    return timestamp[1]

def getMonth(timestamp: Timestamp) -> int:
    """getMonth(timestamp) memberikan bulan m dari Timestamp <h, d, m, y>"""
    return timestamp[2]

def getYear(timestamp: Timestamp) -> int:
    """getYear(timestamp) memberikan tahun y dari Timestamp <h, d, m, y>"""
    return timestamp[3]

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
def getTimestampHistory(history: UsageHistory) -> Timestamp:
    """getTimestamp(history) memberikan timestamp dari UsageHistory <timestamp, input, output, kuota_terpakai>."""
    if isinstance(history[0], tuple):
        return history[0]
    return history[1]

def getInputHistory(history: UsageHistory) -> str:
    """getInput(history) memberikan input dari UsageHistory <timestamp, input, output, kuota_terpakai>"""
    return history[1]

def getOutputHistory(history: UsageHistory) -> str:
    """getOutput(history) memberikan output dari UsageHistory <timestamp, input, output, kuota_terpakai>"""
    return history[2]

def getKuotaTerpakaiHistory(history: UsageHistory) -> float:
    """getKuotaTerpakai(history) memberikan kuota_terpakai dari UsageHistory <timestamp, input, output, kuota_terpakai>"""
    return history[3]

# DEFINISI DAN SPESIFIKASI SELEKTOR PURCHASE HISTORY
def getNamaPaketPembelian(purchaseHistory: PurchaseHistory) -> str:
    """getNamaPaketPembelian(purchaseHistory) memberikan nama_paket dari Purchase History <nama_paket, timestamp>."""
    return purchaseHistory[0]

def getTimestampPembelian(purchaseHistory: PurchaseHistory) -> Timestamp:
    """getTimestampPembelian(purchaseHistory) memberikan timestamp dari Purchase History <nama_paket, timestamp>."""
    return purchaseHistory[1]


# DEFINISI DAN SPESIFIKASI SELEKTOR AKUN
def getCred(akun: Account) -> Cred:
    """getCred(akun) memberikan kredensial Cred dari Account <Cred, Bal, Pack, Qta, Cop, Hst, Ph, Sdp, Fs, Tk>"""
    return akun[0]

def getSaldo(akun: Account) -> float:
    """getSaldo(akun) memberikan saldo Bal dari Account <Cred, Bal, Pack, Qta, Cop, Hst, Ph, Sdp, Fs, Tk>"""
    return akun[1]

def getPaket(akun: Account) -> str:
    """getPaket(akun) memberikan jenis paket Pack dari Account <Cred, Bal, Pack, Qta, Cop, Hst, Ph, Sdp, Fs, Tk>"""
    return akun[2]

def getKuota(akun: Account) -> int:
    """getKuota(akun) memberikan kuota tersedia Qta dari Account <Cred, Bal, Pack, Qta, Cop, Hst, Ph, Sdp, Fs, Tk>"""
    return akun[3]

def getKupon(akun: Account) -> list[Coupon]:
    """getKupon(akun) memberikan daftar kupon Cop dari Account <Cred, Bal, Pack, Qta, Cop, Hst, Ph, Sdp, Fs, Tk>"""
    return akun[4]

def getRiwayatPenggunaan(akun: Account) -> list[UsageHistory]:
    """getRiwayatPenggunaan(akun) memberikan daftar riwayat penggunaan Hst dari Account <Cred, Bal, Pack, Qta, Cop, Hst, Ph, Sdp, Fs, Tk>"""
    return akun[5]

def getRiwayatPembelian(akun: Account) -> list[PurchaseHistory]:
    """getRiwayatPembelian(akun) memberikan daftar riwayat pembelian Ph dari Account <Cred, Bal, Pack, Qta, Cop, Hst, Ph, Sdp, Fs, Tk>"""
    return akun[6]

def getSisaDurasi(akun: Account) -> int:
    """getSisaDurasi(akun) memberikan sisa durasi paket Sdp dari Account <Cred, Bal, Pack, Qta, Cop, Hst, Ph, Sdp, Fs, Tk>"""
    return akun[7]

def getFreeStreak(akun: Account) -> int:
    """getFreeStreak(akun) memberikan free streak Fs dari Account <Cred, Bal, Pack, Qta, Cop, Hst, Ph, Sdp, Fs, Tk>"""
    return akun[8]

def getTotalKupon(akun: Account) -> int:
    """getTotalKupon(akun) memberikan total kupon Tk dari Account <Cred, Bal, Pack, Qta, Cop, Hst, Ph, Sdp, Fs, Tk>"""
    return akun[9]

# ===========================================================
# DEFINISI DAN SPESIFIKASI KONSTRUKTOR
# ===========================================================

# DEFINISI DAN SPESIFIKASI KONSTRUKTOR TIMESTAMP
def makeTimestamp(hour: int, day: int, month: int, year: int) -> Timestamp:
    """makeTimestamp(hour, day, month, year) membentuk Timestamp <hour, day, month, year>"""
    return (hour, day, month, year)

# DEFINISI DAN SPESIFIKASI KONSTRUKTOR CRED
def makeCred(username: str, password: str) -> Cred:
    """makeCred(username, password) membentuk Cred <username, password>"""
    return (username, password)

# DEFINISI DAN SPESIFIKASI KONSTRUKTOR COUPON
def makeCoupon(nama: str, jenis_paket: str, durasi: int, kadaluwarsa: int) -> Coupon:
    """makeCoupon(nama, jenis_paket, durasi, kadaluwarsa) membentuk Coupon <nama, jenis_paket, durasi, kadaluwarsa>"""
    return (nama, jenis_paket, durasi, kadaluwarsa)

# DEFINISI DAN SPESIFIKASI KONSTRUKTOR USAGE HISTORY
def makeUsageHistory(timestamp: Timestamp, input: str, output: str, kuota_terpakai: float) -> UsageHistory:
    """makeUsageHistory(timestamp, input, output, kuota_terpakai) membentuk UsageHistory <timestamp, input, output, kuota_terpakai>"""
    return (timestamp, input, output, kuota_terpakai)

# DEFINISI DAN SPESIFIKASI KONSTRUKTOR PURCHASE HISTORY
def makePurchaseHistory(nama_paket: str, timestamp: Timestamp) -> PurchaseHistory:
    """makePurchaseHistory(nama_paket, timestamp) membentuk PurchaseHistory <nama_paket, timestamp>."""
    return (nama_paket, timestamp)

# DEFINISI DAN SPESIFIKASI KONSTRUKTOR AKUN
def makeAccount(
    cred: Cred,
    saldo: float = 0.0,
    paket: str = "Free",
    kuota: int = 1000,
    kupon: list[Coupon] = [],
    riwayat_penggunaan: list[UsageHistory] = [],
    riwayat_pembelian: list[PurchaseHistory] = [],
    sisa_durasi_paket: int = 0,
    free_streak: int = 0,
    total_kupon: int = 0,
) -> Account:
    """makeAccount(cred, saldo, paket, kuota, kupon, riwayat_penggunaan, riwayat_pembelian, sisa_durasi_paket, free_streak, total_kupon) membentuk Account <Cred, Bal, Pack, Qta, Cop, Hst, Ph, Sdp, Fs, Tk>."""
    return (
        cred,
        saldo,
        paket,
        kuota,
        kupon,
        riwayat_penggunaan,
        riwayat_pembelian,
        sisa_durasi_paket,
        free_streak,
        total_kupon,
    )


# ===========================================================
# DEFINISI DAN SPESIFIKASI FUNGSI PREDIKAT
# ===========================================================
def isUsernameAda(akun: Account, database: Database) -> bool:
    """isUsernameAda(akun, database) mencari username secara rekursif dan mengembalikan True jika sudah ada pada database, atau False jika belum."""
    if IsEmpty(database):
        return False
    elif getUsername(getCred(akun)) == getUsername(getCred(FirstElmt(database))):
        return True
    else:
        return isUsernameAda(akun, Tail(database))


# ===========================================================
# DEFINISI DAN SPESIFIKASI FUNGSI PENDAFTARAN
# ===========================================================
def Register(akun: Account, database: Database) -> Database | str:
    """Register(akun, database) mendaftarkan akun baru dengan paket Free, kuota 1000 karakter, serta tanpa kupon dan riwayat ke dalam database jika username belum digunakan. Jika sudah digunakan, pendaftaran ditolak disertai alasan dan database tidak berubah."""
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
                [],
                0,
                0,
                0,
            ),
        )


# ===========================================================
# DEFINISI DAN SPESIFIKASI FUNGSI PAKET DAN KUPON
# ===========================================================
def buyPaketPremium(
    akun: Account,
    nominal: float,
    status_pembayaran: bool,
    timestamp: Timestamp,
) -> Account | str:
    """buyPaketPremium(akun, nominal, status_pembayaran, timestamp) mengaktivasi paket Premium selama 1 bulan dengan kuota 100000 karakter jika paket saat ini bukan Premium, nominal tepat Rp500.000, status pembayaran berhasil, dan saldo mencukupi. Aktivasi paket berbayar memutus rangkaian bulan gratis (free streak menjadi 0). Jika ditolak, mengembalikan alasan dan tidak mengubah keadaan akun."""
    if getPaket(akun) == "Premium":
        return "Aktivasi ditolak: Paket berbayar masih aktif, tidak dapat membeli lagi. Mohon tunggu masa aktif paket berakhir."
    elif not status_pembayaran:
        return "Aktivasi ditolak: Status pembayaran gagal."
    elif nominal != 500000.0:
        return "Aktivasi ditolak: Nominal pembayaran tidak tepat (harus Rp500.000)."
    elif getSaldo(akun) < 500000.0:
        return "Aktivasi ditolak: Saldo anda tidak cukup."
    else:
        return makeAccount(
            getCred(akun),
            getSaldo(akun) - 500000.0,
            "Premium",
            100000,
            getKupon(akun),
            getRiwayatPenggunaan(akun),
            Konsi(getRiwayatPembelian(akun), makePurchaseHistory("Premium", timestamp)),
            1,
            0,
            getTotalKupon(akun),
        )

def deletePaketPremium(akun: Account) -> Account | str:
    """deletePaketPremium(akun) mengganti paket berbayar (Premium) ke paket gratis (Free) dengan kuota 1000 karakter dan sisa durasi paket 0 tanpa pengembalian uang sebelum masa aktif berakhir. Jika paket berbayar tidak aktif, operasi ditolak disertai alasan."""
    if getPaket(akun) != "Premium":
        return "Pergantian paket ditolak: Paket berbayar tidak aktif, akun sudah berada pada paket gratis."
    else:
        return makeAccount(
            getCred(akun),
            getSaldo(akun),
            "Free",
            1000,
            getKupon(akun),
            getRiwayatPenggunaan(akun),
            getRiwayatPembelian(akun),
            0,
            0,
            getTotalKupon(akun),
        )

def redeemKupon(akun: Account, timestamp: Timestamp) -> Account | str:
    """redeemKupon(akun, timestamp) menukarkan kupon yang tersimpan untuk mengaktivasi paket berbayar (Premium) selama 1 bulan dengan kuota 100000 karakter seharga Rp0 tanpa mengurangi saldo, menghabiskan kupon tersebut, dan memutus rangkaian bulan gratis. Redeem hanya diperbolehkan saat paket gratis dan akun memiliki kupon."""
    if getPaket(akun) != "Free":
        return "Redeem ditolak: Redeem hanya diperbolehkan saat paket gratis (paket berbayar masih aktif)."
    elif IsEmpty(getKupon(akun)):
        return "Redeem ditolak: Akun tidak memiliki kupon yang tersimpan."
    else:
        return makeAccount(
            getCred(akun),
            getSaldo(akun),
            "Premium",
            100000,
            Tail(getKupon(akun)),
            getRiwayatPenggunaan(akun),
            Konsi(getRiwayatPembelian(akun), makePurchaseHistory("Premium (Kupon)", timestamp)),
            1,
            0,
            getTotalKupon(akun),
        )


# ===========================================================
# DEFINISI DAN SPESIFIKASI FUNGSI WAKTU
# ===========================================================
def simulasiSatuBulanAkun(akun: Account) -> Account:
    """simulasiSatuBulanAkun(akun) menyimulasikan berjalannya waktu 1 bulan pada satu akun secara konsisten:
    - Jika akun sedang menggunakan paket Premium, masa aktif (sisa durasi) berkurang 1 bulan. Ketika masa aktif habis (menjadi 0), paket kembali ke Free dengan kuota penuh 1000 karakter dan memulai rangkaian bulan gratis baru (free streak = 0).
    - Jika akun berada pada paket Free, kuota direset menjadi 1000 karakter dan free streak bertambah 1.
    - Setiap menyelesaikan 5 bulan gratis berturut-turut (free streak mencapai 5), rangkaian 5 bulan baru dimulai (free streak kembali 0). Jika kupon tersimpan masih kosong dan total kupon yang pernah diberikan kurang dari 5, akun mendapat 1 kupon aktivasi paket Premium 1 bulan tanpa kedaluwarsa (direpresentasikan dengan nilai kadaluwarsa 0) dan total kupon yang pernah diberikan bertambah 1."""
    if getPaket(akun) == "Premium":
        if getSisaDurasi(akun) - 1 <= 0:
            return makeAccount(
                getCred(akun),
                getSaldo(akun),
                "Free",
                1000,
                getKupon(akun),
                getRiwayatPenggunaan(akun),
                getRiwayatPembelian(akun),
                0,
                0,
                getTotalKupon(akun),
            )
        else:
            return makeAccount(
                getCred(akun),
                getSaldo(akun),
                "Premium",
                100000,
                getKupon(akun),
                getRiwayatPenggunaan(akun),
                getRiwayatPembelian(akun),
                getSisaDurasi(akun) - 1,
                0,
                getTotalKupon(akun),
            )
    else:
        if getFreeStreak(akun) + 1 == 5:
            if IsEmpty(getKupon(akun)) and getTotalKupon(akun) < 5:
                return makeAccount(
                    getCred(akun),
                    getSaldo(akun),
                    "Free",
                    1000,
                    Konsi(getKupon(akun), makeCoupon("Kupon Gratis 1 Bulan", "Premium", 1, 0)),
                    getRiwayatPenggunaan(akun),
                    getRiwayatPembelian(akun),
                    0,
                    0,
                    getTotalKupon(akun) + 1,
                )
            else:
                return makeAccount(
                    getCred(akun),
                    getSaldo(akun),
                    "Free",
                    1000,
                    getKupon(akun),
                    getRiwayatPenggunaan(akun),
                    getRiwayatPembelian(akun),
                    0,
                    0,
                    getTotalKupon(akun),
                )
        else:
            return makeAccount(
                getCred(akun),
                getSaldo(akun),
                "Free",
                1000,
                getKupon(akun),
                getRiwayatPenggunaan(akun),
                getRiwayatPembelian(akun),
                0,
                getFreeStreak(akun) + 1,
                getTotalKupon(akun),
            )

def simulasiBulanAkun(akun: Account, bulan: int) -> Account | str:
    """simulasiBulanAkun(akun, bulan) menyimulasikan berjalannya waktu sebanyak bulan (bulan >= 0) secara bertahap per bulan pada satu akun tanpa menunggu waktu nyata dan tanpa tanggal kalender."""
    if bulan < 0:
        return "Simulasi ditolak: Jumlah bulan simulasi tidak boleh negatif."
    elif bulan == 0:
        return akun
    else:
        return simulasiBulanAkun(simulasiSatuBulanAkun(akun), bulan - 1)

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