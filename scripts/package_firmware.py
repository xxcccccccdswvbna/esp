#!/usr/bin/env python3
"""Package ESPHome binaries without duplicate payloads and explain every output."""
from __future__ import annotations
import argparse, hashlib, re, shutil
from collections import defaultdict
from pathlib import Path

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def detect_target(config: Path):
    text = config.read_text(encoding="utf-8", errors="replace")
    platform, board = "Unknown", "unspecified"
    for key in ("esp32", "esp8266", "rp2040", "bk72xx", "rtl87xx", "host"):
        m = re.search(rf"(?m)^{re.escape(key)}\s*:\s*(?:\n((?:[ \t]+.*\n?)*)|$)", text)
        if m:
            platform, block = key.upper(), m.group(1) or ""
            b = re.search(r"(?m)^\s+board\s*:\s*['\"]?([^'\"\s#]+)", block)
            if b: board = b.group(1)
            break
    low = (platform + " " + board).lower()
    for token, label in (("esp32-c6","ESP32-C6"),("esp32c6","ESP32-C6"),
                         ("esp32-s3","ESP32-S3"),("esp32s3","ESP32-S3"),
                         ("esp32-c3","ESP32-C3"),("esp32c3","ESP32-C3"),
                         ("esp32-s2","ESP32-S2"),("esp32s2","ESP32-S2"),
                         ("esp32","ESP32"),("esp8266","ESP8266")):
        if token in low: return label, board
    return platform, board

def classify(name: str):
    n = name.lower()
    roles = set()
    if ".factory.bin" in n or "factory" in n: roles.add("factory")
    if ".ota.bin" in n or re.search(r"(^|[._-])ota([._-]|$)", n): roles.add("ota")
    return roles or {"generic"}

def main():
    p = argparse.ArgumentParser()
    for name in ("config","config-name","version","build-time","time-tag","esphome-version","branch","commit"):
        p.add_argument("--"+name, required=True)
    p.add_argument("--output", default="release")
    a = p.parse_args()
    out = Path(a.output)
    if out.exists(): shutil.rmtree(out)
    out.mkdir(parents=True)
    chip, board = detect_target(Path(a.config))
    sources = sorted(x for x in Path(".").rglob("*.bin")
                     if out.resolve() not in x.resolve().parents and ".git" not in x.parts and x.is_file())
    if not sources: raise SystemExit("ERROR: 编译后没有找到任何 .bin 文件")
    groups = defaultdict(list)
    for src in sources: groups[sha256(src)].append(src)
    manifest = [
        "# ESPHome 固件文件说明", "",
        f"- 配置文件：{a.config}", f"- 设备配置名：{a.config_name}",
        f"- 芯片平台：**{chip}**", f"- Board：{board}",
        f"- 固件版本：{a.version}", f"- 编译时间：{a.build_time}（Asia/Shanghai，UTC+08:00）",
        f"- ESPHome：{a.esphome_version}", f"- Git 分支：{a.branch}",
        f"- Git Commit：{a.commit}", f"- 原始 BIN 数量：{len(sources)}",
        f"- SHA256 去重后文件数量：{len(groups)}", "",
        "| 文件 | 芯片/Board | 用途 | 大小 | SHA256 | 原始文件名 |",
        "|---|---|---|---:|---|---|"
    ]
    info = ["ESPHome Firmware Build", f"Configuration: {a.config}", f"Device: {a.config_name}",
            f"Chip: {chip}", f"Board: {board}", f"Version: {a.version}",
            f"Build time: {a.build_time} Asia/Shanghai (UTC+08:00)", f"ESPHome: {a.esphome_version}",
            f"Branch: {a.branch}", f"Commit: {a.commit}", f"Original BIN count: {len(sources)}",
            f"Unique BIN count after SHA256 deduplication: {len(groups)}", "", "Files:"]
    for digest, members in sorted(groups.items()):
        roles = set().union(*(classify(x.name) for x in members))
        if {"factory","ota"}.issubset(roles):
            role, purpose, suffix = "factory + OTA（内容完全相同）", "首次烧录与 OTA 对应同一镜像；原始文件 SHA256 相同，只保留一份。", "factory-ota-identical"
        elif "factory" in roles and "ota" not in roles:
            role, purpose, suffix = "factory", "首次烧录镜像；不是 OTA 专用文件。", "factory"
        elif "ota" in roles and "factory" not in roles:
            role, purpose, suffix = "OTA", "设备已运行兼容固件时在线升级使用；不是首次烧录文件。", "ota"
        else:
            role, purpose, suffix = "未分类原始镜像", "文件名未明确标识 factory/OTA；工作流不会猜测刷写用途。", "unclassified"
        preferred = next((x for x in members if "factory" in classify(x.name)),
                         next((x for x in members if "ota" in classify(x.name)), members[0]))
        filename = f"{a.config_name}-v{a.version}-{chip.lower()}-{suffix}-{a.time_tag}-{digest[:8]}.bin"
        shutil.copy2(preferred, out / filename)
        size = (out / filename).stat().st_size
        aliases = ", ".join(x.name for x in members)
        manifest.append(f"| {filename} | {chip} / {board} | {purpose} | {size:,} B | {digest} | {aliases} |")
        info.append(f"- {filename} | {role} | {size} bytes | SHA256 {digest}")
        print(f"KEEP {filename} [{role}] <- {aliases}")
    manifest += ["", "## 去重规则", "",
        "只在 SHA256 完全相同时合并文件。文件名不同但内容相同的文件不会重复发布；",
        "同一镜像同时对应 factory 与 OTA 时，在用途栏明确标注，并只保留一份。",
        "内容不同的文件全部保留，不会仅凭文件名或大小删除。", "",
        "## 刷写提醒", "",
        "- factory：用于首次烧录/串口或外部烧录器写入。",
        "- OTA：用于设备已运行兼容固件时的无线升级。",
        "- factory + OTA（字节完全相同）：本次构建两种输出内容相同，只发布一份。",
        "- 未分类原始镜像：工作流不会猜测用途，请先核对 ESPHome 对该平台的输出说明。", ""]
    (out / "FIRMWARE-MANIFEST.md").write_text("\n".join(manifest), encoding="utf-8")
    (out / "BUILD-INFO.txt").write_text("\n".join(info) + "\n", encoding="utf-8")
    print(f"BIN 原始数量：{len(sources)}；去重后：{len(groups)}")

if __name__ == "__main__": main()
