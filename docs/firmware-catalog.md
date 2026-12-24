# Firmware configuration catalog

This repository currently keeps four ESPHome firmware configurations. Build status is tracked in GitHub Actions; a successful build confirms compilation only, not hardware validation.

## ESP8266

| Configuration | Purpose |
|---|---|
| \`esp8266-bangxun-bemfa.yaml\` | Bangxun ESP8266 relay plug with Bemfa MQTT control |
| \`esp8266-bangxun-schedule.yaml\` | Bangxun ESP8266 relay plug with scheduled on/off and countdown timers |

## ESP32

| Configuration | Purpose |
|---|---|
| \`esp32-smart-outlet-ld2412.yaml\` | ESP32 smart outlet with BL0940 energy metering and LD2412 presence radar |
| \`esp32-smart-outlet-ld2412-ble.yaml\` | Same ESP32 outlet platform with BLE proxy and BLE command transmission |

## Naming and validation rules

1. YAML filenames describe platform and primary function; existing device IDs and hardware behavior are preserved.
2. Every configuration is compiled independently in the release matrix.
3. One failed matrix entry does not cancel the other builds.
4. Build success does not replace physical validation of Wi-Fi, HA, BLE, relay, metering or radar functions.
5. Wi-Fi, MQTT and OTA credentials should be moved to ESPHome secrets in a separate, carefully tested change.

## Hardware documentation

- \`8266.md\`
- \`ESP32-MINI-1 + BL0940 + LD2412 .md\`
