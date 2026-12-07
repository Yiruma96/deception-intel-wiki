---
title: "[sample] macOS_LamePyre_AutomatorDiscordSpy_3952499a（OSX.LamePyre伪装DiscordApp：Automator隐身LSUIElement+osascript+截屏监控回传）"
category: 高危权限诱导
platform: macOS
family: OSX.LamePyre
sha256: 3952499a96ee1ce49b0b4a2eabaa9ea819012cf146cc95d5a0c876938bdfb65c
archive_sha256: 487a1466002b848129b93878adb23ee9f86aab879c6a22f37c37a38f64b2eefd
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\3952499a96ee1ce4\\Application_Stub"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\LamePyre.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_automator_app_stub", "unsigned_app_bundle_payload"]
coercion_mechanisms: ["impersonated_app_client_lure"]
evasion_techniques: ["no_code_signature", "generic_automator_stub_camouflage"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_LamePyre_AutomatorDiscordSpy_3952499a（OSX.LamePyre伪装DiscordApp：Automator隐身LSUIElement+osascript+截屏监控回传）

> **一句话画像**：借 macOS 官方 Automator 打包的隐蔽截屏间谍样本 `LamePyre / DiscordApp.app`（69.3 KB，`CFBundleIdentifier=com.apple.automator.DiscordApp`，**`LSUIElement=True`**）：借合法 Automator 外壳规避初筛并隐藏 Dock 图标，利用 `osascript` 与截屏接口定时将屏幕画面上传至 `37[.]1[.]221[.]204/handler.php?uid=`。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `3952499a96ee1ce49b0b4a2eabaa9ea819012cf146cc95d5a0c876938bdfb65c` |
| 归档包 SHA-256 | `487a1466002b848129b93878adb23ee9f86aab879c6a22f37c37a38f64b2eefd` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.LamePyre` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `LamePyre/DiscordApp.app/Contents/MacOS/Application Stub` / `69,308` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名` (`id=N/A`) |
| Bundle ID / 名称 / 隐身标记 | `com.apple.automator.DiscordApp` / `DiscordApp` / `LSUIElement=True` |
| 静态高敏行为命中 | `osascript, remote_fetch, screen_key_cap` |
| 本地解包实体路径 | [Application_Stub](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3952499a96ee1ce4/Application_Stub) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3952499a96ee1ce4\Application_Stub`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [LamePyre.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/LamePyre.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\LamePyre.zip`) |
| 挂载主事件档案 | [[[事件] macOS窃密家族诱导批准AppleEvents自动化控制权限操纵备忘录与终端越权导出私密助记词及受保护文件案]] |

## 2. 实际攻击手法与静态逆向实证

- **Automator 合法前缀 + Dock 隐身实证**：无有效 Discord 官方签名却以 `com.apple.automator.DiscordApp` + `LSUIElement=True` 运行并外联裸 IP PHP 句柄。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_automator_stealth_app_spyware, macos_screen_capture_and_osascript`
  - 诱导/胁迫机制：`fake_discord_app_automator_wrapper_lure`
  - 规避与对抗特征：`com_apple_automator_namespace_abuse, lsuielement_true_dock_hidden_agent`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 69,308 字节的 Application Stub 证书链与行为字符串双双为空，字节层不存在可判定的诱骗 UI 或窃密原语，故剔除 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = 3952499a96ee1ce49b0b4a2eabaa9ea819012cf146cc95d5a0c876938bdfb65c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3952499a96ee1ce4/Application_Stub)

**实证复核摘要**：本轮字节核验仅能确证：本地落盘的是 69,308 字节、无代码签名的 64 位 Mach-O，文件名与体积同 MD 一致，证书与行为字符串均未提取到。该文件以 Automator Application Stub 命名，真实逻辑通常位于 bundle 内的 Document.wflow/Info.plist，而原报告中的 osascript 调用、截屏回传与 C2 地址在本轮 ground_truth 中均无字节支撑，属于外壳干净但行为未取证的静态边界。在补齐 wflow 与 plist 取证前，只能按元数据级样本处理，不得据现有 MD 复述其窃密链路。

**本地磁盘实测证据锚点**：
- 本地实体 Application_Stub 实测 69,308 字节，magic `cffaedfe07000001` 为 64 位小端 Mach-O，SHA-256 `3952499a96ee1ce49b0b4a2eabaa9ea819012cf146cc95d5a0c876938bdfb65c` 与 MD 主哈希一致。
- 二进制证书链为空（无签名），与 MD “无签名 (id=N/A)” 结论一致。
- bin_beh 为空，未从该 Mach-O 提取到任何 osascript、网络回传或截屏相关行为字符串。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称静态命中 osascript / remote_fetch / screen_key_cap，但 ground_truth 的 bin_beh 为空数组，三项行为命中均无法在本地字节中复核。
- MD 引用的回传地址 37[.]1[.]221[.]204/handler.php?uid=、LSUIElement=True 与 CFBundleIdentifier=com.apple.automator.DiscordApp 未出现在任何 ground_truth 取证字段中，需回到 Contents/Resources/Document.wflow 与 Info.plist 重新取证后方可保留。
<!-- CLAUDE_AUDIT_END -->
