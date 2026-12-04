def merge_lists(nums1, nums2):

    lst = []
    l1 = 0 
    l2 = 0
    r1 = len(nums1)-1
    r2 = len(nums2)-1

    while l1 <= r1 and l2 <= r2:
        if nums1[l1] < nums2[l2]:
            lst.extend([nums1[l1]])
            l1 += 1

        elif nums1[l1] > nums2[l2]:
            lst.extend([nums2[l2]])
            l2 +=1 
        else:
             lst.extend([nums2[l2],nums1[l1]])

        l1 += 1
        l2 += 1

    if l1 > r1:
        lst.extend(nums2[l2:])

    else:
        lst.extend(nums1[l1:])


        

    return lst

nums1 = [10,49,99,110,176]
nums2 = [1,2,4,7,8,12,15,19,24,50,69,80,100]

m= merge_lists(nums1, nums2)
print(m)
