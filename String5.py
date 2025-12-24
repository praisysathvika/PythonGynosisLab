def modify_string(s):
    try:
        s[0] = 'X'  
    except TypeError as e:
        print(f"Error: {e}")
        s = 'X' + s[1:]  
    return s


s = "hello"
print(modify_string(s)) 