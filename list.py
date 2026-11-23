# DEFINISI DAN SPESIFIKASI TYPE
# Konstruktor menambahkan elemen di awal, notasi prefix
# type List : [] atau [e o List]
# Konstrktor menambahkan elemen di akhir, notasi postfix
# type List : [] atau [List o e]



# DEFINISI DAN SPESIFIKASI KONSTRUKTOR
# Konso : elemen, List -> List
#   {Konso(e, L) menghasilkan sebuah list dari e (sebuah elemen) dan L (list), dengan e sebagai elemen pertama dari L.
# Realiasi:
def Konso(e, L):
    return [e] + L

print(Konso(0, [1, 2]))
print(Konso("a", ["b", "c"]))

# Konsi : elemen, List -> List
#   {Konsi(L, e) menghasilkan sebuah list dari L (list) dan e (sebuah elemen), dengan e sebagai elemen terakhir dari L.
# Realiasi:
def Konsi(L, e):
    return L + [e]

print(Konsi([1, 2], 3))
print(Konsi(["a"], "b"))


# DEFINISI DAN SPESIFIKASI SELEKTOR
# FirstELmt : List -> elemen
#   {FirstElmt(L) menghasilkan elemen pertama dari L.
# Realisasi:
def FirstElmt(L):
    return L[0]

print(FirstElmt([1, 2, 3]))
print(FirstElmt(["a", "b"]))

# LastElmt : List -> elemen
#   {LastElmt(L) menghasilkan elemen terakhir dari L.
# Realisasi:
def LastElmt(L):
    return L[-1]

print(LastElmt([1, 2, 3]))
print(LastElmt(["a", "b"]))

# Head(L) : List tidak kosong -> List
#   {Head(L) menghasilkan list tanpa elemen terakhir dari L.
# Realisasi:
def Head(L):
    return L[:-1]

print(Head([1, 2, 3]))
print(Head(["a", "b"]))

# Tail(L) : List tidak kosong -> List
#   {Tail(L) menghasilkan list tanpa elemen pertama dari L.
# Realisasi:
def Tail(L):
    return L[1:]

print(Tail([1, 2, 3]))
print(Tail(["a", "b"]))


# IsEmpty(L) : List -> boolean
#   {IsEmpty(L) menghasilkan true jika L kosong, false jika L tidak kosong.
# Realisasi:
def IsEmpty(L):
    return L == []

print(IsEmpty([]))
print(IsEmpty([1]))


# IsOneElmt(L) : List -> boolean    
#   {IsOneElmt(L) menghasilkan true jika L hanya memiliki tepat satu elemen.
def IsOneElmt(L):
    if IsEmpty(L):
        return False
    else:
        return IsEmpty(Tail(L))

print(IsOneElmt([5]))
print(IsOneElmt([5, 6]))


# DEFINISI DAN SPESIFIKASI FUNGSI YANG MENGOPERASIKAN LIST
# NbElmt(L) : List -> integer
#   {NbElmt(L) menghasilkan banyaknya elemen list L.
# Realisasi:
def NbElmt(L):
    if IsEmpty(L):
        return 0
    else:
        return 1 + NbElmt(Tail(L))

print(NbElmt([]))
print(NbElmt([1, 2, 3]))

    # --------------------Tugas Latihan--------------------
# ElmtKeN: integer ≥ 1, List -> elemen
# {ElmtKeN(N, L) menghasilkan elemen ke-N dari list L.}
def ElmtKeN(N, L):
    if N == 1:
        return FirstElmt(L)
    else:
        return ElmtKeN(N-1, Tail(L))

print(ElmtKeN(1, ["a", "b", "c"]))
print(ElmtKeN(3, [10, 20, 30]))



# IsMember: elemen, List -> boolean
# {IsMember(X, L) bernilai True apabila X merupakan elemen dari List.}
def IsMember(X, L):
    if IsEmpty(L):
        return False
    elif X == FirstElmt(L):
        return True
    else:
        return IsMember(X, Tail(L))

print(IsMember(2, [1, 2, 3]))
print(IsMember(4, [1, 2, 3]))




# Copy: List -> List
# {Copy(L) menghasilkan List yang identik dengan list asal.}
def Copy(L):
    if IsEmpty(L):
        return []
    else:
        return Konso(FirstElmt(L), Copy(Tail(L)))

print(Copy([]))
print(Copy([1, 2, 3]))


# Inverse: List -> List
# {Inverse(L) menghasilkan list L yang dibalik, yaitu yang urutan elemennya adalah kebalikan dari list awal.}
def Inverse(L):
    if IsEmpty(L):
        return []
    else:
        return Konsi(Inverse(Tail(L)), FirstElmt(L))

print(Inverse([]))
print(Inverse([1, 2, 3]))



# Konkat: 2 List -> List
# {Konkat(L1, L2) menghasilkan List yang merupakan hasil konkatenasi list L1 dan L2.}
def Konkat(L1, L2):
    if L1 == []:
        return L2
    else:
        return Konso(FirstElmt(L1), Konkat(Tail(L1), L2))

print(Konkat([1, 2], [3, 4]))
print(Konkat([], ["a", "b"]))



# SumElmt(L): List of integer -> integer
# {SumElmt(L) menghasilkan bilangan bulat yang merupakan jumlah nilai dari seluruh elemen L.}
def SumElmt(L):
    if IsEmpty(L):
        return 0
    else:
        return FirstElmt(L) + SumElmt(Tail(L))

print(SumElmt([]))
print(SumElmt([1, 2, 3, 4]))


# AvgElmt(L): List of integer -> real
# {AvgElmt(L) menghasilkan bilangan riil yang merupakan rata-rata # nilai dari seluruh elemen L.}
def AvgElmt(L):
    if NbElmt(L) == 0:
        return 0
    else:
        return SumElmt(L) / NbElmt(L)

print(AvgElmt([]))
print(AvgElmt([2, 4, 6]))


# MaxElmt(L): List of integer -> integer
# {MaxElmt(L) mengembalikan elemen dengan nilai maksimum dari list L.}
def MaxElmt(L):
    if IsOneElmt(L): 
        return FirstElmt(L)
    else:
        if FirstElmt(L) >= MaxElmt(Tail(L)):
            return FirstElmt(L)
        else:
            return MaxElmt(Tail(L))

print(MaxElmt([3]))
print(MaxElmt([2, 9, 4, 7]))


# MaxNB: List of integer tidak kosong -> (integer, integer)
# {MaxNB(L) menghasilkan tipe bentukan yang berisikan bilangan maksimum pada list L dan seberapa banyak bilangan itu muncul di dalam list.}
def MaxNB(L):
    if IsOneElmt(L):
        return (FirstElmt(L), 1)
    else:
        max_tail, jumlah_tail = MaxNB(Tail(L))
        if FirstElmt(L) > max_tail:
            return (FirstElmt(L), 1)
        elif FirstElmt(L) == max_tail:
            return (max_tail, jumlah_tail + 1)
        else:
            return (max_tail, jumlah_tail)

print(MaxNB([5]))
print(MaxNB([3, 7, 7, 2]))

# AddList: 2 List of integer -> List
# {AddList(L1, L2) menghasilkan list baru yang setiap elemennya adalah hasil penjumlahan setiap elemen di L1 dan L2 pada posisi yang sama.}
def AddList(L1, L2):
    if IsEmpty(L1):
        return []
    else:
        return Konso(FirstElmt(L1) + FirstElmt(L2), AddList(Tail(L1), Tail(L2)))

print(AddList([1, 2, 3], [4, 5, 6]))
print(AddList([10, 20], [1, 2]))



# IsPalindrom: List of character -> boolean
# {IsPalindrom(L) bernilai True jika L merupakan kata palindrom, yakni kata yang sama jika dibaca dari kiri atau kanan.}
def IsPalindrom(L):
    return L == Inverse(L)

print(IsPalindrom(["k", "a", "k"]))
print(IsPalindrom(["b", "a", "i"]))



# IsEqual: 2 List -> boolean
# {IsEqual(L1,L2) true jika dan hanya jika kedua list sama, yaitu setiap elemen dan urutan kemunculannya sama}
def IsEqual(L1, L2):
    if IsEmpty(L1) or IsEmpty(L2):
        return IsEmpty(L1) and IsEmpty(L2)
    else:
        return FirstElmt(L1) == FirstElmt(L2) and IsEqual(Tail(L1), Tail(L2))

print(IsEqual([1, 2, 3], [1, 2, 3]))
print(IsEqual([1, 2], [1, 2, 3]))


# MinElmt: List of integer (tidak kosong) -> integer
# {MinElmt(L) mengembalikan elemen dengan nilai minimum dari list L.}
def MinElmt(L):
    if IsOneElmt(L): 
        return FirstElmt(L)
    else:
        if FirstElmt(L) <= MinElmt(Tail(L)):
            return FirstElmt(L)
        else:
            return MinElmt(Tail(L))

print(MinElmt([5]))
print(MinElmt([8, 2, 6, 1]))


# CountN: character, list of character -> integer
# {CountN(C, T) menghasilkan banyaknya kemunculan karakter C pada list of character (T)}
def CountN(C, T):
    if IsEmpty(T):
        return 0
    else:
        if C == FirstElmt(T):
            return 1 + CountN(C, Tail(T))
        else:
            return 0 + CountN(C, Tail(T))

print(CountN("a", ["a", "b", "a", "c"]))
print(CountN("z", ["a", "b", "a"]))


# Atleast: integer > 0, character, list of character -> boolean
# {Atleast (N,C,T) benar, jika karakter C minimal muncul N kali pada list of character (T)}
def Atleast(N, C, T):
    return N <= CountN(C, T)

print(Atleast(2, "a", ["a", "b", "a"]))
print(Atleast(3, "a", ["a", "b", "a"]))



# IsXElmtKeN : elemen, integer ≥ 1, List (tidak kosong) -> boolean
# {IsXElmtKeN(X, N, L) true jika X adalah elemen ke-N list L dan N tidak melebihi banyaknya elemen list, false jika tidak}
def IsXElmtKeN(X, N, L):
    if N < 1 or N > NbElmt(L):
        return False
    else:
        return X == ElmtKeN(N, L)

print(IsXElmtKeN("b", 2, ["a", "b", "c"]))
print(IsXElmtKeN("a", 3, ["a", "b", "c"]))


# DelFirstElmt: List of integer (tidak kosong) -> List of integer
# DelFirstElmt(Li) mengembalikan list L tanpa elemen pertamanya. kondisi: List L tidak kosong.}
def DelFirstElmt(L):
    return Tail(L)

print(DelFirstElmt([1, 2, 3]))
print(DelFirstElmt([9]))



# MultiRember: elemen, List -> List
# {MultiRember(X, L) menghapus seluruh kemunculan elemen X dari list L.}
def MultiRember(X, L):
    if IsEmpty(L):
        return []
    else:
        if X == FirstElmt(L):
            return MultiRember(X, DelFirstElmt(L))
        else:
            return Konso(FirstElmt(L), MultiRember(X, Tail(L)))

print(MultiRember(2, [1, 2, 3, 2, 4]))
print(MultiRember("x", ["a", "x", "b"]))



# CountGenap: List of Integer -> integer
# {CountGenap(L) menghasilkan banyaknya elemen bernilai genap dalam list L.}
def CountGenap(L):
    if IsEmpty(L):
        return 0
    else:
        if FirstElmt(L) % 2 == 0:
            return 1 + (CountGenap(Tail(L)))
        else:
            return 0 + (CountGenap(Tail(L)))
        
print(CountGenap([]))
print(CountGenap([1, 2, 3, 4, 6]))


# IndexOf: integer, list of integer -> integer
# {IndexOf(X, L) menghasilkan indeks (dimulai dari 0) kemunculan pertama X di list L. Jika X tidak ada di L, hasilnya -1
def IndexOf(X, L):
    if IsEmpty(L):
        return -1
    else:
        if FirstElmt(L) == X:
            return 0
        else:
            index = IndexOf(X, Tail(L))
            if index == -1:
                return -1
            else:
                return 1 + index

print(IndexOf(30, [10, 20, 30, 40]))
print(IndexOf(5, [10, 20, 30]))
