# Historial de veh?culo

Validar y ordenar un historial propio en CSV. El comando ofrece ?nicamente el alcance descrito aqu?; no automatiza acciones autenticadas ni elude restricciones.

Instalaci?n desde la ra?z: `python -m pip install -e .`.

Comandos disponibles: `python -m clis.vehicle_history.cli --help`. A?ade `--json` para salida de agente.

CSV UTF-8: `date,odometer_km,description` con kilometraje no decreciente.
