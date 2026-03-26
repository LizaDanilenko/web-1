A = [1, 3, 5, 6, 9, 8,]  #массивы
B = [2, 3, 4, 9] 
n = len(A) #считаем длину(делаем список)
m = len(B)
print("A:", A)
print("B:", B)
print("n =", n, "m =", m)

for i in range(n, n + m):
    A.append(B[i - n])  # к а присваиваем нужный элемент b

l = n + m  # длина всего
print(" A =", A, "l =", l)


for i in range(l):
    for j in range(i + 1, l):
        if A[j] == A[i]: #сравниваем эл-ты
            for j1 in range(j + 1, l):# сдвигаем элементы
                A[j1 - 1] = A[j1]
            l -= 1  #уменьшаем длину на 1
            break

# Обрезаем массив до длины l
A = A[:l]

print("A&B", A)
print("длина l =", l)