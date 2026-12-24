# 构建与发布说明

## 自动构建

1. 打开 GitHub 仓库的 Actions。
2. 选择 **ESPHome Firmware CI**。
3. 整理分支的 YAML 或构建说明更新时，会触发全量配置矩阵编译。
4. 每个配置独立显示结果；某一个配置失败不会取消其他配置的编译。
5. 成功产物保存在对应运行记录的 Artifacts 中，保留 30 天。

## 手动构建与 Release

1. 在 Actions 中选择 **ESPHome Firmware CI**。
2. 选择 **Run workflow**，分支选择 `cleanup/firmware-build-system`。
3. 普通验证保持 `publish_release = false`。
4. 只有确认要正式发布时才勾选 `publish_release = true`。该模式会为每个成功编译的配置分别创建独立 Tag 和 Release。

## 时间、版本和命名

- 时区：`Asia/Shanghai`，UTC+8。
- 构建时间：`YYYY-MM-DD HH:mm:ss`。
- 文件名：`配置名-v版本-原始固件类型-北京时间时间戳.bin`。
- Release Tag 包含配置名、版本、时间戳和短 Commit，避免不同配置或不同构建互相覆盖。

## 固件文件说明

- `factory` / `merged`：通常用于首次烧录或完整刷写，具体取决于芯片和构建产物。
- `ota`：用于 ESPHome OTA 在线升级；只有产物中实际存在对应文件时才会生成。
- 不同芯片的文件格式和烧录方式可能不同，请勿把某一种芯片的刷写方式套用到所有设备。

## 验收边界

绿色构建表示该 YAML 在指定 ESPHome 版本下通过构建。仍需单独进行实机烧录、联网、HA/API、BLE、继电器/传感器等功能验证。
