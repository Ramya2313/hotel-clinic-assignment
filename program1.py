def unique(s):
    res = ""
    for ch in s:
        if ch not in res:
            res += ch
    return res

print(unique("programming"))