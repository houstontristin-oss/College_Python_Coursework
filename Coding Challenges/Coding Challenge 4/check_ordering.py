"""
write a function called check_ordering(list_one, list_two) that takes two lists.
to check whether each element of the first list appears in the second list, in the same relative order
"""

def check_ordering(list_one, list_two):
    """ checked whether every element of list_one appears in list_two
    in the same relative order"""
    index_in_list_two = 0

    for item in list_one:
        found = False

        while index_in_list_two < len(list_two):
            if list_two[index_in_list_two] == item:
                found = True
                index_in_list_two += 1
                break
            index_in_list_two += 1

        if not found:
            return False

    return True


def test_one():
        """
        positive test:
        verifies that the function returns True when all elemnts of
        the first list appear in the second list in the correct order
        """
        list_one = [1, 'dog', 3, 3, 'cat']
        list_two = [2, 1, 'dog', 3, 'bird', 3, 'bird', 'cat']

        expected = True
        actual = check_ordering(list_one, list_two)

        if actual == expected:
            print("PASSED")
        else:
            print("FAILED")


def test_two():
    """ edge case:
    verifies that the function returns True when the first list is empty
    since an empty list is always in order within any second list"""
    list_one = []
    list_two = [1,2,3,4]
    expected = True
    actual = check_ordering(list_one, list_two)

    if actual == expected:
        print("PASSED")
    else:
        print("FAILED")


def test_three():
    """ edge case:
    verifies that the function returns False when the elements exist in
    the second list but not in the same relative order as the first list"""
    list_one = ['a', 'tree', 'tree', 45]
    list_two = ['rock', 'rock', 'a', 7, 'tree', 'corn', 45, 'tree]']

    expected = False
    actual = check_ordering(list_one, list_two)

    if actual == expected:
        print("PASSED")
    else:
        print("FAILED")


test_one()
test_two()
test_three()

