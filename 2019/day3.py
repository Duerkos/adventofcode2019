import pandas as pd
import plotly.express as px

def get_vortices(lines:list[pd.DataFrame]):
    #this work for just two but should be iterable
    all_lines = pd.merge(lines[0],lines[1], how="inner", on=["x","y"])
    return all_lines

def get_closest_vortice(lines:list[pd.DataFrame]):
    """
    >>> wire_1 = ["U7","R6","D4","L4"]
    >>> wire_2 = ["R8","U5","L5","D3"]
    >>> get_closest_vortice([get_coordinates_wire(wire_1, 1), get_coordinates_wire(wire_2, 2)])
    x           3
    y           3
    steps_x    20
    id_x        1
    steps_y    20
    id_y        2
    sum         6
    Name: 2, dtype: int64
    """
    vortices = get_vortices(lines)
    vortices["sum"] = vortices["x"].abs() + vortices["y"].abs()
    vortices.sort_values(by="sum", ascending=True, inplace=True)
    return vortices.iloc[1]

def get_shortest_steps_vortice(lines:list[pd.DataFrame]):
    """
    >>> wire_1 = ["U7","R6","D4","L4"]
    >>> wire_2 = ["R8","U5","L5","D3"]
    >>> get_shortest_steps_vortice([get_coordinates_wire(wire_1, 1), get_coordinates_wire(wire_2, 2)])
    x             6
    y             5
    steps_x      15
    id_x          1
    steps_y      15
    id_y          2
    steps_sum    30
    Name: 1, dtype: int64
    """
    vortices = get_vortices(lines)
    #steps_x is steps_df1 really not good naming
    vortices["steps_sum"] = vortices["steps_x"] + vortices["steps_y"]
    vortices.sort_values(by="steps_sum", ascending=True, inplace=True)
    return vortices.iloc[1]
        
def get_coordinates_wire(wire, id):
    """
    >>> wire = ["U7","R6","D4","L4"]
    >>> print(get_coordinates_wire(wire,1).to_string(index=False))
     x  y  steps  id
     0  0      0   1
     0  1      1   1
     0  2      2   1
     0  3      3   1
     0  4      4   1
     0  5      5   1
     0  6      6   1
     0  7      7   1
     1  7      8   1
     2  7      9   1
     3  7     10   1
     4  7     11   1
     5  7     12   1
     6  7     13   1
     6  6     14   1
     6  5     15   1
     6  4     16   1
     6  3     17   1
     5  3     18   1
     4  3     19   1
     3  3     20   1
     2  3     21   1
    """
    x = [0]
    y = [0]
    steps = [0]
    for move in wire:
        for step in range(0, int(move[1:])):
            steps.append(steps[-1]+1)
        match move[0]:
            case "R":
                for x_move in range(0, int(move[1:])):
                    x.append(x[-1]+1)
                    y.append(y[-1])
            case "L":
                for x_move in range(0, int(move[1:])):
                    x.append(x[-1]-1)
                    y.append(y[-1])
            case "U":
                for y_move in range(0, int(move[1:])):
                    x.append(x[-1])
                    y.append(y[-1]+1)
            case "D":
                for y_move in range(0, int(move[1:])):
                    x.append(x[-1])
                    y.append(y[-1]-1)
    return pd.DataFrame({"x":x, "y": y, "steps":steps, "id":[id]*len(x)})