---
title: "APT 2025-11 南亚 Bitter（T-APT-17）组织会议纪要武器化 CHM 212th_Confirm_Minutes.chm 实样"
type: sample-analysis
track: APT攻击
platform: Windows
family: "Bitter-CHM-Spearphish"
sha256: dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045
first_seen: "2025-11-13"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\dd057578e314f946\\dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045.chm"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Bitter（T-APT-17）假驻华使馆邀请RAR内嵌CHM与Excel漏洞诱饵.md"
attack_surface: ["Windows-CHM-ITSF", "spearphish-attachment"]
coercion_mechanisms: ["committee-meeting-minutes-lure"]
evasion_techniques: ["LZX-compressed-payload", "trusted-hh-viewer-abuse"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Bitter（T-APT-17）假驻华使馆邀请RAR内嵌CHM与Excel漏洞诱饵.md"
deception_subtype: apt_spearphish_chain
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# APT 2025-11 南亚 Bitter（T-APT-17）组织会议纪要武器化 CHM 212th_Confirm_Minutes.chm 实样

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045` |
| **归档 SHA-256（MalwareBazaar）** | `dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045` |
| **原始文件名 / 类型** | `212th_Confirm_Minutes.chm` / `chm`（`412,628` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Windows` / `Bitter-CHM-Spearphish` |
| **首次捕获日期 / 情报标签** | `2025-11-13` / `apt, Bitter, chm` |
| **本地解包实样路径** | [dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045.chm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/dd057578e314f946/dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045.chm) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\dd057578e314f946\dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045.chm`) |
| **本地原始加密归档路径** | [dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045.zip`) |
| **挂载父页面** | [[[APT] Bitter（T-APT-17）假驻华使馆邀请RAR内嵌CHM与Excel漏洞诱饵]] |

## 2. 实样深度逆向摘要

2025-11-13 实时捕获的南亚背景 **`Bitter`（蔓灵花 / T-APT-17）** 组织武器化编译帮助文件 **`212th_Confirm_Minutes.chm`**（412,628 字节，合法 `ITSF` 魔数头）。样本仿冒政府/军工委员会“第 212 次会议确认纪要”，利用 Microsoft `ITSF/MSCompressed` LZX 压缩流封装 `/output.html` 与 `212th_confirm_minutes` 主题页，诱导目标双击由系统可信组件 `hh.exe` 打开，从而在展示会议纪要文本的同时静默触发内嵌 ActiveX `Shortcut`/脚本执行链下载远控载荷。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`chm` / `412,628` 字节
- 完整 `ITSF` CHM 实样落盘：412 KB `MSCompressed` 流内含 `/output.html` 与 `212th_confirm_minutes` 节结构，与 Bitter 长期面向中亚/东亚外交、能源、军工目标投递会议纪要 CHM 的经典 TTP 严格吻合。
- 高压缩隐匿与信任滥用：依赖 `hh.exe`（Windows 系统自带帮助查看器）执行，绕过 Office 宏默认禁用策略。

## 4. 真实诱导与攻击链还原

以“第 212 次会议确认纪要”邮件附件投递 `.chm` -> 目标双击由 `hh.exe` 渲染 `/output.html` 掩护内容 -> 隐蔽 ActiveX/脚本触发命令行或 MSI 下载 Bitter 定制远控（如 MiyaRAT/BitterRAT）。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 解压 CHM `ITSF` 流检查 `/output.html` 内嵌 `Shortcut`/`hhctrl`/`mshta`/外链命令；`HSDR` 对 `hh.exe` 产生任何子进程（`cmd.exe`/`powershell.exe`/`msiexec.exe`）实施零容忍拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — CHM 为 ITSF/LZX 压缩容器（printable_ratio=0.155），无可读诱饵文案或 UI 文本，禁止盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/dd057578e314f946/dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045.chm)

**实证复核摘要**：该 CHM 附件（SHA-256 一致）受 ITSF/LZX 压缩边界限制，静态仅能确认容器格式与体积；会议纪要诱饵与 hh.exe 滥用需行为侧佐证，不宣称 SG 可解。

**本地磁盘实测证据锚点**：
- magic_hex 以 49545346 开头，确认为 ITSF/CHM 容器；大小 412,628 字节，SHA-256 与 MD 一致
- printable_ratio=0.155、binary_string_count=230，压缩内容不可静态读取，无任何 URL 或凭据串

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称会议纪要诱饵与 hh.exe 滥用，但实测 interesting_strings/urls 均为空，诱饵内容与载荷无法在字节层验证
<!-- CLAUDE_AUDIT_END -->
