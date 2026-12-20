def kthElemtnt(arr,k):
    n = len(arr)
    arr.sort()
    
    if (k < 1 or k > n):
        return None
    index = n-k 
    return arr[index]

arr = [35,4,32,2,3,6,42]
print(kthElemtnt(arr,10))