def denmo(coins , ammount):
    coins.sort()
    n = len(coins)
    count = 0
    j = n - 1
    
    while(ammount > 0 and  j >= 0 ):
        if (coins[j] <= ammount):
            ammount = ammount - coins[j]
            count += 1
                    
        else: 
            j = j - 1
    return count  


coins = [1,2,5,10,20,50,100,500]
k =denmo(coins,170)
print(k)
    