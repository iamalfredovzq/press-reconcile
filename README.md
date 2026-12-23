# Press Reconcile

Before a newsroom sends a second round of pitches, which addresses still need review? Merge exports for **one campaign** locally. No network calls, mailing service or third-party packages.

## Prueba rápida / Quick start

Python 3.10+

    python3 press_reconcile.py example.csv
    python3 press_reconcile.py campaign.csv history.csv > report.json

El ejemplo reduce siete filas a cuatro correos únicos. Hay uno pendiente, uno enviado, un rebote y una baja. Para datos reales, exporta una sola campaña con encabezados email,status en CSV UTF-8. Convierte tus estados a los cuatro valores en inglés. Incluye las bajas vigentes. Revisa los pendientes antes de cualquier envío. El programa nunca manda correos.

## Data contract

Comma-separated UTF-8 with email,status headers. Other named columns are ignored. Lowercased, trimmed addresses are grouped across files. Plus tags and dots are preserved. Case-sensitive mailboxes may merge. Highest priority wins regardless of order:

1. unsubscribed (exclude)
2. bounced (review separately)
3. sent (already contacted)
4. pending (manual review only)

JSON contains counts, invalid rows by filename and line, and unique records with source row counts. Exit 0 means parsed, 1 flags rejected addresses, 2 means input failure. The basic ASCII pattern can reject valid international addresses or accept malformed ones. It cannot establish deliverability or consent. Never use partial results automatically. Treat reports as personal data. Keep real inputs and reports outside this repository.

Run tests with python3 -m unittest discover -v. See CONTRIBUTING.md.
