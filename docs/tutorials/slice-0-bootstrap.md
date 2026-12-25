# Slice 0 Guide — Arranque reproducible del kiosco meteorológico

> **Verified Against Official Docs:** 2026-12-25 | **Active Build Mode:** Co-Builder
> Los ejemplos usan un dominio juguete (`weather_kiosk`) para enseñar el arranque sin adelantar el código de Aurora Ledger.

## 1. Mental Model & Bridge Analogy

Slice 0 no observa TLS ni clasifica algoritmos. Deja un proyecto que otra persona puede instalar, probar y revisar sin adivinar versiones ni encontrar secretos en git.

Puente con el stack que ya conoces: en la app de cafés, `package.json` y `package-lock.json` fijan Angular. Aquí `pyproject.toml` declara el paquete, y el entorno virtual evita instalar herramientas en el Python del sistema. pytest cumple el papel de Karma: descubre pruebas y falla con el valor intermedio a la vista.

## 2. `pyproject.toml` como contrato del proyecto

La guía oficial de packaging pide una tabla `[build-system]` y, para un proyecto nuevo, la tabla `[project]`. setuptools 77 o posterior entiende ese formato. Las dependencias de desarrollo pueden vivir en un extra o en un grupo; lo importante es que pytest, el linter y el comprobador de tipos no se mezclen con el runtime del assessment.

**Toy Example (`weather_kiosk`):**

```toml
[build-system]
requires = ["setuptools >= 77.0.3"]
build-backend = "setuptools.build_meta"

[project]
name = "weather-kiosk"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = []

[project.optional-dependencies]
dev = ["pytest==9.2.0", "ruff==0.17.8", "mypy==2.5.0"]

[tool.setuptools.packages.find]
where = ["src"]
```

**Gotchas:**
- Instala dentro de `.venv`. pytest lo documenta de forma explícita.
- Fija la versión que verificaste. “La última” cambia entre la guía y la máquina del revisor.
- `requires-python` debe coincidir con el intérprete que realmente vas a usar.

## 3. Higiene de secretos

`.env.example` muestra nombres de variables y valores no secretos. El archivo `.env` real no se versiona. Una región AWS o un host `127.0.0.1` pueden aparecer en el ejemplo. Una access key, un perfil con credenciales o una clave privada no.

## 4. Testing & Verification Idiom

```python
def test_kiosk_package_imports():
    import weather_kiosk

    assert weather_kiosk.__version__ == "0.1.0"
```

La prueba de arranque solo demuestra que el paquete importa y que el ejemplo de entorno no trae un secreto. No prueba el assessment.

## Pre-Coding Readiness Checklist

- [ ] El paquete se instala en un entorno virtual local.
- [ ] `.env` y `.venv` están ignorados.
- [ ] `pytest`, `ruff check` y `mypy` corren desde `quantum-readiness/`.

## Verified Official Sources (Researched 2026-12-25)

- [Writing your pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/)
- [pytest 9.2.0](https://pypi.org/project/pytest/)
- [pytest getting started](https://docs.pytest.org/en/stable/getting-started.html)
- [Ruff 0.17.8](https://pypi.org/project/ruff/)
- [mypy 2.5.0](https://pypi.org/project/mypy/)
