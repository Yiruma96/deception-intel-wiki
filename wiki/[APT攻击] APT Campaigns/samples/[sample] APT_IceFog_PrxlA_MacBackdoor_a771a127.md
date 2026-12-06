---
title: "[sample] APT_IceFog_PrxlA_MacBackdoor_a771a127（卡巴斯基披露东亚供应链定向APT IceFog/PrxlA 32KB精简macOS后门：精准快打窃密）"
category: APT攻击
platform: macOS
family: IceFog-APT
sha256: a771a1271c388f1ee0e5ae7076b22b4edec2a9509bdbe23ade6a6ad368bc4435
archive_sha256: 24d4259ca92f4ab440893cddc68c432dba20e9bf887160a4b3645939860a04dc
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a771a1271c388f1e\IceFog"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\IceFog (PrxlA).zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - apt_supply_chain_hit_and_run_backdoor
coercion_mechanisms:
  - defense_and_maritime_spear_phish_lure
evasion_techniques:
  - compact_32kb_unsigned_x86_64_implant
  - launchd_persistence
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
---

# [sample] APT_IceFog_PrxlA_MacBackdoor_a771a127（卡巴斯基披露东亚供应链定向APT IceFog/PrxlA 32KB精简macOS后门：精准快打窃密）

> **一句话画像**：Kaspersky 追踪的东亚军工/海事供应链定向“快打（Hit-and-Run）”组织 **IceFog (PrxlA)** 32.7 KB 精简 macOS 后门实样：体积极小、无开发者签名，链接 `AppKit`/`Cocoa` 实现定向文档检索窃密与 `LaunchAgents` 驻留。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `a771a1271c388f1ee0e5ae7076b22b4edec2a9509bdbe23ade6a6ad368bc4435` |
| 归档包 SHA-256 | `24d4259ca92f4ab440893cddc68c432dba20e9bf887160a4b3645939860a04dc` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `IceFog-APT` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `IceFog (PrxlA)/IceFog` / `32,748` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `launchd, wallet_browser` |
| 本地解包实体路径 | [IceFog](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a771a1271c388f1e/IceFog) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a771a1271c388f1e\IceFog`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [IceFog (PrxlA).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/IceFog%20(PrxlA).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\IceFog (PrxlA).zip`) |
| 挂载主事件档案 | [[[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动]] |

## 2. 实际攻击手法与静态逆向实证

- **极轻量级定向 APT 后门对照**：32 KB 无签名 Mach-O 仅保留精准窃密与持久化原语，构成跨十年 macOS APT 体积谱系的下界基线。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_supply_chain_hit_and_run_backdoor`
  - 诱导/胁迫机制：`defense_and_maritime_spear_phish_lure`
  - 规避与对抗特征：`compact_32kb_unsigned_x86_64_implant, launchd_persistence`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。
