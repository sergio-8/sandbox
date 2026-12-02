
def three_sum(nums):
    
    nums.sort()
    
    accumulatore = []
    fisso= 0
    sin = fisso + 1
    des = len(nums)-1

    while fisso < len(nums)-2:
        if fisso > 0 and nums[fisso] == nums[fisso - 1]:
            fisso += 1
            continue

        x = nums[fisso]
        cerca = - x 
        
    
        sin = fisso + 1
        des = len(nums) - 1

        

        while sin < des:
    
            if nums[sin]+nums[des]<cerca:
                sin = sin+1
            
            elif nums[sin]+nums[des]>cerca:
                des = des-1
            
            else:
                
                accumulatore.append([nums[fisso] , nums[sin],nums[des]]) 
                while sin < des and nums[sin] == nums[sin + 1]:
                    sin += 1
                
                while sin < des and nums[des] == nums[des - 1]:
                    des -= 1
                    
                sin +=  1
                des -= 1

        fisso += 1

    print(accumulatore)










nums = [-1,-1,-1,0,1,1,1,2,2]
three_sum(nums)