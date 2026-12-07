---
title: "[sample] APT_SideCopy_2025May_IndiaBlackoutDrillLNK_90118833（2025-05-07 南亚SideCopy APT蹭印度全国防空停电演习热点LNK Blackout-Rehearsal-Plan.pdf.lnk：Edge PDF图标+脱字符^逐字混淆msiexec远端静默安装）"
category: APT攻击
platform: Windows
family: SideCopy-APT
sha256: 9011883354aecb42135e1793f2b7f4329e97a4df84e072769301c13fb310464e
archive_sha256: bd1812857846bfddc0ba972a61154cb9fcd72c79fa8e3502b687d26015880a43
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9011883354aecb42\\9011883354aecb42135e1793f2b7f4329e97a4df84e072769301c13fb310464e.lnk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\9011883354aecb42135e1793f2b7f4329e97a4df84e072769301c13fb310464e.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["windows_lnk_spearphish", "lolbin_msiexec_remote_msi"]
coercion_mechanisms: ["blackout_drill_event_lure", "pdf_icon_double_extension_spoof"]
evasion_techniques: ["caret_character_command_obfuscation", "remote_https_quiet_msi_install"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] SideCopy仿冒防务通知借双扩展名文档图标LNK投放远控木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] SideCopy仿冒防务通知借双扩展名文档图标LNK投放远控木马.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_SideCopy_2025May_IndiaBlackoutDrillLNK_90118833（2025-05-07 南亚SideCopy APT蹭印度全国防空停电演习热点LNK Blackout-Rehearsal-Plan.pdf.lnk：Edge PDF图标+脱字符^逐字混淆msiexec远端静默安装）

> **一句话画像**：**2025-05-07**（恰逢印度全国民防停电演习当日！）捕获的南亚 **SideCopy APT** 热点事件鱼叉实样 `Blackout-Rehearsal-Plan.pdf.lnk`（2.15 KB）：以 Edge PDF 图标（`msedge.exe`）与 `.pdf.lnk` 双扩展名伪装官方《停电演习预案》PDF，通过 `cmd.exe` 的脱字符 `^` 对整条静默远端 MSI 安装指令及 `gchindia[.]com/lib/pdf/Blackout-Rehearsal-Plan/...` 实施**逐字符插 `^` 混淆**规避静态规则检测。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `9011883354aecb42135e1793f2b7f4329e97a4df84e072769301c13fb310464e` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Windows/LNK` / `SideCopy-APT` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Blackout-Rehearsal-Plan.pdf.lnk` / `2025-05-07` / `2,151` 字节 |
| 文件形态 / 静态特征标记 | `lnk` / `lnk` |
| 本地解包实体路径 | [9011883354aecb42135e1793f2b7f4329e97a4df84e072769301c13fb310464e.lnk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9011883354aecb42/9011883354aecb42135e1793f2b7f4329e97a4df84e072769301c13fb310464e.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9011883354aecb42\9011883354aecb42135e1793f2b7f4329e97a4df84e072769301c13fb310464e.lnk`) |
| 本地加密归档包（密码 `infected`） | [9011883354aecb42135e1793f2b7f4329e97a4df84e072769301c13fb310464e.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/9011883354aecb42135e1793f2b7f4329e97a4df84e072769301c13fb310464e.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9011883354aecb42135e1793f2b7f4329e97a4df84e072769301c13fb310464e.zip`) |
| 挂载主事件档案 | [[[APT] SideCopy仿冒防务通知借双扩展名文档图标LNK投放远控木马]] |

## 2. 实际攻击手法与静态逆向实证

- **地缘热点“当日武器化”速度实证**：2025 年 5 月 7 日印度全国实施防空停电模拟演习（Operation Abhyaas），SideCopy 当日即投递精准贴合该主题的防务/公务 LNK 诱饵，并配套仿冒印度本地机构风格的域路径 `gchindia[.]com/lib/pdf/Blackout-Rehearsal-Plan/...`。
- **逐字符 `^` 混淆实证**：ShellLink 参数逐字插入 Windows 命令解释器转义符 `^`（将工具名、参数与协议域名彻底打散），常规未做 `^` 归一化的正则引擎极易漏报。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_lnk_spear_phish_shortcut, windows_lolbin_cmd_msiexec_remote_install`
  - 诱导/胁迫机制：`india_may2025_civil_defense_blackout_rehearsal_lure, msedge_pdf_icon_double_ext_spoof`
  - 规避与对抗特征：`caret_character_by_character_cmd_obfuscation, remote_https_msi_quiet_install_gchindia`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：在 ShellLink 参数解析流水线中强制执行 `^` 与多余引号归一化预处理，还原远端静默 MSI 安装行为并结合 `msedge.exe` 图标 + `.pdf.lnk` 双扩展名秒级阻断。
  - **HSDR（高敏行为识别）**：拦截由 `explorer.exe -> cmd.exe -> msiexec.exe` 从公网 HTTPS 直接静默安装未签名 MSI 的高危进程链。
  - **3B-Agent**：结合热点公务 PDF 诱饵语义与可执行快捷方式属性给出高可信 APT 告警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 2,151 字节 LNK 全部为明文 UTF-16/ASCII 字符串，cmd 目标、脱字符混淆命令行与远端 URL 均可静态解析，SG 可解。
- **落盘二进制精确校验**：`SHA-256 = 9011883354aecb42135e1793f2b7f4329e97a4df84e072769301c13fb310464e` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9011883354aecb42/9011883354aecb42135e1793f2b7f4329e97a4df84e072769301c13fb310464e.lnk)

**实证复核摘要**：LNK 明文字节完整验证：目标为 cmd.exe，参数以逐字符脱字符混淆后执行 msiexec /q /i，从 hxxps://gchindia[.]com/lib/pdf/Blackout-Rehearsal-Plan/wins/ 拉取远端 MSI 静默安装，图标借用 msedge.exe 伪装 PDF 文档。该结构与此前 SideCopy 系列 LNK 鱼叉投递手法一致，可作为真实在野样本保留。演习时间点与 APT 归属为外部背景信息，非字节可证事实，证据文本宜与之分层。

**本地磁盘实测证据锚点**：
- LNK 目标解析为 C:\Windows\System32\cmd[.]exe，参数为 /c m^s^i^e^x^e^c[.]exe /q /i ...，以脱字符逐字符混淆执行静默安装。
- 远端载荷指向 h^t^t^p^s^:^/^/^g^c^h^i^n^d^i^a[.]^c^o^m/^l^i^b^/^p^d^f^/^B^l^a^c^k^o^u^t^-^R^e^h^e^a^r^s^a^l^-^P^l^a^n^/^w^i^n^s^/（defanged），须经 cmd 还原后方可执行。
- 图标引用 %ProgramFiles%\Microsoft\Edge\Application\msedge[.]exe 伪装 PDF 文档，lnk_asc 另见 team-alpha 与本地 SID S-1-5-21-3891014598-3777235882-1531087752-1001。

**自查纠偏记录（较旧版报告修正项）**：
- 原始交付名 Blackout-Rehearsal-Plan.pdf.lnk 中的 .pdf 双后缀无法由 LNK 字节直接验证，lnk_u16 仅见 Blackout Rehearsal Plan 描述片段。
- 2025-05-07 恰逢印度民防停电演习的时间线及 SideCopy APT 归属属外部情报背景，非 ground_truth 可证字节事实，应与实测证据分层表述。
<!-- CLAUDE_AUDIT_END -->
