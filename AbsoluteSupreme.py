arr = []
while True:
    k = input()
    if not k: break
    tripl = tuple(map(int, k.split(',')))
    arr.append(tripl)
sort_arr = []
while arr:    
    for i, triplet_1 in enumerate(arr):
        triplet_1_sorted = sorted(triplet_1)
        
        for j, triplet_2 in enumerate(arr):
            triplet_2_sorted = sorted(triplet_2)
            
            if i == j:
                continue    
            if triplet_2_sorted[0] >= triplet_1_sorted[0] and triplet_2_sorted[1] >= triplet_1_sorted[1] and triplet_2_sorted[2] >= triplet_1_sorted[2]:
                if not triplet_1_sorted[0] == triplet_2_sorted[0] or not triplet_1_sorted[1] == triplet_2_sorted[1] or not triplet_1_sorted[2] == triplet_2_sorted[2]:
                    break
        else:
            sort_arr.append(triplet_1)
            del arr[i]
            break
        
for elem in sort_arr:
    print(str(elem[0]) + ', ' + str(elem[1]) + ', ' + str(elem[2]))