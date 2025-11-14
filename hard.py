def is_palindrome(s): return s == s[::-1]


print(is_palindrome("racecar"))   
print(is_palindrome("python"))    
print(is_palindrome("habibah"))   

def is_armstrong(n): return n == sum(int(d)**len(str(n)) for d in str(n))


print(is_armstrong(153))   
print(is_armstrong(370))   
print(is_armstrong(123))   
