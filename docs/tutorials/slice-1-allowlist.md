# Slice 1 Guide — Allowlist fail-closed del despachador de buses

> **Verified Against Official Docs:** 2026-12-25 | **Active Build Mode:** Co-Builder
> Los ejemplos usan un dominio juguete (`bus_dispatch`) y no incluyen la allowlist de Aurora Ledger.

## 1. Mental Model & Bridge Analogy

Antes de preguntarle nada a un host, el programa decide si ese host está autorizado. Si la lista falta, está vacía o el nombre no coincide, la respuesta es no. Eso es fail-closed: la duda niega.

Puente: en Angular, un guard puede impedir que una ruta se active. La allowlist es ese guard, pero ocurre antes de abrir un socket. Un servicio que “intenta y luego mira el error” ya habló con un destino no autorizado.

## 2. Comparación exacta, no parecido

Un despachador de buses autoriza la ruta `norte-12`. `norte-12.example` o `NORTE-12` no son la misma ruta salvo que la regla de normalización esté escrita y probada. Para hosts, la lista contiene el nombre DNS exacto que el laboratorio publicó. No se acepta un sufijo, un rango ni “cualquier cosa que termine en amazonaws.com”.

**Toy Example (`bus_dispatch`):**

```python
ALLOWED_ROUTES = frozenset({"norte-12", "sur-4"})

def authorize_route(route: str, allowed: frozenset[str]) -> str:
    if not allowed or route not in allowed:
        raise PermissionError("route is not authorized")
    return route
```

**Gotchas:**
- Una lista vacía niega. No significa “todavía no configuré, deja pasar”.
- El mensaje de rechazo no necesita revelar la lista completa.
- La comprobación ocurre antes del I/O. La prueba debe fallar si el código abre red primero.

## 3. Testing & Verification Idiom

```python
import pytest

def test_unknown_route_is_rejected():
    with pytest.raises(PermissionError):
        authorize_route("centro-1", frozenset({"norte-12"}))

def test_empty_allowlist_denies():
    with pytest.raises(PermissionError):
        authorize_route("norte-12", frozenset())
```

## Pre-Coding Readiness Checklist

- [ ] Host fuera de lista: rechazo, sin conexión.
- [ ] Allowlist vacía o ausente: rechazo.
- [ ] Host exacto de la lista: autorizado.
- [ ] `pytest tests/test_allowlist.py` es el comando de este slice, cuando empiece.

## Verified Official Sources (Researched 2026-12-25)

- [OWASP ASVS 5.0.0](https://asvs.owasp.org/)
- [pytest raises](https://docs.pytest.org/en/stable/getting-started.html)
- [Python Packaging: pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/)

Cuando revises esta guía, dime si seguimos en Co-Builder para escribir juntos las pruebas Red de la allowlist.
