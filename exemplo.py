import pandas as pd

produtos = ['Notebook', 'Smartphone', 'Tablet', 'Smartwatch', 'Webcam', 'Notebook']
qtds_estoque = [16, 28, 19, 13, 26, 9]

serie_produtos = pd.Series(produtos)
serie_quantidade = pd.Series(qtds_estoque)

#print(serie_quantidade)
#print(produtos)

# --------------------------- #Printando pelo rótulo

# print(serie_produtos[1])  

# --------------------------- #Printando quantidades maiores que 1

# print(serie_produtos[[1,3,5]]) 
# print(serie_produtos[[3,5]].values) #Apenas o produtos, sem o número

#   Filtrando os elementos

# print(serie_quantidade[serie_quantidade < 20]) #Mostre apenas menores que  20
#print(serie_produtos[serie_produtos == 'Notebook']) #Mostrar somente os Notebooks
# print(serie_produtos[serie_produtos.str.startswith('Smart')]) # Filtra pelo início
# print(serie_produtos[serie_produtos.str.endswith('phone')]) # Filtra pelo final
# print(serie_produtos[serie_produtos.str.contains('phone')]) # Filtra se contiver a o trecho em questão (se atentar com " " espeaços, isso conta como strings)

# Operações:

serie_quantidade = serie_quantidade + 10
print(serie_quantidade)
serie_quantidade[serie_quantidade > 30] += 25
print(serie_quantidade)

# Multiplicação entre séries
preco = [3000, 800, 2500, 600, 1990, 850]
total = serie_quantidade * preco
print(total)