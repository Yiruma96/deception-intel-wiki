---
title: "[sample] WinPS1_AnyDeskBackdoor_2025Aug_OfficialRMMTelegramExfil_6f9d22b4（2025-08 武器化合法远控AnydeskBackdoor.ps1：直下官方AnyDesk.exe配置无人值守后门并经Telegram Bot外传ID与密码）"
category: 高危权限诱导
platform: Windows/PS1
family: AnyDesk-RMM-Abuse
sha256: 6f9d22b46c85dd1b555c71a7e5343057da63778378faffca5775ee34b1e9ae69
archive_sha256: dfb20ebcb5f1e7bcab9cdb6e89c245a67041cd625433dd258c85e4414b81b925
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6f9d22b46c85dd1b\6f9d22b46c85dd1b555c71a7e5343057da63778378faffca5775ee34b1e9ae69.ps1"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6f9d22b46c85dd1b555c71a7e5343057da63778378faffca5775ee34b1e9ae69.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_legitimate_rmm_anydesk_abuse
  - telegram_bot_api_exfiltration
coercion_mechanisms:
  - silent_official_rmm_unattended_access_backdoor
evasion_techniques:
  - direct_download_signed_official_anydesk_exe
  - programdata_hidden_install_and_icanhazip_recon
  - telegram_bot_html_credential_exfil
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] PayPal与QuickBooks高额账单邮件界面恐吓致电假客服诱装AnyDesk远控.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
---

# [sample] WinPS1_AnyDeskBackdoor_2025Aug_OfficialRMMTelegramExfil_6f9d22b4（2025-08 武器化合法远控AnydeskBackdoor.ps1：直下官方AnyDesk.exe配置无人值守后门并经Telegram Bot外传ID与密码）

> **一句话画像**：**2025-08-14** 捕获的合法远程协助软件武器化实样 **`AnydeskBackdoor.ps1`**（3.34 KB）：不携带任何自定义远控二进制，而是直接从官方站点 **`hxxp://download[.]anydesk[.]com/AnyDesk[.]exe`** 下载正版签名的 `AnyDesk.exe` 落盘至 `C:\ProgramData\AnyDesk`、静默配置无人值守访问口令，随后借 `icanhazip[.]com` 获取公网 IP 并将目标主机连接 ID 与密码通过 **Telegram Bot API**（`bot7138030645:...`）直传攻击者。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `6f9d22b46c85dd1b555c71a7e5343057da63778378faffca5775ee34b1e9ae69` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/PS1` / `AnyDesk-RMM-Abuse` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `AnydeskBackdoor.ps1` / `2025-08-14` / `3,338` 字节 |
| 文件形态 / 静态特征命中 | `ps1` / `anydesk` |
| 外联与阶段 URL（已去活） | `hxxp://download[.]anydesk[.]com/AnyDesk[.]exe; hxxp://icanhazip[.]com; hxxps://api[.]telegram[.]org/bot7138030645:AAH8l0xFVGPODSR2SZYq1GyUYbAXyUj6bLM/sendMessage?parse_mode=HTML&chat_id=50` |
| 本地解包实体路径 | [6f9d22b46c85dd1b555c71a7e5343057da63778378faffca5775ee34b1e9ae69.ps1](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6f9d22b46c85dd1b/6f9d22b46c85dd1b555c71a7e5343057da63778378faffca5775ee34b1e9ae69.ps1) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6f9d22b46c85dd1b\6f9d22b46c85dd1b555c71a7e5343057da63778378faffca5775ee34b1e9ae69.ps1`) |
| 本地加密归档包（密码 `infected`） | [6f9d22b46c85dd1b555c71a7e5343057da63778378faffca5775ee34b1e9ae69.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/6f9d22b46c85dd1b555c71a7e5343057da63778378faffca5775ee34b1e9ae69.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6f9d22b46c85dd1b555c71a7e5343057da63778378faffca5775ee34b1e9ae69.zip`) |
| 挂载主事件档案 | [[[事件] PayPal与QuickBooks高额账单邮件界面恐吓致电假客服诱装AnyDesk远控]] |

## 2. 实际攻击手法与静态逆向实证

- **100% 正版官方签名 RMM 规避杀软二进制查杀**：与 Wave 28 捕获的 `2026-12-05` 武器化 `ConnectWise ScreenConnect` LNK 共同实证“滥用正版远程桌面工具替代传统 RAT”已成为跨企业社工与勒索初始入侵的主流趋势。
- **Telegram 零基础设施自动化接管**：3.3 KB 脚本即完成“下载官方 RMM → 配置无人值守密码 → 查公网 IP → Telegram 推送凭据”完整自动化闭环。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_legitimate_rmm_anydesk_abuse, telegram_bot_api_exfiltration`
  - 诱导/胁迫机制：`silent_official_rmm_unattended_access_backdoor`
  - 规避与对抗特征：`direct_download_signed_official_anydesk_exe, programdata_hidden_install_and_icanhazip_recon, telegram_bot_html_credential_exfil`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接检出脚本中同时出现 `download.anydesk.com/AnyDesk.exe`、`ProgramData\AnyDesk` 与 `api.telegram.org/bot` 外传逻辑。
  - **HSDR（高敏行为识别）**：对由脚本/终端非交互式静默安装 `AnyDesk`/`ScreenConnect` 并设定无人值守密码（`--set-password`）的高敏运维接管行为强弹窗二次确认或阻断。
  - **3B-Agent**：结合来电客服/账单恐吓/ClickFix 上下文预警非法远程控制接管。
