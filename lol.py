from list import *

# DEFINISI DAN SPESIFIKASI PREDIKAT KHUSUS LIST

# isEmpty: List of List -> boolean
#   {isEmpty(S) benar jika S adalah list of list kosong.}
# Realisasi:
def isEmpty(S: list[list])-> bool:
    return S == []

# isAtom: List of List -> boolean
#   {isAtom(S) benar jika S adalah sebuah atom/elemen tunggal.}
# Realisasi:
def isAtom(S: list[list])-> bool:
    return type(S) != list

# isList: List of List -> boolean
#   {isList(S) benar jika S adalah sebuah list.}
# Realisasi:
def isList(S: list[list])-> bool:
    return type(S) == list



# DEFINISI DAN SPESIFIKASI KONSTRUKTOR
# konsLo: List, List of List -> List of List
#   {konsLo(L, S) membentuk list baru dengan list (L) sebagai elemen pertama list of list (S).}
# Realisasi:
def konsLo(L: list, S : list[list])-> list[list]:
    return [L] + S

# konsLi: List of List, List -> List of List
#   {konsLi(S, L) membentuk list baru dengan list (L) sebagai elemen terakhir list of list (S).}
# Realisasi:
def konsLi(S : list[list], L: list)-> list[list]:
    return S + [L]



# DEFINISI DAN SPESIFIKASI SELEKTOR
# firstList: List of List tidak kosong -> List
#   {firstList(S) menghasilkan elemen pertama list (mungkin sebuah list atau atom).}
# Realisasi:
def firstList(S: list[list])-> list:
    return S[0]

# lastList: List of List tidak kosong -> List
#   {lastList(S) menghasilkan elemen terakhir list(mungkin sebuah list atau atom).}
# Realisasi:
def lastList(S : list[list])-> list:
    return S[-1]

# tailList: List of List tidak kosong -> List of List
#   {tailList(S) menghasilkan sisa list of list S tanpa elemen pertamanya.}
# Realisasi:
def tailList(S : list[list])-> list[list]:
    return S[1:]

# headList: List of List tidak kosong -> List of List
#   {headList(S) menghasilkan sisa list of list S tanpa elemen terakhirnya.}
# Realisasi:
def headList(S: list[list])-> list[list]:
    return S[:-1]



# DEFINISI DAN SPESIFIKASI FUNGSI YANG MENGOPERASIKAN LIST

# IsMemberLS: List, List of List -> boolean
#   {IsMemberLS(L, S) mengembalikan True jika list L ada di dalam list of list S}
# # Realisasi:
def IsMemberLS(L: list, S : list[list])-> bool:
    if isEmpty(S):
        return False
    elif isAtom(firstList(S)):
        return IsMemberLS(L, tailList(S))
    elif isList(firstList(S)):
        if IsEqual(firstList(S), L): # IsEqual dari modul List sebelumnya
            return True
        else:
            return IsMemberLS(L, tailList(S))

# IsEqS: 2 List of List -> boolean
# {IsEqS(S1, S2) bernilai True jika S1 memiliki elemen dengan nilai dan urutan yang sama dengan S2.}
# Realisasi:
def isEqS(S1: list[list], S2: list[list])-> bool:
    if isEmpty(S1) and isEmpty(S2):
        return True
    elif isEmpty(S1) or isEmpty(S2):
        return False
    else:
        if isAtom(firstList(S1)) and isAtom(firstList(S2)):
            if firstList(S1) == firstList(S2):
                return isEqS(tailList(S1), tailList(S2))
            else:
                return False
        elif isList(firstList(S1)) and isList(firstList(S2)):
            return isEqS(firstList(S1), firstList(S2)) and isEqS(tailList(S1), tailList(S2))
        else:
            return False

# --------------------Tugas Latihan--------------------
# IsMemberS: elemen, list of list -> boolean
# {IsMemberS(x,S) mengembalikan true jika elemen x ada di dalam list of list S.}
# Realisasi:
def IsMemberS(x, S: list[list]) -> bool:
    if isEmpty(S):
        return False
    elif isAtom(firstList(S)):
        if firstList(S) == x:
            return True
        else:
            return IsMemberS(x, tailList(S))
    else:
        return IsMemberS(x, firstList(S)) or IsMemberS(x, tailList(S))


# Aplikasi:
print(IsMemberS(3, []))  # False
print(IsMemberS(3, [2, 4, 3, [1], [4,5]]))  # True
print(IsMemberS(3, [2, 4, 7, [1], [3,5]]))  # True


# RemberList: elemen, List of List -> List of List
# {RemberList(x,S) menghapus semua elemen x yang ada di list of list S.}
# Realisasi:
def RemberList(x, S: list[list]) -> list[list]:
    if isEmpty(S):
        return []
    elif isList(firstList(S)):
        return konsLo(RemberList(x, firstList(S)), RemberList(x, tailList(S)))
    else:
        if firstList(S) == x:
            return RemberList(x, tailList(S))
        else:
            return konsLo(firstList(S), RemberList(x, tailList(S)))

# Aplikasi:
print(RemberList(3, [])) # []
print(RemberList(3, [4, 3, [2,4], 3])) # [4, [2,4]]
print(RemberList(3, [2, 4, [3,6,9], 5, 3])) # [2, 4, [6,9], 5]

# MaxLOL: List of List -> elemen
# {MaxLOL(S) mengembalikan elemen maksimum di dalam list of list S.}
# Realisasi:
def MaxLOL(S: list[list]):
    if IsOneElmt(S):
        if isAtom(firstList(S)):
            return firstList(S)
        else:
            return MaxLOL(firstList(S))
    else:
        if isAtom(firstList(S)):
            if firstList(S) >= MaxLOL(tailList(S)):
                return firstList(S)
            else:
                return MaxLOL(tailList(S))
        else:
            if MaxLOL(firstList(S)) >= MaxLOL(tailList(S)):
                return MaxLOL(firstList(S))
            else:
                return MaxLOL(tailList(S))


# Aplikasi:
print(MaxLOL([4, 5, 6, [8,9,10], [12,0], 8])) # 12
print(MaxLOL([4, 15, 6, [8,9,10], [12,0], 8])) # 15

# NBElmtAtom: List of List -> integer
# {NBElmtAtom(S) mengembalikan banyaknya elemen list of list S yang berupa atom.
# Realisasi:
def NBElmtAtom(S: list[list]) -> int:
    if isEmpty(S):
        return 0
    else:
        if isAtom(firstList(S)):
            return 1 + NBElmtAtom(tailList(S))
        else:
            return NBElmtAtom(tailList(S))
# Aplikasi:
print(NBElmtAtom([4, 5, 6, [8, 9, 10], [12, 0], 8])) # 4
print(NBElmtAtom([4, 15, 6, [8, 9], 10, [12], 8])) # 5
print(NBElmtAtom([[8, 9, 10]])) # 0


# NBElmtList: List of List -> integer
# {NBElmtList(S) mengembalikan banyaknya elemen list of list S yang berupa list.}
# Realisasi:
def NBElmtList(S):
    if isEmpty(S):
        return 0
    else:
        if isList(firstList(S)):
            return 1 + NBElmtList(tailList(S))
        else:
            return NBElmtList(tailList(S))
# Aplikasi:
print(NBElmtList([4, 5, 6, [8, 9, 10], [12, 0], 8])) # 2
print(NBElmtList([[4, 15], 6, [8, 9], 10, [12], 8])) # 3
print(NBElmtList([[8, 9, 10]])) # 1


# SumLoL: List of List -> integer
# {SumLoL(S) mengembalikan jumlah semua elemen dalam list of list S.}
# Contoh aplikasi:
# Realisasi:
def SumLoL(S: list[list]) -> int:
    if isEmpty(S):
        return 0
    else:
        if isList(firstList(S)):
            return SumLoL(firstList(S)) + SumLoL(tailList(S))
        else:
            return firstList(S) + SumLoL(tailList(S))

# Aplikasi:
print(SumLoL([[]])) # 0
print(SumLoL([4, 5, 6, [2, 3, 1]])) # 21
print(SumLoL([[2, 3, 4]])) # 9

# MaxNBElmtList: List of List -> integer
# {MaxNBElmtList(S) mengembalikan banyaknya elemen list maksimum yang ada pada list of list S.}
# Realisasi:
def MaxNBElmtList(S: list[list]) -> int:
    if isEmpty(S):
        return 0
    else:
        if isList(firstList(S)):
            if NbElmt(firstList(S)) >= MaxNBElmtList(tailList(S)):
                return NbElmt(firstList(S))
            else:
                return MaxNBElmtList(tailList(S))
        else:
            return MaxNBElmtList(tailList(S))
        
# Aplikasi:
print(MaxNBElmtList([[4,5,6,7], [8,9,10], [12,0], 8])) # 4
print(MaxNBElmtList([[4,15], 6, [8, 9], 10, [12], 8])) # 2
print(MaxNBElmtList([8, 9, 10])) # 0


# MaxSumElmt: List of List -> integer
# {MaxSumElmt(S) mengembalikan elemen maksimum pada list of list S;
# Jika elemen berupa list, maka dihitung sum dari elemen dalam list tersebut;
# Jika elemen berupa atom, maka nilainya adalah elemen tersebut.}
def MaxSumElmt(S: list[list]) -> int:
    if isEmpty(S):
        return 0
    else:
        if isList(firstList(S)):
            if SumLoL(firstList(S)) >= MaxSumElmt(tailList(S)):
                return SumLoL(firstList(S))
            else:
                return MaxSumElmt(tailList(S))
        else:
            if firstList(S) >= MaxSumElmt(tailList(S)):
                return firstList(S)
            else:
                return MaxSumElmt(tailList(S))
# Aplikasi:
print(MaxSumElmt([[1, 2], 9, [4, 5, 6], 8])) # 15
print(MaxSumElmt([[1, 2], 90, [4, 5, 6], 8])) # 90
print(MaxSumElmt([8, 9, 10])) # 10
print(MaxSumElmt([[8, 9, 10]])) # 27