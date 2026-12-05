# Tristin Houston
# thousto2@uvm.edu
# Homework 06 - Cafiero
# Section E


def quotient(r, s):
    count = 0
    while r >= s:
        r -= s
        count += 1
    return count


def remainder(r, s):
    while r >= s:
        r -= s
    return r
    
    
def get_positive_integer(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            else:
                print("Please enter a positive integer.")
        except ValueError:
                print("Please enter a valid integer.")
                
                
if __name__ == '__main__':
    
    dividend = get_positive_integer("Enter the dividend (a positive integer): ")
    divisor = get_positive_integer("Enter the divisor (a positive integer): ")


    result_quotient = quotient(dividend, divisor)
    result_remainder = remainder(dividend, divisor)


    print("Quotient:", result_quotient)
    print("Remainder:", result_remainder)



            