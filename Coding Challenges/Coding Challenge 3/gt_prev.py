def gt_prev(input_list):
    """
    Returns a list of strings
    from input_list S.T. each character in
    the current string is >= every character in the previous string.
    """
    # Edge case: empty list
    if not input_list:
        return []

    # First string is always included
    result = [input_list[0]]

    # Comparison between each string to the previous string in the input list
    for i in range(1, len(input_list)):
        current = input_list[i]
        previous = input_list[i-1]

        # Check the required property:
        # every character in current >= every character in previous
        valid = True
        for c in current:
            for p in previous:
                if c < p:
                    valid = False
                    break
            if not valid:
                break

        if valid:
            result.append(current)

    return result


#
#                       ////// TEST CASES BELOW //////
#

def test_one():
    """
    Positive test:
    Tests normal behaviour with multiple qualifying elements.
    """
    input_list = ['cad', 'delk', 'deal', 'morp', 'dogie', 'tory']
    expected = ['cad', 'delk', 'morp', 'tory']
    result = gt_prev(input_list)

    if result == expected:
        print("PASSED")
    else:
        print("FAILED")



def test_two():
    """
    EDGE CASE:
    Tests behaviour when the input list is empty --> Should return empty list
    """
    input_list = []
    expected = []
    result = gt_prev(input_list)

    if result == expected:
        print("PASSED")
    else:
        print("FAILED")



def test_three():
    """
    EDGE CASE:
    Tests behaviour when the list contains only one string -->  Should return string
    """
    input_list = ['banana']
    expected = ['banana']
    result = gt_prev(input_list)

    if result == expected:
        print("PASSED")
    else:
        print("FAILED")


