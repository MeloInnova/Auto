from docx import Document

# Cargar el documento
doc = Document("Juego2.docx")

# Usamos un set para evitar repeticiones
valores = set()

# Recorrer todas las tablas del documento
for table in doc.tables:
    for row in table.rows:
        # Extraer texto de cada celda y agregar al set
        for cell in row.cells:
            texto = cell.text.strip()
            if texto:  # evitar cadenas vacías
                valores.add(texto)

# Convertimos a lista, la ordenamos y luego a string
valores_ordenados = sorted(valores)
resultado = " ".join(valores_ordenados)

print(resultado)
