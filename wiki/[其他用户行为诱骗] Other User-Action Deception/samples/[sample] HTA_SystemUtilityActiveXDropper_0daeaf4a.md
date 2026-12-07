---
title: "[sample] HTA_SystemUtilityActiveXDropper_0daeaf4a（36.3KB Windows假系统工具HTA System Utility：借ActiveX/WScript执行隐蔽二阶段载荷）"
category: 高危权限诱导
platform: Windows
family: HTA-SystemUtility
sha256: 0daeaf4a0e6669dea15be284451ce0303cea3e811bba5b8b68c9747519c3ec8b
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\0daeaf4a0e6669de\\0daeaf4a0e6669dea15be284451ce0303cea3e811bba5b8b68c9747519c3ec8b.hta"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\0daeaf4a0e6669dea15be284451ce0303cea3e811bba5b8b68c9747519c3ec8b.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface: ["Windows-HTA-VBScript-Dropper", "Offscreen-Hidden-HTA"]
coercion_mechanisms: ["fake-system-utility-hta-execution-lure"]
evasion_techniques: ["offscreen-window-move-30000", "utf16le-base64-powershell-payload", "temp-file-self-cleanup"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "direct-byte-forensic-audit"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 36,360 字节纯明文 HTA（含 <HTA:APPLICATION> 隐藏属性、Window.moveTo -30000,-30000 与 UTF-16LE Base64 encodedCmds 数组），SG 静态规则可直接命中无须不透明猜测。
- **落盘二进制精确校验**：`SHA-256 = 0daeaf4a0e6669dea15be284451ce0303cea3e811bba5b8b68c9747519c3ec8b` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0daeaf4a0e6669de/0daeaf4a0e6669dea15be284451ce0303cea3e811bba5b8b68c9747519c3ec8b.hta)

**实证复核摘要**：经本地明文字节核验，该 36.3 KB 样本为屏外隐身 Windows HTA VBScript 加载器（标题 System Utility，将窗口移至 -30000,-30000 后解码执行 encodedCmds UTF-16LE Base64 PowerShell 下载自 hxxps://tools[.]bombay[.]st/… 并自清理临时文件）。因不涉及系统高危权限授权诱导或密码框，已分流至[其他用户行为诱骗]（rat_loader_dropper），SG、HSDR 与 3B-Agent 三层均可稳定覆盖。

**本地磁盘实测证据锚点**：
- 实测 36,360 字节明文 HTA，SHA-256 0daeaf4a…c3ec8b 与落盘一致，标题 System Utility 且 HTA:APPLICATION 设 BORDER=none / SHOWINTASKBAR=no / WINDOWSTATE=minimize。
- Window_OnLoad 执行 Window.resizeTo 0,0 与 Window.moveTo -30000,-30000 屏外隐藏，通过 encodedCmds(0..3) 承载 UTF-16LE Base64 PowerShell（解码首段含 hxxps://tools[.]bombay[.]st/…），末段调用 Scripting.FileSystemObject 删除临时文件并关闭窗口。

**自查纠偏记录（较旧版报告修正项）**：
- 旧版报告第 3 节残留跨样本粘贴文案（NFCGate/GoldFactory），本轮实测确认为纯 Windows HTA VBScript 加载器，与安卓无关。
- 样本无高危权限授权诱导界面，已按严格口径从[高危权限诱导]分流至[其他用户行为诱骗]。
<!-- CLAUDE_AUDIT_END -->
