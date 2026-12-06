---
title: "[sample] macOS_OverLord_FakeZoomMeetings_40MB_ARM64Go_7878031f（OverLord仿ZoomMeetings 40.4MB ARM64 Go实样：Ad-Hoc a.out签名+大体积Go后门针对Apple Silicon会议社工投毒）"
category: 高危权限诱导
platform: macOS/Mach-O
family: OverLord-macOS
sha256: 7878031f2bd907e7300133b3e8ce640f3cdcba56686eaca3539d4c22773bc233
archive_sha256: 23dd71a145890129e13f3a99780bd9a39f64f9112f8145db12b0d7b49fced603
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7878031f2bd907e7\ZoomMeetings"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\OverLord.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_fake_zoom_meeting_app
  - macos_apple_silicon_go_stealer
coercion_mechanisms:
  - fake_zoom_meetings_client_update_lure
evasion_techniques:
  - 40_4mb_bloated_arm64_golang_binary
  - adhoc_default_a_out_codesign_id
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] 假冒 Zoom 与 Meet 会议界面弹出网络故障更新倒计时静默植入监控木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
---

# [sample] macOS_OverLord_FakeZoomMeetings_40MB_ARM64Go_7878031f（OverLord仿ZoomMeetings 40.4MB ARM64 Go实样：Ad-Hoc a.out签名+大体积Go后门针对Apple Silicon会议社工投毒）

> **一句话画像**：面向 Apple Silicon 的 **40.4 MB 超大体积 Go 窃密/远控实样 `OverLord`**（文件名直接仿冒 **`ZoomMeetings`**，`arm64` 架构）：外部冒充高频视频会议客户端 `ZoomMeetings` 配合“会议音频故障/客户端升级”社工话术诱导运行，内部 `LC_CODE_SIGNATURE` 却粗暴暴露未正式签名的默认编译标识 **`a.out`**（`adhoc=True`），并静态命中加密钱包目标路径。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `7878031f2bd907e7300133b3e8ce640f3cdcba56686eaca3539d4c22773bc233` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/Mach-O` / `OverLord-macOS` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `OverLord/ZoomMeetings` / `arm64` / `40,384,898` 字节 |
| 代码签名链 / CodeSign ID | `Ad-Hoc 临时签名` / `a.out` |
| 编译器与运行时 / 静态行为命中 | `golang` / `wallet` |
| 本地解包实体路径 | [ZoomMeetings](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7878031f2bd907e7/ZoomMeetings) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7878031f2bd907e7\ZoomMeetings`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [OverLord.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/OverLord.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\OverLord.zip`) |
| 挂载主事件档案 | [[[事件] 假冒 Zoom 与 Meet 会议界面弹出网络故障更新倒计时静默植入监控木马]] |

## 2. 实际攻击手法与静态逆向实证

- **文件名 `ZoomMeetings` vs 签名 ID `a.out` 极端反差**：正版 Zoom 客户端必由 `Zoom Video Communications, Inc.` 官方签名并公证，而本实样虽膨胀至 40.4 MB 企图模拟正规大型客户端体积，其内部签名槽仍为编译器默认 `a.out`。
- **Apple Silicon (`arm64`) 优先构建趋势**：与同波 `CryptoDrainer`（36.4 MB `arm64` `a.out`）及 `VShell`（`arm64`）一致，表明现代 macOS 威胁已全面原生适配 M 系列芯片。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_zoom_meeting_app, macos_apple_silicon_go_stealer`
  - 诱导/胁迫机制：`fake_zoom_meetings_client_update_lure`
  - 规避与对抗特征：`40_4mb_bloated_arm64_golang_binary, adhoc_default_a_out_codesign_id`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：头部办公通信软件白名单签名强校验直接 100% 识别非 Zoom 官方签名（尤其是 `id=a.out` Ad-Hoc）的 `ZoomMeetings` 仿冒载荷。
  - **HSDR（高敏行为识别）**：拦截无公证 `ZoomMeetings` 访问加密钱包、浏览器凭据或建立持久化控制通道。
  - **3B-Agent**：联动网页端“假 Zoom 会议故障更新”提示阻断整个视频会议社工链路。
