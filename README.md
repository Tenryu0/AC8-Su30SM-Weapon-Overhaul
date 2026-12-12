# AC8 Su-30SM Weapon Overhaul

[下载 / Download v1.0.0](https://github.com/Tenryu0/AC8-Su30SM-Weapon-Overhaul/releases/tag/v1.0.0)

实机验证的 Fix3 正式版。未改动公共武器性能。基础弹量不含增弹插件。

The in-game tested Fix3 build preserves shared weapon performance. Base ammunition excludes capacity upgrades.

| 槽位 / Slot | 武器 / Weapon | 基础备弹 / Base ammo |
|---|---|---:|
| SP1 | HVAA | 30 |
| SP2 | QAAM | 24 |
| SP3 | LAGM | 26 |

## 安装与卸载 / Install and remove

适用 ACE COMBAT 8 Steam Build 26581806，需要已配置的 IoStoreLoaderMod。退出游戏和启动器，从 Releases 下载对应 ZIP。解压后只把含同名 .pak、.ucas、.utoc 的专属文件夹放入 IoStoreLoaderMod，沿用原启动器部署。卸载时退出游戏并删除该子目录。

For Steam Build 26581806 with IoStoreLoaderMod. Close the game and launcher. Extract the release ZIP and copy only the folder containing the matching .pak, .ucas and .utoc files into IoStoreLoaderMod. Deploy as usual. To uninstall, close the game and launcher and remove that folder.

**Su-30SM 实验版与正式武装替换版互斥。** 切换时先移出旧包。MiG-31B 实验包使用独立资源。

**Never load both Su-30SM packages together.** Move the old folder outside the loader before switching. The MiG-31B experiment uses separate assets.

保留已测试的原始 ZIP，包内待测说明写于实机测试前。源码仅作技术记录，重建需要未公开的本地输入和工具。

The original ZIPs are unchanged. Pending-test notes inside predate the in-game tests. Build scripts are provided for reference and require local inputs and tools excluded from this repository.

[技术指南](WEAPON-REPLACEMENT.md) · [研究报告](RESEARCH.md) · [基线](VALIDATED-BASELINE.md)

参考 / Reference: [Su-30SM Special Weapon Replacement by AnonXY](https://www.nexusmods.com/acecombat8wingsoftheve/mods/297). 仅用于技术对照，未分发第三方原包。Used for comparison only. The original mod is excluded.
