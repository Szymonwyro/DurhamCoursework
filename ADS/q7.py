def Merge4Way(L1,L2,L3,L4):

    lists = [L1,L2,L3,L4]
    indexes = [0,0,0,0]
    merged = []

    while True:
    # find largest element across the available lists, breaks when we find no values

        best = -1
        for i in range(4):
            # check we havent used up all elements in the list we look at
            if indexes[i] < len(lists[i]):
                if best == -1 or lists[i][indexes[i]] > lists[best][indexes[best]]:
                    best = i

        if best == -1:
            break
            
        merged.append(lists[best][indexes[best]])

        indexes[best] += 1

    return merged
   
def Merge4Sort(L):
    if len(L) <= 1:
        return L
    
    elif len(L) == 2:
        L1, L2, L3, L4 = [L[0]], [L[1]], [], []
        return Merge4Way(L1, L2, L3, L4)
    
    elif len(L) == 3:
        L1, L2, L3, L4 = [L[0]], [L[1]], [L[2]], []  
        return Merge4Way(L1, L2, L3, L4)
    
    elif len(L) == 4:
        L1, L2, L3, L4 = [L[0]], [L[1]], [L[2]], [L[3]]
        return Merge4Way(L1, L2, L3, L4)
    
    else:

        # split into 4 sublists with length diff at most 1
        # to achieve diff at most 1, split at even points
        n = len(L)
        a = n //4
        b = (2 * n ) // 4
        c = (3 * n ) // 4

        L1 = Merge4Sort(L[:a])
        L2 = Merge4Sort(L[a:b])
        L3 = Merge4Sort(L[b:c])
        L4 = Merge4Sort(L[c:])

        return Merge4Way(L1, L2, L3, L4) 