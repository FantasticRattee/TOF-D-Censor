# Canopy TOF(D) Project Walkthrough

## What this project is
This repository is a **serial bring-up + debugging toolkit** for a TOF distance sensor (Waveshare/Nooploop-style), then a live reader that converts raw frames into distance in meters (intended for canopy/tree height checks).

## Project files
- `tree_test.py`: Main live reader/decoder (parses distance + signal quality).
- `debug_sensor.py`: Raw byte monitor (prints incoming bytes as hex).
- `baud_scanner.py`: Quick baud-rate scanner for common rates.
- `probe_sensor.py`: Deeper probe: listens for active output and sends trigger commands.
- `tree_data.csv`: CSV header for logging (currently not written by scripts yet).

## Visual flow

```mermaid
flowchart TD
    A[Connect TOF sensor over USB serial] --> B[Find serial port path]
    B --> C[Run baud_scanner.py]
    C --> D{Data seen?}
    D -- No --> E[Run probe_sensor.py to send trigger commands]
    D -- Yes --> F[Run debug_sensor.py to inspect raw hex stream]
    E --> F
    F --> G[Run tree_test.py]
    G --> H[Frame decode: header 57 00 FF 00]
    H --> I[Distance = bytes 8..10 (mm -> m)]
    I --> J[Print distance + signal quality]
```

## Step-by-step image walkthrough
![Canopy TOF step-by-step pipeline](illustrations/step_by_step_pipeline.svg)

This image maps each practical run step in order:
1. Install `pyserial`.
2. Find serial port name.
3. Configure `PORT` in scripts.
4. Scan baud rates.
5. Probe trigger commands if silent.
6. Check raw hex stream.
7. Run final distance decoder.

## End-to-end usage
1. Install dependency:
```bash
python3 -m pip install pyserial
```
2. Confirm your port (macOS example):
```bash
ls /dev/cu.*
```
3. Update `PORT`/`SERIAL_PORT` values in scripts to your device.
4. Find likely baud:
```bash
python3 baud_scanner.py
```
5. If still no useful output, probe with triggers:
```bash
python3 probe_sensor.py
```
6. Inspect raw bytes at chosen baud:
```bash
python3 debug_sensor.py
```
7. Run final decoder:
```bash
python3 tree_test.py
```

## How `tree_test.py` works internally
1. Opens serial (`/dev/cu.wchusbserial120`) at `921600`.
2. Continuously appends incoming bytes to a local buffer.
3. Searches for 16-byte frames with header `57 00 FF 00`.
4. Decodes distance from bytes 8, 9, 10:
   - `dist_mm = b8 | (b9 << 8) | (b10 << 16)`
   - `dist_m = dist_mm / 1000.0`
5. Reads signal quality from byte 12.
6. Prints readings under 50m, then removes parsed frame and continues.

## Notes and current limitations
- `tree_data.csv` is prepared but not used yet; current scripts print to terminal only.
- Two different headers appear in scanner logic (`59 59`) vs final decoder (`57 00 FF 00`), which suggests protocol experimentation during bring-up.
- `tree_test.py` imports `deque` but currently does not use it.

## Practical interpretation
Think of this project as a 3-stage pipeline:
1. **Connectivity stage** (port + baud + trigger validation).
2. **Protocol stage** (inspect raw packets and identify frame format).
3. **Measurement stage** (decode packet bytes into meter readings).
