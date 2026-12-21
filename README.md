# AC8 Su-30SM Weapon Overhaul

[下载 / Download v1.0.1](https://github.com/Tenryu0/AC8-Su30SM-Weapon-Overhaul/releases/tag/v1.0.1) · [旧版主包 / v1.0.0](https://github.com/Tenryu0/AC8-Su30SM-Weapon-Overhaul/releases/tag/v1.0.0)

## v1.0.1：HVAA 的 R-77 外观 / R-77 visuals for HVAA

机库和实战中的 HVAA 均换成游戏内 Su-35S 6AAM 使用的 R-77 弹体外观。这样选是为了让苏-30SM 的机腹挂载观感更合理，也让弹体外观与游戏对 HVAA 的 FOX 3（主动雷达制导空空弹）称呼一致。这是游戏内的设计取舍，不是对真实机型挂载认证的说明。HVAA 性能、30/16 弹量及其他武器槽位均未改动。本版已由作者实机验收。

The hangar and in-flight HVAA now use the R-77 model from the in-game Su-35S 6AAM. This makes the Su-30SM's under-fuselage loadout look more plausible and better matches the game's FOX 3 callout for HVAA. It is a visual design choice, not a claim about certified real-world loadouts. Weapon behavior, 30/16 ammunition, and the other slots are unchanged. The owner accepted this build in-game.

升级时先退出游戏并移除旧主包。有需要可先用 [Fix B](https://github.com/Tenryu0/AC8-Su30SM-Weapon-Overhaul/releases/tag/v1.0.1-fix-b.1) 正常购买 HVAA，退出后移除 Fix B，再换回主包。不要叠装。附件沿用验收 ZIP 原名。

Close the game and remove the old main package before upgrading. If HVAA is still locked in SP1, use the optional [Fix B purchase bridge](https://github.com/Tenryu0/AC8-Su30SM-Weapon-Overhaul/releases/tag/v1.0.1-fix-b.1) normally, then remove it before installing this main package. Do not stack them. The attachment retains the accepted ZIP's original filename.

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

## 许可范围

以提交 `006de4a0f5a960134752afbb520df1fa5513febd` 为界，此后由 Tenryu0 新增且独立享有版权的原创内容适用 [MIT + NO CLAUDE (MITNC-1.0)](LICENSE-MITNC)。第 2 条排除 Anthropic 等指定主体，并保留独立用户为自身目的选择工具的权利。此前版本、上游代码、第三方贡献、游戏资源及其原有授权保持不变。

## License scope

[MIT + NO CLAUDE (MITNC-1.0)](LICENSE-MITNC) applies to new original contributions solely owned by Tenryu0 introduced after commit `006de4a0f5a960134752afbb520df1fa5513febd`. Section 2 excludes Anthropic and other defined parties while preserving independent users’ choice of tools for their own purposes. Prior versions, upstream code, third-party contributions and game assets retain their existing terms.
