def straight_insertion_sort(a):
    n = len(a)
    for i in range(1, n): 
        x = a[i]           #сохраняем текущий элемент
        j = i - 1          # начинаем сравнение с предыдущим
    
        while j >= 0 and x < a[j]:
            a[j + 1] = a[j]   #сдвигаем
            j -= 1      # переходим к след
        
        a[j + 1] = x       # в нужное место вставляем элемент
a = [5, 2, 4, 6, 1, 3, 17, 44, 90, 56]
print("До сортировки:", a)

straight_insertion_sort(a)

print("После сортировки:", a)