from advent_helper import process_intcode
    
def intcode_noun_verb(listInt):
    for i in range(0,100):
        for j in range(0,100):
            tryInt = listInt.copy()
            tryInt[1]=i
            tryInt[2]=j
            result = process_intcode(0,tryInt)
            if result[0] == 19690720:
                return (100*i+j)
    return "No such luck"