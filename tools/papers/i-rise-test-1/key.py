# I Rise "TG Constable Prelims Mock Test – 60" key. 0 = question cancelled in the key (*): +1 to everyone.
KEY = [
 4,2,4,1,3,2,1,2,2,2,1,3,3,4,2,3,4,1,2,3,
 2,3,1,4,1,2,1,1,3,2,1,1,2,2,1,1,1,2,3,3,
 1,3,4,2,3,4,2,1,4,2,2,1,4,3,4,3,4,2,3,2,
 3,3,2,4,3,2,1,3,1,3,1,2,4,3,1,4,1,1,1,2,
 3,1,4,1,3,3,4,3,4,3,2,3,3,1,2,1,2,3,4,3,
 3,1,1,1,3,1,3,3,2,3,3,3,2,2,1,2,2,1,1,1,
 2,2,4,2,3,2,3,2,1,2,1,3,3,2,2,2,2,4,3,4,
 4,1,3,1,3,3,2,1,3,3,2,1,4,4,4,2,4,1,3,4,
 1,3,2,3,4,4,4,2,2,4,4,0,4,3,1,4,3,4,1,1,
 4,3,2,4,1,3,1,1,4,2,2,3,1,3,2,3,4,1,1,1,
]
assert len(KEY) == 200
RANGES = [(1,25,"English"),(26,50,"Arithmetic"),(51,75,"Reasoning"),(76,97,"History"),(98,113,"Geography"),
 (114,131,"Telangana History & Culture"),(132,141,"Economy"),(142,153,"Polity"),(154,175,"General Science"),(176,200,"Current Affairs")]
def subject(n):
    for a, b, s in RANGES:
        if a <= n <= b: return s
    return "General"
