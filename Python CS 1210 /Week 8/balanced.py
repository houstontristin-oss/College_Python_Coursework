"""
Tristin Houston (thousto2@uvm.edu)
CS 1210
University of Vermont

"""

def balanced(s):
    stack = []
    for char in s:
        if char == '(':
            stack.append(char)
        elif char == ')':
            if not stack:  
                return False
            stack.pop()
    return len(stack) == 0

if __name__ == '__main__':
    strings = [
        '',
        '(rubber duck)',
        '(university (of (vermont)))',
        ')(',
        '(()()(()',
        'm(apl)e)',
        '(riparian',
        'riparian)',
        '(riparian)',
        '(',
        ')',
        ')(',
        '(circus (clown)',
        '(circus clown))',
        ')circus (clown))',
        '())()())()()',
        '((((((((((',
        '((((((((burp)))))))',
        '(g)(o)(u),(d)(a'
    ]
    for s in strings:
        if balanced(s):
            print("Parentheses are balanced!")
        else:
            print("Parentheses are not balanced!")
