# ESPHome Firmware Repository

This repository contains four maintained ESPHome configurations for ESP8266 and ESP32 devices.

## Configuration catalog

See [Firmware configuration catalog](docs/firmware-catalog.md) for the maintained YAML files and their purposes.

## Build and release

See [Build and release](docs/build-and-release.md) for automatic builds, manual validation and firmware artifact details.

GitHub Actions → **ESPHome Build and Release**. Changes to root-level YAML files trigger per-configuration compilation and separate Releases. Build timestamps use \`Asia/Shanghai (UTC+08:00)\`.

> A successful build confirms compilation only; hardware flashing and functional validation are separate steps.
