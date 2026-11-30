def selectionSort(a):
    n = len(a)
    for i in range(n):
        min = i
        for j in range(i,n):
            if(a[min] < a[j]):
                a[min],a[j] = a[j],a[min]
                
a = [70,60,57,24,3]
selectionSort(a)
print(a)