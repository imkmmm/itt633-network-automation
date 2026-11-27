# Device Inventory & Input Data

Store your device inventory files (YAML, JSON, CSV, or INI) and input data parameters here.

- Use [`devices.example.yaml`](devices.example.yaml) as a starting template and create `inventory/devices.yaml` for your actual lab topology.
- Keep passwords and enable secrets in `.env` (loaded via environment variables), never committed in plain text inside inventory files.
