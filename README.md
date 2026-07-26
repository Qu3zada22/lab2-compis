# Laboratorio 2: Sistema de Tipos con ANTLR

## Qué se hizo

* Se implementó el sistema de tipos de `SimpleLang` con **Visitor** (`type_check_visitor.py`) y **Listener** (`type_check_listener.py`).
* Se extendió la gramática (`SimpleLang.g4`) con dos operaciones nuevas: **módulo (`%`)** y **comparaciones (`==`, `!=`, `<`, `>`, `<=`, `>=`)**.
* Se agregaron 3 conflictos de tipo nuevos:
  1. El módulo solo es válido entre enteros (`5.5 % 2` es error).
  2. La igualdad (`==`/`!=`) solo es válida entre tipos de la misma categoría (`true == 1` es error).
  3. El orden (`<`, `>`, `<=`, `>=`) solo es válido entre tipos numéricos (`"abc" < "abd"` es error).
* Se probó todo con los archivos originales (`program_test_pass.txt`, `program_test_no_pass.txt`) y con dos nuevos (`program_test_new_ops_pass.txt`, `program_test_new_ops_no_pass.txt`) que ejercitan las operaciones y conflictos nuevos.

## Video

[Link al video de YouTube (no listado)]()
