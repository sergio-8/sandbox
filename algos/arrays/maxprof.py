def maxProfit(prices):
    
    massimo = 0
    
    start =0 
    end = len(prices)-1
    
    sx= 0
    for x in range(len(prices)) :
        dx = x + 1 
        while dx <= end and prices[x] < prices[dx] :  
            
            diff = prices[x] - prices[dx]  
            if diff > massimo:
                massimo = diff
                dx +=1 
            else:
                dx += 1 
    
    return massimo     
        
    





    # Replace this placeholder return statement with your code
    