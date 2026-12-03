def re_move_it(lst):




    start = 0
    end = len(lst)-1


    while start < len(lst):
        if lst[start] % 2 == 0 :
            lst.pop(start)
        
        else:
            start += 1

    return lst 


#lst = [ 1, 3, 5,6,23, 24, 25, 45, 67, 68, 98]

lst = [0,20, 41]
s=re_move_it(lst)
print(s)
