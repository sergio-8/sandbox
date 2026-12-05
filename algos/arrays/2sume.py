def find_sum(nums, k):
    
    seen = []
    ecco=[]
    start = 0 
    
    #seen.append(start)
    #start +=1
    while start < len(nums):
        
        cerca = k - nums[start]
        if cerca in seen:
            ecco.extend([nums[start],cerca])
            return ecco
        else:
            seen.append(nums[start])
            start +=1
    
    # Replace this placeholder return statement with your code
    return ecco

nums= [2,4,6,8,10,19]
k= 21

print(find_sum(nums,k))