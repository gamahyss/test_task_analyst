def is_isomorphic(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    map_s_to_t = {}
    map_t_to_s = {}
    for ch_s, ch_t in zip(s, t):
        if ch_s in map_s_to_t:
            if map_s_to_t[ch_s] != ch_t:
                return False
        else:
            if ch_t in map_t_to_s:
                return False
            map_s_to_t[ch_s] = ch_t
            map_t_to_s[ch_t] = ch_s
    return True

s = 'paper'
t = 'title'
print(is_isomorphic(s, t))

# оценка времени: сложность O(n)
# оценка памяти: сложность O(n)