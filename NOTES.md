# Notes

- Entry for make.fun bounty
  `u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8`
  ("Corgi Astronaut Slurping Ramen in Zero Gravity").
- `entry.png` (1024×1024, ≤1 MiB) sits beside `main.py`; the image is
  not embedded in code. `main.py` reads it, validates the PNG
  signature, IHDR dimensions/CRC, and size limit, then copies it
  atomically to `$OUTPUT_DIR/entry.png` (fallback `$MAKEFUN_OUTPUT_DIR`,
  then `/output`) with mode 0644 and verifies the written bytes.
- The requirements JSON for this bounty specifies no output format
  different from the standard image-entry pattern above (program/v1
  harness, output under `/output` via `MAKEFUN_OUTPUT_DIR`), so that
  pattern is followed as-is.
- Variant selection and the one revision pass are documented in
  `VARIANTS.md`. Non-winning variants live outside this repository.
- No text, letters, or logos appear in the image.
