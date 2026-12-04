# 34. String Transformation with Given Substring
def transform(s, sub):
    start = s.find(sub)
    result = ""
    for ch in sub:
        if ch == 'a':
            result += 'z'
        else:
            result += chr(ord(ch) - 1)
    return s[:start] + result + s[start + len(sub):]
s = input()
sub = input()
print(transform(s, sub))