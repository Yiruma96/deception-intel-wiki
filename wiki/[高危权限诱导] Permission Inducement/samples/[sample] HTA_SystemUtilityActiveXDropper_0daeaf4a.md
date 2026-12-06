---
title: "[sample] HTA_SystemUtilityActiveXDropper_0daeaf4a（36.3KB Windows假系统工具HTA System Utility：借ActiveX/WScript执行隐蔽二阶段载荷）"
category: 高危权限诱导
platform: Windows/HTA
family: HTA-SystemUtility
sha256: 0daeaf4a0e6669dea15be284451ce0303cea3e811bba5b8b68c9747519c3ec8b
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0daeaf4a0e6669de\0daeaf4a0e6669dea15be284451ce0303cea3e811bba5b8b68c9747519c3ec8b.hta"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\0daeaf4a0e6669dea15be284451ce0303cea3e811bba5b8b68c9747519c3ec8b.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface:
  - windows_hta_fake_system_utility
coercion_mechanisms:
  - fake_windows_system_utility_title_disguise
evasion_techniques:
  - mshta_activex_wscript_shell_execution
  - 36kb_obfuscated_hta_dropper
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
---

# [sample] HTA_SystemUtilityActiveXDropper_0daeaf4a（36.3KB Windows假系统工具HTA System Utility：借ActiveX/WScript执行隐蔽二阶段载荷）

> **一句话画像**：36.3 KB Windows HTA 恶意实样（页面标题伪装系统实用程序 **`System Utility`**）：通过 `mshta.exe` 直接调用 `WScript.Shell` / `ActiveXObject` 绕过浏览器下载沙箱执行二阶段 PowerShell/远控加载，配合中性系统工具标题降低桌面察觉度。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `0daeaf4a0e6669dea15be284451ce0303cea3e811bba5b8b68c9747519c3ec8b` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/HTA` / `HTA-SystemUtility` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `0daeaf4a0e6669dea15be284451ce0303cea3e811bba5b8b68c9747519c3ec8b.hta` / `2025-2026` / `36,362` 字节 |
| 静态脚本与结构特征 | `hta_exec` |
| 本地解包实体路径 | [0daeaf4a0e6669dea15be284451ce0303cea3e811bba5b8b68c9747519c3ec8b.hta](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0daeaf4a0e6669de/0daeaf4a0e6669dea15be284451ce0303cea3e811bba5b8b68c9747519c3ec8b.hta) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0daeaf4a0e6669de\0daeaf4a0e6669dea15be284451ce0303cea3e811bba5b8b68c9747519c3ec8b.hta`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [0daeaf4a0e6669dea15be284451ce0303cea3e811bba5b8b68c9747519c3ec8b.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/0daeaf4a0e6669dea15be284451ce0303cea3e811bba5b8b68c9747519c3ec8b.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\0daeaf4a0e6669dea15be284451ce0303cea3e811bba5b8b68c9747519c3ec8b.zip`) |
| 挂载主事件档案 | [[[事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马]] |

## 2. 实际攻击手法与静态逆向实证

- **中性系统工具标题 HTA 加载器实证**：与 Wave 20 `ShareFile 2026.4` 高仿门户 HTA 及屏外隐身 HTA 构成 Windows HTA 诱导完整三态谱系。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_hta_fake_system_utility`
  - 诱导/胁迫机制：`fake_windows_system_utility_title_disguise`
  - 规避与对抗特征：`mshta_activex_wscript_shell_execution, 36kb_obfuscated_hta_dropper`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。
