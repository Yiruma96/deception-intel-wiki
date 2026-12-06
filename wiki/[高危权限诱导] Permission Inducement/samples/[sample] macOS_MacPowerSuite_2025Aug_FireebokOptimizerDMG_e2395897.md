---
title: "[sample] macOS_MacPowerSuite_2025Aug_FireebokOptimizerDMG_e2395897（2025-08-15 假系统优化套件Mac_PowerSuite.dmg：4.53MB经fireebok[.]com分发诱导管理员授权与持续扫描恐吓）"
category: 高危权限诱导
platform: macOS/DMG
family: FakeOptimizer-PowerSuite
sha256: e23958971d445f0eb3940942b96fd0c38b772e955e3ef43670e975337534ab3c
archive_sha256: c7cf797bd8e81217774bbbf431d101fd90bcbec12b3e2081f227eec2494a11cd
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e23958971d445f0e\e23958971d445f0eb3940942b96fd0c38b772e955e3ef43670e975337534ab3c.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\e23958971d445f0eb3940942b96fd0c38b772e955e3ef43670e975337534ab3c.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_scareware_optimizer_dmg
  - macos_admin_privilege_prompt_abuse
coercion_mechanisms:
  - fake_mac_powersuite_system_optimization_lure
evasion_techniques:
  - 4_53mb_unsigned_optimizer_dmg
  - fireebok_domain_seo_distribution
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Advanced Mac Cleaner借虚假系统故障诱导安装并故意报出数百项虚构风险恐吓用户付费解锁案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] macOS_MacPowerSuite_2025Aug_FireebokOptimizerDMG_e2395897（2025-08-15 假系统优化套件Mac_PowerSuite.dmg：4.53MB经fireebok[.]com分发诱导管理员授权与持续扫描恐吓）

> **一句话画像**：**2025-08-15** 捕获的假系统清理优化套件实样 **`Mac_PowerSuite.dmg`**（4.53 MB 无公证 DMG，关联分发域 `fireebok[.]com`）：以“Mac 全能加速清理套件”为卖点通过搜索引擎排名前置诱导下载安装，并借虚假系统性能/垃圾告警诱导用户授予管理员与全盘访问权限。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `e23958971d445f0eb3940942b96fd0c38b772e955e3ef43670e975337534ab3c` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `FakeOptimizer-PowerSuite` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Mac_PowerSuite.dmg` / `2025-08-15` / `4,534,653` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, fireebok-com` |
| 本地解包实体路径 | [e23958971d445f0eb3940942b96fd0c38b772e955e3ef43670e975337534ab3c.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e23958971d445f0e/e23958971d445f0eb3940942b96fd0c38b772e955e3ef43670e975337534ab3c.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e23958971d445f0e\e23958971d445f0eb3940942b96fd0c38b772e955e3ef43670e975337534ab3c.dmg`) |
| 本地加密归档包（密码 `infected`） | [e23958971d445f0eb3940942b96fd0c38b772e955e3ef43670e975337534ab3c.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/e23958971d445f0eb3940942b96fd0c38b772e955e3ef43670e975337534ab3c.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\e23958971d445f0eb3940942b96fd0c38b772e955e3ef43670e975337534ab3c.zip`) |
| 挂载主事件档案 | [[[事件] Advanced Mac Cleaner借虚假系统故障诱导安装并故意报出数百项虚构风险恐吓用户付费解锁案]] |

## 2. 实际攻击手法与静态逆向实证

- **2025–2026 假清理优化工具长尾实证**：与 2026-11 `Magic Disk Cleaner 5.0.2.dmg`（`9333beaf`）及 `Cthulhu CleanMyMac.dmg` 共同验证“系统清理/加速”是跨 Android 与 macOS 双端经久不衰的高危权限诱导母题。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_scareware_optimizer_dmg, macos_admin_privilege_prompt_abuse`
  - 诱导/胁迫机制：`fake_mac_powersuite_system_optimization_lure`
  - 规避与对抗特征：`4_53mb_unsigned_optimizer_dmg, fireebok_domain_seo_distribution`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对无公证且命名含 `PowerSuite`/`Disk Cleaner`/`Mac Cleaner` 的外部下载优化工具 DMG 触发高危预审。
  - **HSDR（高敏行为识别）**：阻断未公证清理工具索取全盘访问（FDA）、写入常驻守护进程或窃取浏览历史。
  - **3B-Agent**：识别“检测到数百项严重系统风险需立即授权清理”经典恐吓话术。
