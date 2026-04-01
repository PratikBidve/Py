def valid_parentheses(s):
    
    stack = []
    match = { "}" : "{", ")" : "(", "]": "[" }
    
    for char in s:
        if char in match:
            if not stack:
                return False
            
            top = stack.pop()
            
            if top != match[char]:
                return False
            
        else:
            stack.append(char)

    return len(stack) == 0
    
    


print(valid_parentheses("()"))      
print(valid_parentheses("([)]"))    
print(valid_parentheses("{[]}"))    