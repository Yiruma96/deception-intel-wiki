---
title: "[sample] macOS_ChillyHell_2025SignedBackdoor_9a2f76fe（2025 Jamf披露有效签名模块化后门ChillyHell：Developer ID Maxim Sudakov与LaunchAgents持久化）"
category: 高危权限诱导
platform: macOS
family: ChillyHell
sha256: 9a2f76fecb290b94b214e8a61d0008690f56e2326901ed7fa67b2f8f035d8953
archive_sha256: 0c529d7549cb0f758cab5fd8849e8b4d22a4cd13e09ba53cea4b927b7203eee9
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9a2f76fecb290b94\applet"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ChillyHell.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_signed_modular_backdoor
  - macos_launchagent_persistence
coercion_mechanisms:
  - signed_applet_utility_masquerade
evasion_techniques:
  - valid_apple_developer_id_maxim_sudakov
  - placeholder_com_example_www_bundle_id
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] OSX.FairyTale伪装签名拼写检查器通过Gatekeeper后调用AppleScript提权并异或解码xattr剥离隔离标记案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
---

# [sample] macOS_ChillyHell_2025SignedBackdoor_9a2f76fe（2025 Jamf披露有效签名模块化后门ChillyHell：Developer ID Maxim Sudakov与LaunchAgents持久化）

> **一句话画像**：2025 年 Jamf Threat Labs 披露的模块化 macOS 后门 `ChillyHell` 实样（`applet.app`，361 KB）：持有有效苹果证书 **`Developer ID Application: Maxim Sudakov (R868N47FV5)`** 却保留占位 Bundle ID `com.example.www`，穿透 Gatekeeper 与公证检查后通过 `LaunchAgents` 长期驻留并接收模块化远控指令。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `9a2f76fecb290b94b214e8a61d0008690f56e2326901ed7fa67b2f8f035d8953` |
| 归档包 SHA-256 | `0c529d7549cb0f758cab5fd8849e8b4d22a4cd13e09ba53cea4b927b7203eee9` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `ChillyHell` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `ChillyHell/applet.app/Contents/MacOS/applet` / `361,680` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Developer ID Application: Maxim Sudakov (R868N47FV5)` (`id=com.example.www`) |
| Bundle ID / 名称 / 隐身标记 | `com.example.www` / `applet` / `LSUIElement=None` |
| 静态高敏行为命中 | `launchd` |
| 本地解包实体路径 | [applet](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9a2f76fecb290b94/applet) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9a2f76fecb290b94\applet`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [ChillyHell.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/ChillyHell.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ChillyHell.zip`) |
| 挂载主事件档案 | [[[事件] OSX.FairyTale伪装签名拼写检查器通过Gatekeeper后调用AppleScript提权并异或解码xattr剥离隔离标记案]] |

## 2. 实际攻击手法与静态逆向实证

- **与 `PureLand` 同现 `com.example.www` 占位 Bundle ID**：有效个人签名配粗糙默认 Xcode 工程标识符 `com.example.www` 是灰黑产签名载荷的高置信度异常信号。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_signed_modular_backdoor, macos_launchagent_persistence`
  - 诱导/胁迫机制：`signed_applet_utility_masquerade`
  - 规避与对抗特征：`valid_apple_developer_id_maxim_sudakov, placeholder_com_example_www_bundle_id`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。
