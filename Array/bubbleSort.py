def bubbleSort(a):
    n = len(a)
    
    for i in range(n):
        for j in range(n-1-i):
            if(a[j] > a[j+1]):
                a[j],a[j+1] = a[j+1],a[j]
                
a = [70,60,57,24,3]
bubbleSort(a)
print(a)