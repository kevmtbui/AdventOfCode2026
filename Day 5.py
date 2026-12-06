import re

with open("Day 5.txt") as f:
    buttons = re.findall(r"\[(.*?)\]", f.read())

def press(value, button):
    if button == "oct":
        return int(oct(value)[2:])          
    if button == "bksp":
        s = str(value)[:-1]       
        return int(s) if s else 0       
    if button[0] == "*":
        return value * int(button[1:])
    if button[0] == "/":
        return value // int(button[1:]) 
    if "->" in button:
        a, b = button.split("->")
        return int(str(value).replace(a, b))
    if value == 0:
        return int(button)
    return int(str(value) + button)


#part 1
seen = {0}  
current = {0}

for _ in range(3):
    current = {press(v, b) for v in current for b in buttons}
    seen |= current


#part 2
seen = {0}  
current = {0}

while current:                    
    new = set()
    for v in current:
        for b in buttons:
            n = press(v, b)
            if n > 9999:            
                n = v
            if n not in seen:   
                seen.add(n)
                new.add(n)
    current = new

print(sum(seen))