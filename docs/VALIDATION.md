# Validation

## Release checks

The v0.4.16 build, DOS client reproducibility, UART/radio emulation and source archive privacy check are recorded in `validation/release-checks.json`. The Ash/Cedar integration was tested on a development board before this release. The complete v0.4.16 microphone-to-speaker path has not been tested on the physical device.

## Previous actual-hardware feedback

The Operator confirmed typed text plus speech, faster continuous speech, radio playback, responsive radio controls, microphone conversation, camera preview, battery operation after polarity correction and acceptable voice/radio balance. Firmware 0.4.15 was flashed with hash verification. A recorded spoken reply streamed before download completed, with HTTP 200 and zero underruns in that sample; radio resumed afterwards.

Those are observations on the development assembly. They are not a new end-to-end test on a second device, a guarantee for every stream or a measured speaker SPL result. Raw prompts, credentials, device identifiers and personal logs are omitted from the repository.
