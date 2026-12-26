# Archivos vendorizados

`grbl-llp` no implementa framing LLP por su cuenta: copia el header C de
`llp-protocol` y la referencia Python de `llp-spec/reference` (que a su vez
pinea `llp-protocol`). Estos archivos **no se editan acá**: se actualizan
copiándolos y actualizando esta tabla y los pins.

| Archivo local | Origen | sha256 |
|---|---|---|
| `src/llp_v4.h` | `llp-protocol/include/llp_v4.h` | `62a1e9cc6fe997056d1c7c5626f8811b542373cf9211dd1066bd3814926b5032` |
| `src/llp_v4_rel.h` | `llp-protocol/include/llp_v4_rel.h` | `f5a6c4d0b6a22b5c83a67f962a54ef5567cb77b9521e2796dd44f204cf2baaaa` |
| `scripts/llp.py` | `llp-spec/reference/llp_v4.py` | `ccef6496391c39f7d8dae06e39cf6173c8e7d03780895f1c5f51758f1a51935c` |
| `scripts/llp_rel.py` | `llp-spec/reference/llp_v4_rel.py` | `a6161a5188d668c48a009bc0b82aabdcc1cd2ff38fb79f69f4b2aeec605fd4c2` |

| | |
|---|---|
| Librería LLP | 4.1.0 (perfil `full`; wire 4.0.0) |
| `llp-protocol` commit | `1071328` (PR #19) |
| `llp-spec` commit | `d680af1` (PR #7) |
| Vendored on | 2026-12-26 |

## Verificación

```bash
python3 scripts/check_vendor.py
```

Verifica los sha256 de la tabla y, si los checkouts hermanos existen
(`../llp-protocol`, `../llp-spec`), también la identidad byte a byte contra el
archivo upstream correspondiente.

## Cómo actualizar

1. Actualizar `llp-protocol` / `llp-spec` y copiar los archivos.
2. Recalcular los sha256 (`sha256sum`) y actualizar la tabla, los commits y la
   fecha.
3. Correr `python3 scripts/check_vendor.py`, la suite nativa
   (`pio test -e native_test --without-uploading`) y el build (`pio run -e uno`).
