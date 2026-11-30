def find_min_max(arr, start, end):
    if(start == end):
        return arr[start], arr[end]
    
    if(arr[start] + 1 == arr[end]):
        if(arr[start] < arr[end]):
            return arr[start], arr[end]
        else:
            return arr[end], arr[start]
    
    mid = (start + end)// 2
    min1,max1 = find_min_max(arr, start ,mid)
    min2,max2 = find_min_max(arr, mid+1 , end)
    
    return min(min1,min2) , max(max1,max2)

arr = [500,40,3600,25,52,6,2]

min , max = find_min_max(arr, 0, len(arr)-1)
print("min value =",min)        
print("max value =",max)