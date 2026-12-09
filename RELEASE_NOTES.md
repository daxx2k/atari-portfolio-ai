# v0.4.16 - Voice and microphone update

- Skynet now speaks with Ash using OpenAI Realtime. Normal mode uses Cedar.
- `/talk` uses `gpt-transcribe` for microphone input.
- The Portfolio DOS client stays at 0.4.14; your existing `AI.COM` and card setup are unchanged.

This is a source prerelease for the supported ESP32 hardware; the existing DOS client binary is included. Existing users should update the application only rather than flash the merged image, which can overwrite saved settings. See [BUILD.md](docs/BUILD.md).
