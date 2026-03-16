frase = input("Escreva a frase: ").lower()

alfa = {"a":1,"b":2,"c":3,"d":4,"e":5,"f":6,"g":7,
        "h":8,"i":9,"j":10,"k":11,"l":12,"m":13,"n":14,
        "o":15,"p":16,"q":17,"r":18,"s":19,"t":20,"u":21,
        "v":22,"w":23,"x":24,"y":25,"z":26}

chave = int(input("Escreva a sua chave: "))
resultado = []

for cript in frase:
    if cript in alfa:
        numero = alfa[cript] * chave
        resultado.append(f"{numero:03d}")

print("".join(resultado))



