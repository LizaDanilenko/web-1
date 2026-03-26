def shell_sort(a):
    n = len(a)
    steps = [9, 5, 3, 1] # шаги сортировки
    
    for step in steps: # для каждого шага
        for i in range(step, n): # сортировка вставками с этим шагом
            x = a[i]  # текущий элемент
            j = i   # его позиция
            
            while j >= step and a[j - step] > x:
                a[j] = a[j - step]
                j -= step
            
            a[j] = x
print("Введите числа через пробел:")
a = [int(x) for x in input().split()]
print("До сортировки:", a)
shell_sort(a)
print("После сортировки:", a)