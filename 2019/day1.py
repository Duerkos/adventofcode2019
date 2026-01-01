import numpy as np

def sum_fuel(listMass:list):
    """Fuel required to launch a given module is based on its mass. Specifically,
    to find the fuel required for a module, take its mass, divide by three, round down, and subtract 2.
    For example:
    For a mass of 12, divide by 3 and round down to get 4, then subtract 2 to get 2.
    For a mass of 14, dividing by 3 and rounding down still yields 4, so the fuel required is also 2.
    For a mass of 1969, the fuel required is 654.
    For a mass of 100756, the fuel required is 33583.
    The Fuel Counter-Upper needs to know the total fuel requirement. To find it,
    individually calculate the fuel needed for the mass of each module (your puzzle input),
    then add together all the fuel values.
    >>> list_1 = [12]
    >>> list_2 = [100756]
    >>> sum_fuel(list_1)
    2
    >>> sum_fuel(list_2)
    33583
    """
    sum = 0
    for mass in listMass:
        sum += int(np.floor(mass/3)-2)
    return sum

def sum_recursive_fuel(listMass:list):
    """
    Similar to above but recursive: the result also costs fuel in the same manner until
    we get to a fuel of 0.
    A module of mass 14 requires 2 fuel.
    This fuel requires no further fuel (2 divided by 3 and rounded down is 0,
    which would call for a negative fuel), so the total fuel required is still just 2.
    At first, a module of mass 1969 requires 654 fuel. Then, this fuel requires 216 more fuel (654 / 3 - 2).
    216 then requires 70 more fuel, which requires 21 fuel, which requires 5 fuel,
    which requires no further fuel.
    So, the total fuel required for a module of mass 1969 is 654 + 216 + 70 + 21 + 5 = 966.
    The fuel required by a module of mass 100756 and its fuel is:
    33583 + 11192 + 3728 + 1240 + 411 + 135 + 43 + 12 + 2 = 50346.
    """
    sum = 0
    for mass in listMass:
        sum += calculate_fuel(mass)
    return sum
    
def calculate_fuel(mass:int):
    """
    Single fuel calculation as per above
    >>> calculate_fuel(100756)
    50346
    """
    fuel = int(np.floor(mass/3)-2)
    if fuel <= 0:
        return 0
    else:
        return fuel + calculate_fuel(fuel)