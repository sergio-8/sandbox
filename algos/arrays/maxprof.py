
    


def maxProfit(prices):
    
    massimo = 0
    
    start =0 
    end = len(prices)-1
    
    while start < end :
        diff = prices[end]- prices[start]
        
        if diff > massimo:
            massimo = diff
            end -= 1
        
        if end  == start+1 :
            
            start =+1
            end = len(prices)-1 
    
    return massimo
    


    # Replace this placeholder return statement with your code
    