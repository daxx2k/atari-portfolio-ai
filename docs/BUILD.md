# Build and upload

## ESP32 firmware

The Realtime voice firmware builds with Arduino CLI, Arduino-ESP32 **3.3.12** and the **WebSockets 2.7.2** library (Markus Sattler).

```sh
arduino-cli core update-index --additional-urls https://espressif.github.io/arduino-esp32/package_esp32_index.json
arduino-cli core install esp32:esp32@3.3.12 --additional-urls https://espressif.github.io/arduino-esp32/package_esp32_index.json
arduino-cli lib install "WebSockets@2.7.2"
python tools/prepare_realtime_websockets.py "$HOME/Documents/Arduino/libraries/WebSockets" build/deps/WebSockets
arduino-cli compile --library build/deps/WebSockets --fqbn "esp32:esp32:esp32s3:CDCOnBoot=cdc,USBMode=hwcdc,FlashSize=16M,PSRAM=opi,PartitionScheme=huge_app" --output-dir build/firmware firmware/PortfolioAI
arduino-cli upload --port COM6 --fqbn "esp32:esp32:esp32s3:CDCOnBoot=cdc,USBMode=hwcdc,FlashSize=16M,PSRAM=opi,PartitionScheme=huge_app" --input-dir build/firmware firmware/PortfolioAI
```

Adjust the source library path to Arduino CLI's user libraries directory. The helper leaves that installation untouched and uses PSRAM for larger Realtime frames. Run it once per fresh build directory. Replace COM6 with your actual board port. Close any program using that port before upload. Use 16MB flash, OPI PSRAM and Huge APP partitioning. USB CDC on boot and hardware USB mode are required.

Build the firmware from the v0.4.16 source archive. The build generates application, bootloader and partition binaries and a merged image for initial installation. A merged image writes the full flash address range and can overwrite stored settings. Prefer the source upload workflow for subsequent updates; keep your card configuration available.

### Voice smoke test after upload

Use the existing DOS client and the board's configured OpenAI project key. With voice enabled, submit a short text prompt and check that the board reads the displayed reply aloud. Try a longer reply and switch voice off during playback: audio should stop, and turning voice back on should allow a new reply. Confirm that a reply still appears with voice disabled. Realtime uses Ash in Skynet mode and Cedar in normal mode, with the existing on-board voice effects; it may not sound identical to Onyx or reproduce every word exactly. USB diagnostics report HTTP 101 for a successful WebSocket upgrade; `SPEECH` with `error: 0`, nonzero `samples`, and `SPEECH_FORMAT` with `complete: true` indicate a completed playback stream.

For microphone input, use `/talk` and check that a spoken prompt is transcribed, answered and read aloud. It uses the same card API key and sends captured speech to OpenAI for transcription.

## Portfolio DOS client

Tested with NASM **3.01**. From the repository root:

```sh
nasm -f bin portfolio/AI.ASM -o build/AI.COM
```

Create `build/` first. `portfolio/AI.COM` is the tested v0.4.14 binary. The source must reproduce it byte-for-byte. Copy only the COM and your private setup file onto the card; no DOS extender or runtime library is required.

## Local tests

Install Python dependencies with `python -m pip install -r tests/requirements.txt`.

```sh
python tests/client_uart.py portfolio/AI.COM
python tests/client_radio.py
python tools/check_secrets.py
```

On a C++17 compiler:

```sh
g++ -std=c++17 -O2 tests/dsp.cpp -o build/test-dsp
./build/test-dsp
```

On Windows, the same DSP harness builds with MSVC `/EHsc /std:c++17`. These tests exercise real client instructions and production DSP; they do not measure physical Atari serial timing or speaker sound pressure.
