# 2) ENG KO‘P UCHRAYDIGAN SO‘Z
s = input().split()
eng = s[0]
m = 0

for w in s:
    if s.count(w) > m:
        m = s.count(w)
        eng = w

print(eng)
