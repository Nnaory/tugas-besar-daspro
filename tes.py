# ===========================================================
# DEFINISI DAN SPESIFIKASI TYPE BENTUKAN
# ===========================================================

from list import *

# DEFINISI DAN SPESIFIKASI TYPE BENTUKAN BANTUAN
# type Timestamp = <h, d, m ,y>
#   {<h, d, m, y> adalah catatan waktu (timestamp) dengan jam h, hari d, bulan m, dan tahun y}
type Timestamp = tuple[int, int, int, int]

# type Cred = <usn: string, pw: string>
#   {<usn, pw> adalah kredensial yang terdiri dari username usn dan password pw}
type Cred = tuple[str, str]

# type Coupon = <nama: string, jenis_paket: string, durasi: integer [1, 12], kadaluwarsa: integer [1, 12]>
#   {<nama, jenis_paket, durasi, kadaluwarsa> adalah kupon yang berlaku untuk jenis paket dan durasi tertentu}
type Coupon = tuple[str, str, int, int]

# type UsageHistory = <timestamp: Timestamp, input: string, output: string, kuota_terpakai: real>
#   {<timestamp, input, output, kuota_terpakai> adalah catatan penggunaan pada timestamp tertentu}
type UsageHistory = tuple[Timestamp, str, str, float]

# type PurchaseHistory = <nama_paket: string, timestamp: Timestamp>
#   {<nama_paket, timestamp> adalah catatan pembelian paket pada timestamp tertentu}
# nama paket, timestamp
type PurchaseHistory = tuple[str, Timestamp]

# DEFINISI DAN SPESIFIKASI TYPE BENTUKAN AKUN
# type Account = [Cred, Bal, Pack, Qta, Cop, Hst, Ph]
#   {Account adalah list berisi kredensial, saldo, jenis paket, kuota, daftar kupon, daftar riwayat, dan daftar riwayat pembelian}
type Account = list[Cred, float, str, float, Coupon, UsageHistory, PurchaseHistory]

# type Database = list[Account]
#   {Database adalah list yang setiap elemennya merupakan satu Account}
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
    """getCred(akun) memberikan kredensial Cred dari Account <Cred, Bal, Pack, Qta, Cop, Hst, Ph>"""
    return akun[0]

def getSaldo(akun: Account) -> float:
    """getSaldo(akun) memberikan saldo Bal dari Account <Cred, Bal, Pack, Qta, Cop, Hst, Ph>"""
    return akun[1]

def getPaket(akun: Account) -> str:
    """getPaket(akun) memberikan jenis paket Pack dari Account <Cred, Bal, Pack, Qta, Cop, Hst, Ph>"""
    return akun[2]

def getKuota(akun: Account) -> float:
    """getKuota(akun) memberikan kuota tersedia Qta dari Account <Cred, Bal, Pack, Qta, Cop, Hst, Ph>"""
    return akun[3]

def getKupon(akun: Account) -> list[Coupon]:
    """getKupon(akun) memberikan daftar kupon Cop dari Account <Cred, Bal, Pack, Qta, Cop, Hst, Ph>"""
    return akun[4]

def getRiwayatPenggunaan(akun: Account) -> list[UsageHistory]:
    """getRiwayatPenggunaan(akun) memberikan daftar riwayat Hst dari Account <Cred, Bal, Pack, Qta, Cop, Hst, Ph>"""
    return akun[5]

def getRiwayatPembelian(akun: Account) -> list[PurchaseHistory]:
    """getRiwayatPembelian(akun) memberikan daftar riwayat pembelian Ph dari Account <Cred, Bal, Pack, Qta, Cop, Hst, Ph>"""
    return akun[6]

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
    saldo: float = 0,
    paket: str = "Free",
    kuota: float = 1000,
    kupon: list[Coupon] = [],
    riwayat: list[UsageHistory] = [],
    riwayat_pembelian: list[PurchaseHistory] = [],
) -> Account:
    """makeAccount(cred, saldo, paket, kuota, kupon, riwayat, riwayat_pembelian) membentuk Account sebagai list dari beberapa elemen atau list."""
    return [
        cred,
        saldo,
        paket,
        kuota,
        kupon,
        riwayat,
        riwayat_pembelian
    ]

# ===========================================================
# DEFINISI DAN SPESIFIKASI FUNGSI PREDIKAT
# ===========================================================
def isUsernameAda(akun: Account, database: Database) -> Account | bool:
    """isUsernameAda(akun, database) mencari username secara rekursif dan mengembalikan pesan jika sudah ada (True), atau False jika belum."""
    if IsEmpty(database):
        return False
    elif getUsername(getCred(akun)) == getUsername(getCred(FirstElmt(database))):
        return "Username sudah digunakan, akun gagal dibuat."
    else:
        return isUsernameAda(akun, Tail(database))

    
# ===========================================================
# DEFINISI DAN SPESIFIKASI FUNGSI OPERASI
# ===========================================================


def buyPaketPremium(akun: Account, timestamp: Timestamp) -> Account | str:
    """buyPaketPremium(akun, timestamp) mengembalikan pesan jika Premium sudah aktif atau saldo tidak cukup. Jika berhasil, membeli Premium dan mencatat pembelian beserta timestamp."""
    if getPaket(akun) == "Premium":
        return "Paket premium sudah aktif, tidak dapat membeli lagi. Mohon tunggu durasi paket habis."
    elif getSaldo(akun) < 500000.0:
        return "Saldo anda tidak cukup."
    else:
        return makeAccount(
            getCred(akun),
            getSaldo(akun) - 500000.0,
            "Premium",
            100000.0,
            getKupon(akun),
            getRiwayatPenggunaan(akun),
            Konsi(getRiwayatPembelian(akun), makePurchaseHistory("Premium", timestamp),),
        )

def deletePaketPremium(akun: Account) -> Account | str:
    """deletePaketPremium(akun) mengembalikan pesan jika Premium tidak aktif. Jika aktif, mengubah paket menjadi Free dan kuota menjadi 1000."""
    if getPaket(akun) != "Premium":
        return "Paket premium tidak aktif, tidak dapat dihapus."
    else:
        return makeAccount(
            getCred(akun),
            getSaldo(akun),
            "Free",
            1000.0,
            getKupon(akun),
            getRiwayatPenggunaan(akun),
            getRiwayatPembelian(akun),
        )