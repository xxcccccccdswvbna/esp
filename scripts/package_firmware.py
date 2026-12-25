#!/usr/bin/env python3
"""输出两个明确用途的 ESPHome 固件文件：factory.bin 和 ota.bin。"""
from pathlib import Path
import argparse
import shutil

p = argparse.ArgumentParser()
p.add_argument("--config", required=True)
p.add_argument("--config-name", required=True)
p.add_argument("--version", required=True)
p.add_argument("--build-time", required=True)
p.add_argument("--time-tag", required=True)
p.add_argument("--esphome-version", required=True)
p.add_argument("--branch", required=True)
p.add_argument("--commit", required=True)
p.add_argument("--output", default="release")
a = p.parse_args()

out = Path(a.output)
if out.exists():
    shutil.rmtree(out)
out.mkdir(parents=True)

bins = [x for x in Path(".").rglob("*.bin")
        if out.resolve() not in x.resolve().parents
        and ".git" not in x.parts and x.is_file()]
factory = [x for x in bins if "factory" in x.name.lower()]
ota = [x for x in bins if "ota" in x.name.lower()]

if not factory:
    raise SystemExit("ERROR: ESPHome 没有生成可识别的 factory 首次烧录镜像")
if not ota:
    raise SystemExit("ERROR: ESPHome 没有生成可识别的 OTA 升级镜像")

# 两个用途始终分别输出；即使字节完全相同，也不能去重合并成一个文件。
shutil.copy2(sorted(factory)[0], out / "factory.bin")
shutil.copy2(sorted(ota)[0], out / "ota.bin")

print("固件输出：")
for name in ("factory.bin", "ota.bin"):
    f = out / name
    print(f"- {name}: {f.stat().st_size} bytes")
print(f"配置：{a.config}；设备：{a.config_name}；版本：{a.version}")
print(f"ESPHome：{a.esphome_version}；构建时间：{a.build_time}")
print(f"分支：{a.branch}；Commit：{a.commit}")
