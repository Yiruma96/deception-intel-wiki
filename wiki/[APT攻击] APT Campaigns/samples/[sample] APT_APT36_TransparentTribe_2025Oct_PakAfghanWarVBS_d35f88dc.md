---
title: "[sample] APT_APT36_TransparentTribe_2025Oct_PakAfghanWarVBS_d35f88dc（2025-10-18 巴基斯坦APT36/TransparentTribe地缘军政鱼叉Pak_Afghan_War_Impact_on_Northern_Border_India.vbs：多语种随机词典散文注释混淆+伪Zoho域+Telegram）"
category: APT攻击
platform: Windows/VBS
family: APT36-TransparentTribe
sha256: d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87
archive_sha256: 8d9ed83ce9c752146abea2038ce1ea11fbe00b2491f16bb097828cf6cca89a87
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d35f88dce5dcd7a1\d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87.vbs"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_wscript_apt_geopolitical_vbs
  - telegram_bot_api_exfiltration
coercion_mechanisms:
  - pak_afghan_war_india_northern_border_geopolitical_briefing_lure
evasion_techniques:
  - danish_english_nonsense_dictionary_comment_padding_66kb
  - typosquatted_zohmailcloud_com_domain
  - wscript_shell_telegram_exfil
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[APT] Transparent Tribe APT36监控招标邮件ISO镜像诱双击LNK落ObliqueRAT.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
---

# [sample] APT_APT36_TransparentTribe_2025Oct_PakAfghanWarVBS_d35f88dc（2025-10-18 巴基斯坦APT36/TransparentTribe地缘军政鱼叉Pak_Afghan_War_Impact_on_Northern_Border_India.vbs：多语种随机词典散文注释混淆+伪Zoho域+Telegram）

> **一句话画像**：**2025-10-18** 捕获的南亚国家级 APT 组织 **Transparent Tribe（APT36）** 地缘政治鱼叉实样 **`Pak_Afghan_War_Impact_on_Northern_Border_India.vbs`**（66.0 KB，关联仿冒 Zoho 邮箱域 `zohmailcloud[.]com`）：以《巴阿冲突对印度北部边境影响》精准瞄准印度军政与防务研究机构，源码通篇填充**丹麦语/英语荒诞词典散文注释**（`'Overexpressive svinekamme, generaliserende! sirbusk...`）稀释恶意特征，内部暗藏 `WScript.Shell`、`CreateObject`、`IEX` 与 Telegram 控制外传链。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Windows/VBS` / `APT36-TransparentTribe` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Pak_Afghan_War_Impact_on_Northern_Border_India.vbs` / `2025-10-18` / `65,968` 字节 |
| 文件形态 / 静态特征命中 | `vbs` / `wscript.shell, createobject, iex, telegram` |
| 本地解包实体路径 | [d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d35f88dce5dcd7a1/d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87.vbs) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d35f88dce5dcd7a1\d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87.vbs`) |
| 本地加密归档包（密码 `infected`） | [d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87.zip`) |
| 挂载主事件档案 | [[[APT] Transparent Tribe APT36监控招标邮件ISO镜像诱双击LNK落ObliqueRAT]] |

## 2. 实际攻击手法与静态逆向实证

- **跨国 APT 共享“多语种词典散文注释稀释”对抗手法**：与本库 Wave 32 macOS JXA（英文散文注释 `fe77b6b0`）惊人呼应，再次验证“静态解析前强制剥离注释”是端侧 `SG` 的必选预处理步骤。
- **Zoho 邮箱拼写仿冒域 `zohmailcloud[.]com` + 军政防务热点命名**：完整还原南亚 APT 定向情报投递生态。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_wscript_apt_geopolitical_vbs, telegram_bot_api_exfiltration`
  - 诱导/胁迫机制：`pak_afghan_war_india_northern_border_geopolitical_briefing_lure`
  - 规避与对抗特征：`danish_english_nonsense_dictionary_comment_padding_66kb, typosquatted_zohmailcloud_com_domain, wscript_shell_telegram_exfil`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：先剥离全部 VBScript 单引号注释再做词法分析，瞬间暴露核心 `WScript.Shell`/`CreateObject`/`IEX` 与 Telegram 外联，叠加军政主题 `.vbs` 附件高危拦截。
  - **HSDR（高敏行为识别）**：阻断 `wscript.exe` 执行下载/附件 `.vbs` 派生 PowerShell 与外联 Telegram/伪 Zoho 域。
  - **3B-Agent**：针对军政分析报告以 `.vbs` 脚本而非 PDF 分发的明显异常即时阻断。
