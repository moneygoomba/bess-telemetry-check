# BESS Telemetry Check

A small Python CLI that flags gaps between PCS heartbeat samples and records nonempty alarm codes. It uses fictional telemetry only. No live systems, vendor files, or customer data are involved.

```sh
python telemetry.py sample.csv --gap-seconds 30
python -m unittest -v
```

The demo reports a 50-second gap and a DC-link warning on PCS-01; the gap alone does not diagnose a fault. The threshold is strictly greater than the configured limit. This tool does not infer missing samples before the first or after the last observation and is not a substitute for site procedures.
