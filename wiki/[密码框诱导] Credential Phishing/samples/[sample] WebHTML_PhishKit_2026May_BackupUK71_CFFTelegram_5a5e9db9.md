---
title: "[sample] WebHTML_PhishKit_2026May_BackupUK71_CFFTelegram_5a5e9db9（2026-05-07 控制流平坦化HTML钓鱼套件Backup_UK__71.html：124KB空静态DOM+整数数组动态解码+Telegram外传）"
category: 密码框诱导
platform: Web/HTML
family: CFF-Telegram-PhishKit
sha256: 5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd
archive_sha256: b6d931308375afee915c9cdc675d71671f35f0b614a7d68e3cc603b0da78b8a2
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5a5e9db94cd200da\5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - web_obfuscated_html_credential_phish
  - telegram_bot_api_exfiltration
coercion_mechanisms:
  - uk_backup_archive_html_attachment_lure
evasion_techniques:
  - polymorphic_cff_switch_case_obfuscator
  - empty_static_dom_numeric_charcode_dispatch
solvable_layers:
  - SG
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Sneaky 2FA Telegram机器人驱动M365 AiTM与BitB伪造弹窗钓鱼.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
---

# [sample] WebHTML_PhishKit_2026May_BackupUK71_CFFTelegram_5a5e9db9（2026-05-07 控制流平坦化HTML钓鱼套件Backup_UK__71.html：124KB空静态DOM+整数数组动态解码+Telegram外传）

> **一句话画像**：**2026-05-07** 捕获的 **123.6 KB 高强度控制流平坦化 HTML 钓鱼实样 `Backup_UK__71.html`**：与次日 `Core_Journal_Office_2028.html`（`a0e40b9c`，136.9 KB）实证同一商业 HTML 钓鱼混淆器的逐日多态产出——静态源码零 `<title>`、零明文 `<input>`、零品牌词，变量名与字符偏移表每次重随（`parseTimerAll([67,77,77,80,65])`），在浏览器运行后动态展开凭据登录框并借 Telegram `sendMessage` 外传。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/HTML` / `CFF-Telegram-PhishKit` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Backup_UK__71.html` / `2026-05-07` / `123,592` 字节 |
| 网页形态 / 标题 / 特征标记 | `html` / `无静态标题` / `telegram_exfil, js_obf` |
| 本地解包实体路径 | [5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5a5e9db94cd200da/5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5a5e9db94cd200da\5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.html`) |
| 本地加密归档包（密码 `infected`） | [5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.zip`) |
| 挂载主事件档案 | [[[事件] Sneaky 2FA Telegram机器人驱动M365 AiTM与BitB伪造弹窗钓鱼]] |

## 2. 实际攻击手法与静态逆向实证

- **连日双实样证明商业混淆 HTML 钓鱼套件已全面抛弃静态 `<form>` 表单**：强化评审委员会对“端侧浏览器运行期 DOM 打标（`page-tagger`）”必要性的认知。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_obfuscated_html_credential_phish, telegram_bot_api_exfiltration`
  - 诱导/胁迫机制：`uk_backup_archive_html_attachment_lure`
  - 规避与对抗特征：`polymorphic_cff_switch_case_obfuscator, empty_static_dom_numeric_charcode_dispatch`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检测 100 KB+ 零可见静态 DOM 却密布 `switch-case` 状态机与 `window[fn([int...])]` 动态分派的钓鱼附件。
  - **page-tagger / 3B-Agent**：在页面执行完 JS 渲染出真实密码输入框后实施语义与品牌冲突打标并阻断 Telegram 外传。
