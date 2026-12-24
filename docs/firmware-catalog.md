# 固件配置目录与验证记录

> 本目录只列出当前保留的非美的 ESPHome 配置。编译状态以本整理分支最新矩阵结果为准；编译成功不等于实机功能验证通过。

## ESP8266 插座 / 继电器

| 配置 | 用途概述 | 当前状态 |
|---|---|---|
| `111132-1.yaml` | ESP8266 ESP-01 继电器 / 插座基础配置 | 待编译 |
| `bangsxun2s.yaml` | ESP8266 邦训插座，含定时控制 | 待编译 |
| `bangx.yaml` | ESP8266 邦训插座，巴法云 MQTT 与本地控制 | 待编译 |
| `bangx1s.yaml` | ESP8266 邦训 1S 基础按键/继电器配置 | 待编译 |
| `bangxun-bafa.yaml` | ESP8266 邦训插座，巴法云控制 | 待编译 |
| `bangxun1s.yaml` | ESP8266 邦训 1S 基础配置 | 待编译 |
| `bangxun1s716-wending.yaml` | ESP8266 邦训 1S 稳定性调整版本 | 待编译 |
| `bangxun20260715.yaml` | ESP8266 邦训插座后续优化版本 | 待编译 |

## ESP32 智能插座 / 雷达 / 电量计量

| 配置 | 用途概述 | 当前状态 |
|---|---|---|
| `2412-lany-1.yaml` | ESP32 + BL0940 + LD2412，带 BLE 相关功能 | 待编译 |
| `2412-lanya.yaml` | 智能插座与 BLE/MQTT 实验配置 | 待编译 |
| `ld2412.yaml` | ESP32 + BL0940 + LD2412 配置 | 待编译 |
| `ESP32-MINI-1 + BL0940 + LD2412 .md` | 硬件与接线说明，不是编译配置 | 文档 |

## ESP32-S3 BLE Proxy / 网关

| 配置 | 用途概述 | 当前状态 |
|---|---|---|
| `s3-pro.yaml` | ESP32-S3 BLE Proxy 配置 | 待编译 |
| `s3666.yaml` | ESP32-S3 BLE 网关配置 | 待编译 |

## ESP32-C6 BLE Proxy

| 配置 | 用途概述 | 当前状态 |
|---|---|---|
| `c6-ss.yaml` | ESP32-C6 通用 BLE Proxy 配置 | 待编译 |

## ESP32-WROOM / Yeelight 网关与通用控制

| 配置 | 用途概述 | 当前状态 |
|---|---|---|
| `ESP32-WROOM-32D.yaml` | ESP32-WROOM 通用控制与状态灯配置 | 待编译 |
| `esp32-yikai.yaml` | ESP32-WROOM BLE 网关及 Yeelight 相关逻辑 | 待编译 |
| `esp32.yaml` | ESP32-WROOM BLE 网关配置 | 待编译 |
| `yilai-6666.yaml` | Yeelight Gateway V3 配置 | 待编译 |
| `饿死2-el.yaml` | Yeelight Gateway V4 PRO 配置 | 待编译 |
| `饿死篇-111.yaml` | Yeelight Gateway V4 PRO 的另一修订版 | 待编译 |

## 其他硬件 / 最小实验

| 配置 | 用途概述 | 当前状态 |
|---|---|---|
| `11111c3.yaml` | ESP32-C3 最小继电器测试 | 待编译 |
| `esp32-chang.yaml` | ESP32 通用 GPIO / LED 测试 | 待编译 |
| `lanya.yaml` | ESP32-S3 BLE 最小扫描测试 | 待编译 |
| `ddd.yaml` | ESP32-C6 + W5500 以太网测试 | 待编译 |
| `wangkou.yaml` | ESP32-C6 + W5500 以太网配置 | 待编译 |

## 处理规则

1. 每个保留配置都要经过独立矩阵编译。
2. 同一硬件/功能的多个版本，只有确认功能等价且有可验证的较优版本后才合并。
3. 失败配置先定位原因，不因一次失败直接删除。
4. 构建成功只证明固件能生成，不证明已在对应硬件上验证。
5. 设备密钥、Wi-Fi、MQTT、OTA 凭据不应复制进说明文档；后续应迁移至 ESPHome secrets。

## 验收清单

- [ ] 当前保留配置全量编译完成
- [ ] 失败项原因分类完成
- [ ] 重复项内容差异比较完成
- [ ] 正式保留清单确认
- [ ] 实际硬件验证记录补齐
