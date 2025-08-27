import sqlite3 

loja = sqlite3.connect('loja.db')

cursor = loja.cursor()

# cursor.execute('SELECT produto, cliente FROM vendas')
# cursor.execute("SELECT * FROM vendas WHERE cliente = '3'")

cursor.execute("SELECT produto FROM vendas WHERE preco_unitario > 50")


resultados = cursor.fetchall()
print(resultados)