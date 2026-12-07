---
title: "[sample] WinPS1_AnyDeskBackdoor_2025Aug_OfficialRMMTelegramExfil_6f9d22b4（2025-08 武器化合法远控AnydeskBackdoor.ps1：直下官方AnyDesk.exe配置无人值守后门并经Telegram Bot外传ID与密码）"
category: 高危权限诱导
platform: Windows
family: AnyDesk-RMM-Abuse
sha256: 6f9d22b46c85dd1b555c71a7e5343057da63778378faffca5775ee34b1e9ae69
archive_sha256: dfb20ebcb5f1e7bcab9cdb6e89c245a67041cd625433dd258c85e4414b81b925
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6f9d22b46c85dd1b\\6f9d22b46c85dd1b555c71a7e5343057da63778378faffca5775ee34b1e9ae69.ps1"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\6f9d22b46c85dd1b555c71a7e5343057da63778378faffca5775ee34b1e9ae69.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["powershell_rmm_dropper", "telegram_bot_exfiltration"]
coercion_mechanisms: ["silent_unattended_remote_access_backdoor"]
evasion_techniques: ["programdata_staging", "self_deletion", "telegram_bot_c2_channel"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] PayPal与QuickBooks高额账单邮件界面恐吓致电假客服诱装AnyDesk远控.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] PayPal与QuickBooks高额账单邮件界面恐吓致电假客服诱装AnyDesk远控.md"
deception_subtype: commercial_rmm_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`commercial_rmm_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本为 3,338 字节纯文本 PowerShell，下载安装 AnyDesk、生成随机口令及 Telegram 外传命令均以可读字节直接呈现，无打包或混淆，静态字符串层可完整解析。
- **落盘二进制精确校验**：`SHA-256 = 6f9d22b46c85dd1b555c71a7e5343057da63778378faffca5775ee34b1e9ae69` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6f9d22b46c85dd1b/6f9d22b46c85dd1b555c71a7e5343057da63778378faffca5775ee34b1e9ae69.ps1)

**实证复核摘要**：该样本为 3,338 字节明文 PowerShell 脚本，实测 SHA-256 与报告一致，文件头以 '[Net.Ser' 起始，无编译或混淆层。脚本从 hxxp://download[.]anydesk[.]com/AnyDesk[.]exe 下载并以 --install 参数静默安装至 C:\ProgramData\AnyDesk，同时生成随机口令与随机用户名，符合劫持合法 RMM 建立无人值守访问的后门模式。脚本随后经 hxxp://icanhazip[.]com 获取公网 IP，将主机 RAM/磁盘/CPU 信息拼装为 HTML 并经 hxxps://api[.]telegram[.]org 的 Bot API 外传，最后自删除。静态边界：AnyDesk.exe 本体及其签名不在 ground_truth 内，报告所称『AnyDesk ID 与密码外传』亦未在可见字节片段中证实，仅能确认随机口令生成与系统信息外传。

**本地磁盘实测证据锚点**：
- 实测文件 3,338 字节、SHA-256 为 6f9d22b46c85dd1b555c71a7e5343057da63778378faffca5775ee34b1e9ae69，文件头 magic 为 5b4e65742e536572（即 '[Net.Ser'），确认为纯文本 PowerShell，无打包/加密层。
- text_head 显示脚本设置 TLS1.2 后自 hxxp://download[.]anydesk[.]com/AnyDesk[.]exe 下载 AnyDesk，并以 cmd.exe /c … --install C:\ProgramData\AnyDesk 静默安装，同时生成 12 位随机口令与 5 位随机用户名。
- text_tail 显示脚本经 hxxp://icanhazip[.]com 获取公网 IP，将主机 RAM/磁盘/CPU 信息经 hxxps://api[.]telegram[.]org/bot7138030645:…（令牌已截断）/sendMessage 外传，最后以 Remove-Item -Path $MyInvocation.MyCommand.Path 自删除。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告称经 Telegram 外传 AnyDesk『连接 ID 与密码』，但 ground_truth 可见的 text_head/text_tail 仅见 RAM/磁盘/CPU/公网 IP 等系统信息拼装，ID 与密码字段不在可见字节中，无法证实。
- 原报告称下载『正版签名』AnyDesk.exe，ground_truth 仅含官方下载 URL，未包含该 exe 本体或其签名核验结果。
- 原始交付名 AnydeskBackdoor.ps1、首次捕获日期 2025-08-14 及 parent_event（PayPal/QuickBooks 诱装 AnyDesk 事件）在 ground_truth 中无对应字节或元数据，属外部上下文而非样本实测。
<!-- CLAUDE_AUDIT_END -->
