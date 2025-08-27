import sqlite3

banco = sqlite3.connect('empresa.db')

cursor = banco.cursor()

# cursor.execute("SELECT nome, salario FROM funcionarios")
# cursor.execute("SELECT * FROM funcionarios WHERE nome = 'carla'")

cursor.execute("SELECT nome, cargo FROM funcionarios WHERE departamento = 'TI'")


resultados = cursor.fetchall()
print(resultados)

