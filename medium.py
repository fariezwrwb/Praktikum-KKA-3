def is_anagram(str1, str2): return sorted(str1) == sorted(str2)

print(is_anagram("listen", "silent"))   
print(is_anagram("hello", "world"))     

def factorial(n): return 1 if n <= 0 else n * factorial(n - 1)

print(factorial(5))   
print(factorial(0))   
