---
title: "[sample] APT_WildPressure_GuardPython_1448f34f（卡巴斯基披露中东工业APT WildPressure跨平台Python植入体Guard.py：61KB源码与LaunchAgents驻留）"
category: APT攻击
platform: macOS
family: WildPressure-APT
sha256: 1448f34fcde1e6d7df000c38a61c3dd6d5fd304f9ad60cadfa3deb875b6b088f
archive_sha256: 7864bb4e75790e34425b5273b9962985d2cac11458348d1da3962f5a44f6817b
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1448f34fcde1e6d7\Guard.py"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\WildPressure.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - apt_cross_platform_python_implant
  - macos_launchagent_persistence
coercion_mechanisms:
  - targeted_oil_gas_industrial_spear_phish
evasion_techniques:
  - 61kb_pure_python_milum_trojan_guard_py
  - xml_etree_launchd_plist_generation
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
---

# [sample] APT_WildPressure_GuardPython_1448f34f（卡巴斯基披露中东工业APT WildPressure跨平台Python植入体Guard.py：61KB源码与LaunchAgents驻留）

> **一句话画像**：Kaspersky 披露面向中东油气工业的定向间谍组织 **WildPressure** macOS 植入体 `Guard.py`（61.2 KB 完整 Python 源码）：脱离平台编译依赖，使用面向对象模块化线程框架与 `xml.etree.ElementTree` 自动构造 `LaunchAgents` 持久化配置实现跨 Windows/macOS 统一远控。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `1448f34fcde1e6d7df000c38a61c3dd6d5fd304f9ad60cadfa3deb875b6b088f` |
| 归档包 SHA-256 | `7864bb4e75790e34425b5273b9962985d2cac11458348d1da3962f5a44f6817b` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `WildPressure-APT` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `WildPressure/Guard.py` / `61,283` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `脚本源码（无 Mach-O 签名）` |
| 静态高敏行为命中 | `launchd` |
| 本地解包实体路径 | [Guard.py](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1448f34fcde1e6d7/Guard.py) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1448f34fcde1e6d7\Guard.py`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [WildPressure.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/WildPressure.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\WildPressure.zip`) |
| 挂载主事件档案 | [[[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动]] |

## 2. 实际攻击手法与静态逆向实证

- **工业定向纯脚本 APT 实证**：零二进制编译特征却完整实现持久化与多命令调度，印证 `SG + HSDR` 对 Python 脚本写入 `LaunchAgents` 的行为检测价值。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_cross_platform_python_implant, macos_launchagent_persistence`
  - 诱导/胁迫机制：`targeted_oil_gas_industrial_spear_phish`
  - 规避与对抗特征：`61kb_pure_python_milum_trojan_guard_py, xml_etree_launchd_plist_generation`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。
