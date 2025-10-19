def divisible5(n):
    if n%5==0:
        return True
    return False

a = [543635,637545545,654265,56867563,746745,56730,568765,58766543]

f = list(filter(divisible5,a))

print(f)