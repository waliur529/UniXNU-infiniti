# OnePlus 15 (PLK110 / infiniti) — UniXNU Port

## iOSOnAnd tracker
- Device page: https://hackios.appaiproxy.com/device/oneplus-15
- Follow the `iosonand-tracker` skill (`.claude/skills/iosonand-tracker/SKILL.md`; latest at https://hackios.appaiproxy.com/SKILL.md).
- Ask once how tracker updates and release posts should go (`auto`, `ask`, `off` in `~/.config/iosonand/agent-prefs.json`), and update after a phone boot or release as chosen.
- Always ask and show the file and caption before uploading any image or video.
- Only claim what a log, capture, or pushed doc proves; anything unproven stays `unknown`. Never commit API keys, personal data, or vendor/Apple files.

## Language and crate-import rules
- Do not rewrite logic that already exists in popular Rust crates (`uefi`, `android-sparse`, `lzfse_rust`, `lzma-rs`, `flate2`, `zip`, `plist`, `object`, `goblin`, `gimli`, `addr2line`, `macos-unifiedlogs`, `clap`, etc.) or in `akshaynexus/OneiOS` / `akshaynexus/iOSPlus10`.
- Import `akshaynexus/OneiOS` crates directly via Cargo git dependencies and use `op10tool` / `oneios-tool` CLIs where applicable.
- Write new tooling/loaders/daemons in Rust; use C/C++ only where Rust cannot go (XNU itself, IOKit C++ interfaces, existing C/C++ patches, vendor ABIs). No Python in anything that ships or runs on the device.
