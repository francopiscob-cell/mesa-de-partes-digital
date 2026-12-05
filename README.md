# Mesa de Partes Digital - Salud

Prototipo de mesa de partes digital, en Python, para registrar, validar, buscar, ordenar y almacenar solicitudes de un centro de salud, en el marco de la Ley N.° 31170 (mesas de partes digitales).

**Curso:** Fundamentos de Programación (CIIN1205P) - Universidad Privada del Norte
**Grupo 07:** Christian Jacinto Pacheco · José Luis Molina de la Cruz · David Franco Pisco Bardalez · Beanca Chocca Cabrera

> Caso de estudio supuesto, construido con datos referenciales.

## Funciones

| Opción | Qué hace | Técnica usada |
|---|---|---|
| 1. Registrar | Pide y valida nombre, DNI, celular, lugar y tipo de trámite; genera un código único (`MP-2026-0001`) y un comprobante | Estructuras repetitivas, cadenas |
| 2. Buscar | Por código de expediente o por DNI | Búsqueda binaria O(log n) / secuencial O(n) |
| 3. Ver priorizadas | Lista las solicitudes de la más grave a la menos grave | Ordenamiento por inserción |
| 4. Actualizar estado | Pendiente → En atención → Atendido | Búsqueda + escritura en archivo |
| 5. Casos de prueba | Ejecuta 27 pruebas automáticas (normales y límite) | Funciones puras, comparaciones |

Los datos se guardan en `mesa_de_partes.xlsx` (hoja **Solicitudes** y hoja **Priorizado** coloreada por nivel).

## Estructura

```
config.py        Constantes: columnas, tipos de trámite, prioridades
validaciones.py  Reglas de DNI, celular, nombre y código
algoritmos.py    Ordenamiento por inserción, búsqueda binaria y secuencial, conteo
archivo.py       Lectura y escritura del Excel (persistencia)
interfaz.py      Pantallas: lo que el usuario ve y escribe
pruebas.py       Casos de prueba automáticos
main.py          Menú principal
```

## Cómo ejecutar

**En tu computadora**
```
pip install -r requirements.txt
python main.py
```

**En Google Colab:** abre `ejecutar_en_colab.ipynb` y ejecuta las celdas en orden. El Excel se guarda en tu Google Drive, en la carpeta `MesaDePartes`.

**Solo las pruebas:** `python pruebas.py`
