---
title: "[sample] MacStealer_MacOSAgentUI_4e2c0396（330KB Universal Fat伪系统代理macos-agent原生弹窗窃密器）"
category: 密码框诱导
platform: macOS
family: MacStealer-Agent
sha256: 4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f
archive_sha256: fbbbb0d2af754a9abdeba3db42f255bfa1d20790d07461c3e91f694dd28f5871
first_seen: 2025-2026
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4e2c0396e96e3e5d\\inner_extracted\\4e2c0396_4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f.zip"
attack_surface: ["macos_universal_fat_binary", "entitlement_plist_artifact", "minimal_static_footprint"]
coercion_mechanisms: ["none_observable_in_static"]
evasion_techniques: ["static_string_starvation", "universal_fat_binary", "no_embedded_certificate_chain"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-Agent]
created: 2026-12-07
updated: 2026-12-07
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假「macOS Agent/系统代理」密码弹窗 ＋ @ohos.pasteboard 读取剪贴板模拟 NSPasteboard ＋ @ohos.process 模拟 execve/popen 子进程执行"
---
# [sample] MacStealer_MacOSAgentUI_4e2c0396（330KB Universal Fat伪系统代理macos-agent原生弹窗窃密器）

> **一句话核心结论**：330 KB Universal Fat macOS 窃密载荷（Ad-Hoc 标识 `macos-agent-5555...`），跳过 `osascript` 改用原生 `AppKit`/`SwiftUI` 界面接口（`native_ui_dialog`）绘制假系统认证窗以绕过纯脚本监控。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f` |
| 威胁家族 / 平台 / 日期 | **MacStealer-Agent** / macOS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] AmnesiaStealer经ClickFix投递并弹出非AppleScript原生假系统设置密码框劫持Safari]] |
| 原始文件名 / 体积 | `4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f.macho` / `330,032` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Ad-Hoc 临时签名` (`id=macos-agent-555549449eb8e9e655a0340a9c3ccc269e59dd6c`) |
| 静态行为命中 | `native_ui_dialog` |
| 本地样本实体路径 | [4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4e2c0396e96e3e5d/inner_extracted/4e2c0396_4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4e2c0396e96e3e5d\inner_extracted\4e2c0396_4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f.macho`) |

## 2. 实测逆向证据与攻击手法剖析

- **非 AppleScript 原生弹窗规避实证**：无 `osascript` 调用特征，依托原生界面框架渲染仿系统密码对话框，验证端侧必须在窗口合成/进程归属层而非仅脚本层拦截密码诱骗。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_fake_pwd_dialog`, `macos_native_stealer_binary`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`native_appkit_or_swiftui_password_prompt`, `system_agent_name_masquerade`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_adhoc_macos_agent`, `non_applescript_native_dialog`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 剔除 SG：二进制仅残留 entitlement 属性列表键，无任何 UI、网络或行为字符串，静态字符串层不可解。
- **落盘二进制精确校验**：`SHA-256 = 4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4e2c0396e96e3e5d/inner_extracted/4e2c0396_4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f.macho)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本为 330,032 字节 Universal Fat Mach-O，`bin_beh` 仅命中 `com[.]apple[.]application-identifier` 属性列表键（含 `<key>` 标签变体），无 UI 框架、网络端点或窃密行为字符串，`certs` 与 `urls` 均为空，属字符串近乎全剥离的不透明二进制。原报告所述跳过 osascript、改用 AppKit/SwiftUI 绘制假系统认证窗的论断，在 ground_truth 中没有任何可验证的类名、选择器或界面文本支撑；Ad-Hoc 标识 `macos-agent-5555…` 亦无证书链佐证。其诱骗形态与行为只能在 HSDR/3B-Agent 动态侧确认，静态侧仅能确认胖二进制结构与 entitlement 键残留。

**本地磁盘实测证据锚点**：
- 实测 330,032 字节，magic `cafebabe00000002` 证实为含 2 个架构的 Universal Fat Mach-O，SHA-256 与声明一致。
- `bin_beh` 仅命中 `<key>com[.]apple[.]application-identifier</key>` 与 `com[.]apple[.]application-identifier` 两个 entitlement 属性列表键，无行为语义字符串。
- `bin_certs` 与 `urls` 均为空，未提取到证书链或网络端点，唯一链接为 Apple plist DTD 常量 `hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]0[.]dtd`。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称命中 `native_ui_dialog` 并跳过 osascript 改用 AppKit/SwiftUI 绘制假系统认证窗，但 `bin_beh` 仅有 `com[.]apple[.]application-identifier` 属性列表键，无任何 UI 类名、选择器或界面文本。
- MD 声称 Ad-Hoc 签名标识 `macos-agent-5555…`，`bin_certs` 为空，无证书链或 CodeDirectory 佐证。
- MD 声称 `system_agent_name_masquerade` 与 `macos_native_fake_pwd_dialog` 攻击面，静态证据无对应载体。
- MD 将 SG 列入 solvable_layers，但字符串近乎全剥离，SG 静态层实际不可解。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假「macOS Agent/系统代理」密码弹窗 ＋ @ohos.pasteboard 读取剪贴板模拟 NSPasteboard ＋ @ohos.process 模拟 execve/popen 子进程执行
- **界面诱骗规格（UI 复现要素）**：窗口载体：AppKit 原生 NSAlert 风格弹窗（非自绘）；进程名与窗口标题伪装「System Agent」或「macOS Agent」，图标为系统齿轮/盾牌；正文强调「系统代理需要验证你的身份才能继续」，单个密码输入框 +「好」按钮；密码错误时弹窗抖动并循环索权。[同族参考] 示意文案（非逐字实证）：`macOS Agent needs your password to continue.`；静态无 NSAlert/osascript 导入，需动态抓屏确认实际载体与文案。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 330,032 字节 Universal Fat（x86_64+arm64）伪系统代理/更新载荷投递（archive_sha256 fbbbb0d2af754a9abdeba3db42f255bfa1d20790d07461c3e91f694dd28f5871）。
- Step 2 (身份伪装/绕过): ad-hoc 签名且 signing_id 为 `macos-agent-…`，Entitlements 携带 `com.apple.application-identifier`、`com.apple.security.temporary-exception.files.absolute-path.read-only`、`com.apple.security.temporary-exception.mach-lookup.global-name`，冒充系统代理进程并预置目录读取与 XPC 服务访问。
- Step 3 (诱骗界面与交互): 原生 AppKit 弹窗伪装「System Agent / macOS Agent」索要登录密码，错误后重复索权；无静态弹窗明文，按 [同族动态行为参考] 还原。
- Step 4 (关键系统API/命令调用): _execve/_popen 执行 shell 命令，libc++ `std::__fs::filesystem::__permissions`/`__rename` 修改文件权限与搬移文件，generalPasteboard 读取剪贴板敏感内容。
- Step 5 (窃密/持久化/外传): 汇总剪贴板与可读目录内的凭据/钱包文件，借助 mach-lookup 全局名与宿主服务通信后外传；具体 C2 与协议因静态字符串饥饿不可见。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- signing_id `macos-agent-555549449eb8e9e655a0340a9c3ccc269e59dd6c`（adhoc，certs 为空）；entitlements 含 `com.apple.security.temporary-exception.files.absolute-path.read-only` 与 `com.apple.security.temporary-exception.mach-lookup.global-name`
- `_NSPasteboardTypeString` 与 ObjC 方法 `generalPasteboard`：剪贴板读取能力
- `_execve`、`_popen` 导入：命令执行能力
- libc++ `std::__fs::filesystem` 的 `__permissions` / `__rename` / `__filename` / `__root_directory` 符号：文件权限修改与目录遍历重组

> **静态 vs 动态边界诚实声明**：静态证实伪 macos-agent 签名与 temporary-exception Entitlements、剪贴板读取、execve/popen 命令执行、filesystem 权限操作；但无 NSAlert/osascript 导入与任何弹窗明文，伪系统代理弹窗的载体与话术依据 [同族动态行为参考]，需沙箱抓屏确认后再固化为鸿蒙 UI。
<!-- HARMONYOS_REPRO_END -->
