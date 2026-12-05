# take a list of strings and return a list consisting of the strings from
# the input list for which every character in the string appears
# in the resource string

def from_only(test_list, resource_string):
    # initial empty list that will hold the strings that satisfy the criteria
    return_list = []

    # check each string in the test list
    for s in test_list:
        valid = True

        # check each character in the current string
        for ch in s:
            if ch not in resource_string:
                valid = False

        # if the string satisfies the condition, add it to the result list
        if valid:
            return_list.append(s)

    return return_list

# ========
# basic test of function
# ========

def test_one():
    test_list = ['catnap', 'nipnop', 'paint', 'space']
    resource_string = 'anpitec'
    result = from_only(test_list, resource_string)

    fail = False
    expected_result = ['paint', 'catnap']

    for s in result:
        if s not in expected_result:
            fail = True

    for s in expected_result:
        if s not in result:
            fail = True

    if len(result) != len(expected_result):
        fail = True

    if fail:
        print('FAILED')
    else:
        print('PASSED')

# ========
# edge case: make sure the function can handle the empty list
# ========

def test_two():
    test_list = []
    resource_string = 'abc'
    result = from_only(test_list, resource_string)
    fail = False
    if result != []:
        fail = True

    if fail:
        print('FAILED')
    else:
        print('PASSED')

# ========
# edge case: make sure duplicate strings are kept in result
# ========

def test_three():
    test_list = ['aa', 'aa', 'ab']
    resource_string = 'abc'
    result = from_only(test_list, resource_string)

    fail = False
    expected_result = ['aa', 'aa', 'ab']

    if result != expected_result:
        fail = True

    if fail:
        print('FAILED')
    else:
        print('PASSED')