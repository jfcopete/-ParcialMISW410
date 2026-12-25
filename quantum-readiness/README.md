# Aurora Ledger assessment

Quantum readiness assessment for a fictional retail bank lab. New code for this tutorial lives in this folder. The Angular cafe app in the repository root is unchanged.

## Local setup

```bash
cd quantum-readiness
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
pytest
ruff check .
mypy
```

The portal, when it exists, binds to `127.0.0.1`. AWS credentials stay in the environment or in a local profile. They do not belong in `.env.example` or in git.

The lab certificate private key is generated locally and imported to ACM at deploy time. `infra/lab-key.pem` is ignored on purpose.
