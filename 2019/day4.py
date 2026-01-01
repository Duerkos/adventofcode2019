import numpy as np

def build_list_ascending(length=2):
    """
    >>> build_list_ascending()
    ['11', '12', '13', '14', '15', '16', '17', '18', '19', '22', '23', '24', '25', '26', '27', '28', '29', '33', '34', '35', '36', '37', '38', '39', '44', '45', '46', '47', '48', '49', '55', '56', '57', '58', '59', '66', '67', '68', '69', '77', '78', '79', '88', '89', '99']
    """
    number_list = ["1","2","3","4","5","6","7","8","9"]
    while len(number_list[0])<length:
        number = number_list.pop(0)
        for digit in range(int(number[-1]),10):
            number_list.append(number+str(digit))
    return number_list  
        
def get_filtered_numbers(number_list,range_start,range_end,just_two_consecutive=False):
    """
    >>> number_list = build_list_ascending(length=3)
    >>> get_filtered_numbers(number_list,0,445)
    ['111', '112', '113', '114', '115', '116', '117', '118', '119', '122', '133', '144', '155', '166', '177', '188', '199', '222', '223', '224', '225', '226', '227', '228', '229', '233', '244', '255', '266', '277', '288', '299', '333', '334', '335', '336', '337', '338', '339', '344', '355', '366', '377', '388', '399', '444']
    >>> get_filtered_numbers(number_list,0,445,True)
    ['112', '113', '114', '115', '116', '117', '118', '119', '122', '133', '144', '155', '166', '177', '188', '199', '223', '224', '225', '226', '227', '228', '229', '233', '244', '255', '266', '277', '288', '299', '334', '335', '336', '337', '338', '339', '344', '355', '366', '377', '388', '399']
    """
    filtered_numbers = []
    for number in number_list:
        if range_start<int(number)<range_end:
            consecutive=False
            consecutive_list = [0]
            for idx,digit in enumerate(number[1:]):
                if digit == number[idx]:
                    consecutive_list[-1]+=1
                    consecutive=True
                else:
                    if consecutive_list[-1] != 0:
                        consecutive_list.append(0)
            
            if just_two_consecutive:
                if any(consecutive==1 for consecutive in consecutive_list): filtered_numbers.append(number)
            elif consecutive: filtered_numbers.append(number)
    return filtered_numbers
        