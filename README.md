# ESPHome 固件仓库

本仓库包含 ESP8266、ESP32、ESP32-C3、ESP32-S3、ESP32-C6 等设备的 ESPHome 配置。

## 从哪里开始

- [固件配置目录与验证记录](docs/firmware-catalog.md)：每个 YAML 的用途、硬件类别和验证状态。
- [构建与发布说明](docs/build-and-release.md)：如何运行构建、如何识别 Factory / OTA 文件。
- [整理计划](docs/cleanup-plan.md)：本次整理分支的处理边界和验收标准。

## 构建方式

GitHub Actions → **ESPHome Firmware CI**。整理分支会对仓库根目录下的 YAML 配置执行独立矩阵编译。每个配置单独生成 Artifact；默认不创建 Release。只有手动运行工作流并明确启用 `publish_release` 时，才会为编译成功的配置分别创建 Release。

所有显示的构建时间统一使用 `Asia/Shanghai`（北京时间，UTC+8）。

> 注意：构建成功只证明 ESPHome 配置可以生成固件，不代表已经完成实机烧录和功能验证。
