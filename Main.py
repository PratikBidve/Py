from Enemy import * 

enemy = Enemy()

print(enemy.health_pts)

def upper(num: int) -> int:
    def inner(x: int) -> int:
        return x ** num
    return inner


f = upper(3)
g = upper(2)

print(f)
print(f(4))
print(g(4)) 