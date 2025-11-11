import random
chac = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
lll = int(input('Insira um número de caeactéres da senha'))
senha = ''
for i in range (lll):
    senha += random.choice(chac)

print(senha)