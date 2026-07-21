#Anderson Cetina Velandia
 #Grupo 70
 #Problema 2
 #Codigo fuente: Autoria propia
 menu = [
     ["Filete", "Carne", 45000],
     ["Risotto", "Pasta", 32000],
     ["Vino", "Bebida", 28000],
     ["Cafe", "Bebida", 12000],
     ["Tiramisu", "Postre", 18000],
     ["Ensalada", "Entrada", 22000]
 ]
 
def precio_final(nombre, categoria, base, cat_obj, umbral):
    if categoria == cat_obj and base > umbral:
        return round(base * 0.85, 2)
     return base
 
print("    Menú de lujo    ")
print("Producto | Catetgoria | Valor base")
print("-" * 35)

for item in menu:
    nombre = item[0]
    categoria = item[1]
    base = item[2]
    print(f"{nombre:<8} | {categoria:<8} | {base}")

print("\nIngrese los datos para la promoción")
cat_obj = input("Categoria: ").strip().title()
umbral = float(input("Umbral: "))

print("\n    Precio final con promoción    ")
 print("Producto | Categoria | Valor base | Valor final")
 print("-" * 35)
 
 for item in menu:
     nombre = item[0]
     categoria = item[1]
     base = item[2]
 
    final = precio_final(nombre, categoria, base, cat_obj, umbral)
 
     print(f"{nombre:<8} | {categoria:<8} | {base:<6} | {final}")
