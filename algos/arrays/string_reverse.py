def reverseString(s):



   

    start = 0 
    end = len(s)-1
    

    while start < end: 
        hold = s[start]
        s[start] = s[end]
        s[end] = hold
        start += 1
        end  -= 1

    return s


 









s= ["s", "e", "r", "g", "i", "o"]
g =reverseString(s)
print (g)

