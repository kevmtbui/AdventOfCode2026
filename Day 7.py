from fractions import Fraction

rules = [line.split() for line in open("Day 7.txt") if line.strip()]

def subtract(eq, other, times):
    for name, coef in other.items():                  
        eq[name] = eq.get(name, 0) - times * coef    
        if eq[name] == 0:                            
            del eq[name]

def solve(item,axis):
    solved = {}

    for name, _, how, *rest in rules:
        if how == "at":
            eq = {name: 1, "=": int(rest[0].split(",")[axis])}
        elif how == "between":
            eq = {name: 2, rest[0]: -1, rest[2]: -1}
        else:
            eq = {name: 1, rest[1]: -1, "=": int(how.split(",")[axis])}

        while known := [n for n in eq if n in solved]:
            subtract(eq, solved[known[0]], eq[known[0]])

        names = [n for n in eq if n != "="] 
        if not names:                  
            continue

        lead = names[0] 

        eq = {n: Fraction(c) / eq[lead] for n, c in eq.items()}
        for other in solved.values():
            if lead in other:
                subtract(other, eq, other[lead])

        solved[lead] = eq 

    return solved[item]["="]


print(f"{solve('SHOVEL',0)},{solve('SHOVEL',1)}") 
print(f"{solve('X',0)},{solve('X',1)}") 