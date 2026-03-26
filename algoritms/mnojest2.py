A = [1, 3, 5, 8, 34, 89, 100]
B = [2, 3, 4, 45, 34, 78, 299]
C = []
i, j = 0, 0

while i < len(A) and j < len(B):
    if A[i] < B[j]:
        C.append(A[i])
        i += 1
    elif A[i] > B[j]:
        C.append(B[j])
        j += 1
    else:  # равны
        C.append(A[i])
        i += 1
        j += 1

# добавляем остатки
C.extend(A[i:])
C.extend(B[j:])

print("C =", C)