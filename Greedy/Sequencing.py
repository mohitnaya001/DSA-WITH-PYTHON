def Sequencing(price , weights, hours):
    
    n = len(price)
    
    jobs = [(price[i], weights[i], price[i]/weights[i]) for i in range(n)]
    
    for i in range(n):
        for j in range(i+1, n):
            if (jobs[i][2] < jobs[j][2]):
                jobs[i],jobs[j] = jobs[j],jobs[i]
            
    Profit = 0.0
    
    for price , weights, profitPerHours in jobs:
        
        if (hours == 0):
            break

        if (hours >= weights):
            Profit = Profit + price
            hours = hours - weights
        else:
            Profit = Profit + profitPerHours * hours
            hours = 0
    
    print("Total Profit Is=",Profit)
    
price = [100, 80, 150, 200, 120]
weights = [2, 1, 3, 2, 4]
hours = 10

Sequencing(price,weights,hours)