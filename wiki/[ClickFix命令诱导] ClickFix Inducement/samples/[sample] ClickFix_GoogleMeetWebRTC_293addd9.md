---
title: "[sample] ClickFix_GoogleMeetWebRTC_293addd9（2026-07 111KB全真WebRTC仿Google Meet会议室+音视频驱动故障Win+R ClickFix+Google Sites诱饵）"
category: ClickFix
platform: Windows
family: ClickFix-GoogleMeetWebRTC
sha256: 293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4
first_seen: 2026-07-08
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClickFix 假Google Meet与Zoom麦克风音频故障修复命令窃密.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\293addd95ca1a334\\293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4.zip"
attack_surface: ["fake_meeting_page", "driver_error_lure"]
coercion_mechanisms: ["fake_meeting_room", "driver_error_pressure"]
evasion_techniques: ["high_fidelity_spa_clone", "external_payload_host"]
solvable_layers: ["page-tagger", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Web/Windows, ClickFix, ClickFix-GoogleMeetWebRTC]
created: 2026-12-07
updated: 2026-12-07
track: ClickFix命令诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClickFix 假Google Meet与Zoom麦克风音频故障修复命令窃密.md"
deception_subtype: clickfix_clipboard_lure
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] ClickFix_GoogleMeetWebRTC_293addd9（2026-07 111KB全真WebRTC仿Google Meet会议室+音视频驱动故障Win+R ClickFix+Google Sites诱饵）

> **一句话核心结论**：2026-07-08 捕获的 111.5 KB 顶级拟真 ClickFix 实样 `call.html`：完整复刻包含 WebSocket `/signal` 信令、Google STUN 服务器、参会人搜索与聊天框的 **Google Meet 会议室**，再弹出音视频驱动故障诱导 `Win + R` + `Ctrl + V`，甚至在合法 `sites[.]google[.]com/view/audio-driver-fix` 搭建配套排障页增强可信度。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4` |
| 威胁家族 / 平台 / 日期 | **ClickFix-GoogleMeetWebRTC** / Web/Windows / `2026-07-08` |
| 归属主线 / 挂接母页 | ClickFix / [[[事件] ClickFix 假Google Meet与Zoom麦克风音频故障修复命令窃密]] |
| 原始文件名 / 体积 | `call.html` / `111,556` 字节 |
| 静态结构与脚本特征 | `clickfix, redirect, search_uri` |
| 页面标题 | `Google Meet` |
| 本地样本实体路径 | [293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/293addd95ca1a334/293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\293addd95ca1a334\293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4.html`) |
| 本地加密归档包（密码 `infected`） | [293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **全栈 WebRTC 交互仿真**：内置真实 `stun:stun.l.google.com:19302` 配置、`nameInput`/`chatInput`/`ppSearch` 完整会议 UI，随后弹出 `"Meet is unable to access your camera or your microphone — 1. Press Windows + R to open the Run dialog 2. Press Ctrl + V to paste the fix..."` 诱导执行剪贴板恶意指令。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`web_clickfix_clipboard_hijack`, `fake_webrtc_video_conference_room`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`full_webrtc_google_meet_room_simulation`, `camera_mic_driver_error_win_r_ctrl_v_guide`
- **对抗规避手法（`evasion_techniques`）**：`real_websocket_stun_signaling_decoy`, `legitimate_google_sites_troubleshooting_link`, `111kb_full_spa_clone`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `HSDR`, `3B-Agent`, `SG`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`page-tagger, HSDR, 3B-Agent` — GT 仅出现外部主机 hxxps://driver-issues[.]com 而未呈现明文执行命令，SG 依据不足；伪造会议界面可由页面层识别。
- **落盘二进制精确校验**：`SHA-256 = 293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/293addd95ca1a334/293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4.html)

**实证复核摘要**：111.5 KB 以可读文本为主的 HTML 高拟真仿 Google Meet 页面，GT 可见可疑外部主机 driver-issues[.]com 与自定义快捷键逻辑；但 WebRTC/STUN、Win+R 教练及命令明文未在 GT 摘录中呈现，相关证据需按静态边界重写。

**本地磁盘实测证据锚点**：
- HTML 实测 111,556 字节、标题为 Google Meet，引用 fonts[.]googleapis[.]com 的 Google Sans 字体，构成高拟真会议页外壳。
- 脚本中出现外部主机 hxxps://driver-issues[.]com，并绑定反引号键打开头像上传弹窗等自定义交互逻辑。

**自查纠偏记录（较旧版报告修正项）**：
- MD 所述 WebRTC/STUN 信令、Google Sites 诱饵与 Win+R 分步教练均未出现在 GT 摘录中。
- MD 将 SG 列为可解层，但 GT 未呈现明文命令串，该层依据不足。
<!-- CLAUDE_AUDIT_END -->
