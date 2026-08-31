import numpy as np

# Array
A = np.array([[1,2,3],
              [4,5,6]])

print("Matriks A:")
print(f"{A}\n")

# Transpose 
B = np.transpose(A) # transpose

print("Transpose Matriks A (A.T):")
print(f"{B}\n")

# Partition
# Ini pakai slicing manual A[baris, kolom]
E1 = A[:, 1:]    # semua baris, kolom indeks 1 ke kanan
E2 = A[0, :]     # baris pertama
E3 = A[0:2, 0:2] # baris 0-1, kolom 0-1

print("Partisi Matriks A:")
print(E1)
print("Semua baris, kolom indeks 1 ke kanan\n")
print(E2)
print("Baris pertama\n")
print(E3)
print("Baris 0-1, kolom 0-1\n")

# Gabungan
C = np.array([[7,8,9],
              [10,11,12]])

vertical = np.vstack((A, C)) # stack
horizontal = np.hstack((A, C)) # augmented

print("Gabungan Matriks A dan C:")
print(vertical)
print("Vertical (Stack)\n")
print(horizontal)
print("Horizontal (Augmented)\n")