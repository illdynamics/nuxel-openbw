# Delivery stages

1. R1 delivers the standalone host, origin and profile controls, diagnostics,
   original icon, package, offline tests and development PR.
2. R2 qualifies the exact RPM against a standard-browser baseline on the
   S10+ and records repeatable evidence. Treat S10 as a separate target.
   Correct defects here, rerun affected gates and update the open PR.
3. R3 reviews the measured candidate and regression results. Only after
   approval and all mandatory gates may maintainers merge and tag main.
