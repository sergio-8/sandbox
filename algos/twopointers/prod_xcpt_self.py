from _frozen_importlib_external import AppleFrameworkLoader
import math
def productExceptSelf(nums):

    sx = [] 
    dx = []
    out = []
    def tot(sv, dx):
         n = math.prod(sx) * math.prod(dx)
         return n
    
    for x in range(len(nums)):

        
        sx = nums[:x]
        
        dx = nums[x+1:]     

        if x == 0:
            sx= [1]
            out.append(tot(sx,dx))
            x += 1


        elif x == len(nums)-1:
            dx = [1]
            out.append(tot(sx,dx))
            x += 1


        else:
            out.append(tot(sx,dx))
            x +=1 






    return out


nums= [5,-1,2,-3,4]
p = productExceptSelf(nums)
print(p) 