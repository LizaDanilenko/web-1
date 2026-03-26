def bubble_sort(a):
    n = len(a)
    
    for i in range(n):
        for j in range(n - 1, i, -1):
            if a[j - 1] > a[j]:
                a[j - 1], a[j] = a[j], a[j - 1]

print("Введите числа через пробел:")
a = [int(x) for x in input().split()]

print("До сортировки:", a)

bubble_sort(a)

print("После сортировки:", a)