def twosum(nums, target):


    seenit={}
    for  ind, val in enumerate(nums):
        cerca= target - val 
        print (cerca, target, val)
        if cerca in seenit:
            return(ind, seenit[cerca])
        
        else:
            seenit[val] = ind


    return -1






#sol = Solution()
nums = [2,4,6,8,10,19]
target = 21
print(twosum(nums, target))