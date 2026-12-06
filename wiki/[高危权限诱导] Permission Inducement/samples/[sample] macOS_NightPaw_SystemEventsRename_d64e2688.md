---
title: "[sample] macOS_NightPaw_SystemEventsRename_d64e2688（2025 NightPaw后门：借osascript操控System Events篡改进程名并实施截屏键录）"
category: 高危权限诱导
platform: macOS
family: NightPaw
sha256: d64e2688344c685c4156819156bdb15630d1168314b21c919eee5540b1beb54a
archive_sha256: 0014ef3edb8e23d9e1a6fd0386ee88f35a57c9b06830ed488c29b4c13d0c5013
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d64e2688344c685c\7bb9b3ea882db648578ea396a9a8cec5.bin"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\NightPaw.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_appleevents_system_events_abuse
  - macos_screen_and_key_capture
coercion_mechanisms:
  - appleevents_automation_permission_coercion
evasion_techniques:
  - osascript_system_events_process_name_spoofing
  - compact_73kb_adhoc_x86_64_implant
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] macOS窃密家族诱导批准AppleEvents自动化控制权限操纵备忘录与终端越权导出私密助记词及受保护文件案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
---

# [sample] macOS_NightPaw_SystemEventsRename_d64e2688（2025 NightPaw后门：借osascript操控System Events篡改进程名并实施截屏键录）

> **一句话画像**：2025 年 Moonlock Lab 披露的 `NightPaw` 实样（73.3 KB ad-hoc x86_64，`codesign_id=nightpaw-...`）：直接调用 `osascript -e 'tell application "System Events" to set name of first process...'` 借 AppleEvents 自动化权限在运行时篡改进程展示名隐匿自身，同步执行截屏/按键监控。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `d64e2688344c685c4156819156bdb15630d1168314b21c919eee5540b1beb54a` |
| 归档包 SHA-256 | `0014ef3edb8e23d9e1a6fd0386ee88f35a57c9b06830ed488c29b4c13d0c5013` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `NightPaw` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `NightPaw/7bb9b3ea882db648578ea396a9a8cec5.bin` / `73,360` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Ad-Hoc 临时签名` (`id=nightpaw-55554944bc33838a92403baf8d0de86a77760c5e`) |
| 静态高敏行为命中 | `osascript, screen_or_key_capture` |
| 本地解包实体路径 | [7bb9b3ea882db648578ea396a9a8cec5.bin](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d64e2688344c685c/7bb9b3ea882db648578ea396a9a8cec5.bin) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d64e2688344c685c\7bb9b3ea882db648578ea396a9a8cec5.bin`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [NightPaw.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/NightPaw.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\NightPaw.zip`) |
| 挂载主事件档案 | [[[事件] macOS窃密家族诱导批准AppleEvents自动化控制权限操纵备忘录与终端越权导出私密助记词及受保护文件案]] |

## 2. 实际攻击手法与静态逆向实证

- **AppleEvents 进程更名隐匿实证**：二进制明文包含两条针对 `System Events` 修改前台/目标进程名称的 `osascript` 指令及 `screen_or_key_capture` 能力，证明滥用 AppleEvents 不仅用于窃密，还被用于动态 UI/进程伪装。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_appleevents_system_events_abuse, macos_screen_and_key_capture`
  - 诱导/胁迫机制：`appleevents_automation_permission_coercion`
  - 规避与对抗特征：`osascript_system_events_process_name_spoofing, compact_73kb_adhoc_x86_64_implant`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。
