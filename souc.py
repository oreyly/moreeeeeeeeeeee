def DaC(pole: list[int]):
    if(len(pole) == 1):
        return pole[0]
    
    if(len(pole)%2 == 1):
        return max(DaC(pole[:-2]), pole[-1])
    else:
        return max(DaC(pole[0:int(len(pole)/2)]),DaC(pole[int(len(pole)/2):]))

def Duzna(pole:list[float]):
    p = sorted(pole)
    m = abs(p[0])-abs()
    for i in range(1, len(p)):
        pass

def StavMax(predek: list[int], bok: list[int]):
    x = 0
    vysx = []
    vysn = []
    p = {i:predek.count(i) for i in predek}
    b = {i:bok.count(i) for i in bok}
    
    souc = 0
    
    for k in set().union(p.keys(), b.keys()):
        if(k not in p):
            souc += k * b[k]
        elif(k not in b):
            souc += k * p[k]
        else:
            souc += max(p[k], b[k])*k
    
    for b in bok:
        vysx.append([min(predek[i], b) for i in range(len(bok))])
    
    print(vysx)
    print("Max: " + str(sum([sum(i) for i in zip(*vysx)])))
    print("Min: " + str(souc))

print(StavMax([2,0,3,1], [1,1,2,3]))
print(StavMax([3,2,0,2],[3,3,3,2]))

print(DaC([1,2,8,4,10]))


