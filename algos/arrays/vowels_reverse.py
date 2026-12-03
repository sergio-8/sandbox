def reverseVowels( s: str) -> str:
    v = set("aeiouAEIOU")
    pen = []
    out = ""

    start = 0
    end = len(s)-1

    for x in range(len(s)):
        
        pen.append(s[x])
    
    
    while start < end:

        if pen[start] not in v:
            start += 1
        elif pen[end] not in v :
            end -= 1

        else:
            #pen[start] in v and pen[end] in v:
            pen[start], pen[end]=  pen[end],pen[start]
            start +=1 
            end -= 1


    #for x in range (len(pen)):
    #    out = out +pen[x]

    s = "".join(pen)


         
        
    
    


    #print(pen)

    return s

s="jigglewiggle"
r = reverseVowels(s)
print(r)