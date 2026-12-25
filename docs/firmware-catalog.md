# 固件配置目录与硬件用途

本文档按 `main` 分支当前根目录中的 YAML 配置整理。根目录 YAML 才是自动构建流程识别的设备配置；本目录不代表所有配置都适用于同一块硬件。

## 一、ESP8266 邦讯继电器插座

### `esp8266-bangxun.yaml` — 基础版

- 目标平台：ESP8266，Board 为 `esp01_1m`。
- 主要用途：邦讯继电器插座基础控制。
- 继电器控制：GPIO15；实体按键输入：GPIO14。
- 指示灯：GPIO12 继电器指示灯，GPIO13 Wi-Fi 指示灯。
- 通信：ESPHome Native API、巴法云 MQTT、本地 Web Server。
- 状态：Wi-Fi 信号强度/质量、剩余内存、运行时间。
- Wi-Fi 指示灯支持自动、常亮、关闭模式。

### `esp8266-bangxun-schedule.yaml` — 定时版

- 目标平台：ESP8266，Board 为 `esp01_1m`。
- 包含基础版的继电器、按键、MQTT、Home Assistant API、本地网页和 Wi-Fi 状态功能。
- 增加倒计时开启、倒计时关闭、取消倒计时。
- 增加每日定时开关，可分别设置开机和关机的小时、分钟。
- 提供倒计时剩余秒数等状态。
- 每日定时依赖设备系统时间有效；倒计时不会在设备重启后恢复原任务。

## 二、ESP32 智能插座

### `esp32-smart-outlet-ld2412.yaml` — 标准版

- 目标平台：ESP32，Board 为 `esp32dev`，框架为 ESP-IDF。
- 继电器：通过两路 GPIO 输出控制磁保持继电器动作。
- 电量计量：BL0940，经 UART 读取电压、电流、功率和累计电量，并提供校准实体。
- 人体存在检测：LD2412，经 UART 读取有人/无人、运动/静止目标、距离、能量和光照等信息。
- 提供雷达参数设置、查询、重启和恢复出厂实体。
- 提供 Home Assistant API、本地 Web Server、Wi-Fi 信息、芯片温度和运行时间。
- 日用电量由累计电量与每日基准值计算。

### `esp32-smart-outlet-ld2412-ble.yaml` — BLE 扩展版

- 目标平台：ESP32，Board 为 `esp32dev`，框架为 ESP-IDF。
- 保留插座、BL0940 计量和 LD2412 检测相关功能。
- 增加 ESPHome BLE 组件：BLE、Bluetooth Proxy、Tracker 扫描和 BLE Server 广播数据接口。
- 增加 Dev1/Dev2 两组预设目标的 BLE 命令实体，包括开关、亮度、色温、风速和风扇反转。
- 命令通过写入 manufacturer data 广播，按配置发送两组数据后清空广播数据。

**BLE 扩展边界：** 这不是通用蓝牙遥控器，也不会自动适配任意 BLE 设备。目标设备标识和协议必须与 YAML 中预设的命令格式一致。

## 三、选择与验证

1. 核对主控芯片、开发板、闪存容量、外围模块和实际 GPIO/UART 接线。
2. 根据设备用途选择对应 YAML，不要跨芯片或跨硬件方案刷写。
3. 在 GitHub Actions 的 **ESPHome Build and Release** 中可手动输入具体 YAML 文件名，仅编译该配置；输入 `all` 才编译全部根目录 YAML。
4. **ESPHome Manual Validation** 只做编译验证，不发布 Release。
5. 编译成功不等于硬件已验证。刷写前阅读对应 Release 的 `FIRMWARE-MANIFEST.md`，确认芯片、Board、文件用途和 SHA256。

## 四、硬件资料

- [ESP8266 邦讯设备资料](../8266.md)
- [ESP32 MINI-1 + BL0940 + LD2412 硬件资料](../ESP32-MINI-1%20%2B%20BL0940%20%2B%20LD2412%20.md)
