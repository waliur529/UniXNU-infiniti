# UniXNU-infiniti (OnePlus 15 / SM8850)

UniXNU port for the OnePlus 15 (codenamed "infiniti" / model PLK110), currently utilizing the iOS 27.2 (24B119) userspace.

## Current Status

| Feature | Status |
| --- | --- |
| System Boot | Verified to reach the "Hello" setup screen |
| Display | System UI is visible; refresh performance requires further optimization |
| Physical Buttons & Touch | Integrated and functional; long-term stability remains to be verified |
| Memory & Data | 4 GiB CPU RAM, 1 GiB RAM-based Data partition; physical disk writes are currently disabled |
| GPU Basic Pipeline | CP (Command Processor), restricted 2D, user-space Buffer Objects (BO), IOSurface shared-page import, and GPU scan-out have been verified in stages |
| Metal / System GPU Compositing | Compute command buffers currently stall at the "Committed" state; system-wide Metal compositing and 60 fps operation are not yet fully functional |

The current test candidate is **Run227**, which outputs a second-by-second summary of the scheduler and submission path; awaiting feedback from the device.
Current troubleshooting is focused on a stall occurring after the handoff within the `metal2vulkan` scheduler.

For image pairing and testing instructions, refer to [Current Boot](docs/current-boot.md). For build constraints, phase logs, and historical documentation, see the [Documentation Index](docs/README.md).
