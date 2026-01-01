def show_progress_bar(number, max_value, update_percentage, step):
    import sys
    
    progress = (number / max_value) * 100

    if (number % update_percentage < step):
        increments = int(progress // (100 / 20))  # 20 parts of the bar
        bar = '[' + '=' * increments + ' ' * (20 - increments) + ']'
        sys.stdout.write(f'\r{bar} {progress:.0f}%')
        sys.stdout.flush()
        
def get_char_matrix(route):
    with open(route) as f:
        matrix =[]
        for line in f.readlines():
            matrix.append(list(char for char in line.rstrip('\n')))
        return matrix

def route(year, name):
    return "../data/aoc"+year+"/"+name+".txt"

def read_line_file(year, name, input_type="str"):
    file=  open(route(year, name),"r")
    output = []
    for line in file:
        if input_type == "int":
            output.append(int(line))
        elif input_type == "float":
            output.append(float(line))
        elif input_type == "list":
            output.append(line.split(sep= ","))
        elif input_type == "list_int":
            output.append([int(x) for x in line.split(sep= ",")])
        else:
            output.append(str(line.rstrip("\n")))
    return output

def read_intcode(name):
    file = open(route("2019", "opcode-2"), "r")
    codes = file.readline().split(",")
    return [int(code) for code in codes]

def process_intcode(position, listInt):
    """
    Maybe it's easier to read this https://adventofcode.com/2019/day/2
    >>> process_intcode(0, [1,0,0,3,99])
    [1, 0, 0, 2, 99]
    """
    opcode = listInt[position] % 100
    mode_1 = bool(int(listInt[position] / 100) % 10)
    mode_2 = bool(int(listInt[position] / 1000) % 10)
    mode_3 = bool(int(listInt[position] / 10000) % 10)
    match opcode:
        case 1:
            listInt[listInt[position+3]] = listInt[listInt[position+1]]+ listInt[listInt[position+2]]
            return process_intcode(position+4, listInt)
        case 2:
            #multiply
            listInt[listInt[position+3]] = listInt[listInt[position+1]] * listInt[listInt[position+2]]
            return process_intcode(position+4, listInt)
        case 3:
            return None
        case 99:
            return listInt
        case _:
            return None