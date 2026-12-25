def maxProfit(prices):

    massimo = 0

    start = 0
    starto = start+1 

    end = len(prices)-1


    while start <= end-1:

        delta = prices[starto] - prices[start]

        if delta > massimo:
            
            massimo = delta 

        starto += 1

        if starto > end:

            start +=1
            starto = start+1 

    return massimo   


lista= [5,2,8,12,17]

P = maxProfit(lista)

print(P)