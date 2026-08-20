# ZeroTrustMetrics

Convierte evidencias de controles en un puntaje reproducible y una lista priorizada de brechas. Su modelo es simple, auditable y adaptable a marcos internos de seguridad.

## Enfoque de ingeniería

El proyecto prioriza **rendimiento medible**, diseño modular, operaciones reproducibles y una superficie de datos segura. Incluye una CLI, pruebas automatizadas, tipado estático recomendado y un flujo de integración continua.

## Uso rápido

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
zerotrustmetrics sample.json
```

## Roadmap

Se pueden añadir conectores PostgreSQL/Parquet, benchmarks comparativos, persistencia analítica y un servicio HTTP con autenticación sin cambiar el núcleo determinista.

## Licencia y contacto

Copyright (c) 2026 K3I0101 <k3i0101.sa@gmail.com>. Publicado bajo [MIT](LICENSE). El único contacto del proyecto es **k3i0101.sa@gmail.com**.
