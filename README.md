# 邦讯 ESPHome 固件

## 配置

| 文件 | 用途 |
|---|---|
| `bx.yaml` | 邦讯基础版 |
| `bx-time.yaml` | 邦讯定时版 |

两套配置使用 ESP8266（ESP-01 1M）。刷写前请确认设备型号一致。

## 构建与下载

GitHub Actions 使用与 ESP32 项目相同的分阶段构建方式：

1. 准备阶段识别本次需要编译的 YAML，并生成构建矩阵。
2. 每个 YAML 独立运行 ESPHome 编译。
3. 每个配置单独上传 Artifact。
4. 全部配置编译成功后，统一生成 GitHub Release。

修改某个 YAML，只编译该配置。手动运行时可输入 `bx.yaml`、`bx-time.yaml`，或输入 `all` 编译全部根目录 YAML。只修改 README 等说明文件不会触发固件编译。

## 固件文件

- `.bin`：ESPHome 实际生成的 OTA 固件，用于设备在线升级。
- `.factory.bin`：ESPHome 实际生成时才提供，用于首次 USB/串口烧录。

不会复制 OTA 文件伪装 factory 文件，也不会因为两个文件内容相同就把它们合并。ESPHome 未生成 factory 文件时，构建日志会明确说明，不会制造一个不存在的产物。

## 版本信息

- ESPHome：2026.12.1
- 构建时间：东八区（UTC+8）
- 每个配置独立 Artifact；全部配置成功后统一发布 Release。
