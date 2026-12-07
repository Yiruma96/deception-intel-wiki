---
title: "[sample] MacStealer_AppleAppOsascript_c802c94d（785KB Universal Fat伪造AppleApp临时签名调用osascript假密码框链）"
category: 密码框诱导
platform: macOS
family: MacStealer-AppleApp
sha256: c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a
archive_sha256: 65f19df7270ca159e45e3a23ac713a07f716e7d1ad27b3778efc90243289765d
first_seen: 2025-2026
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c802c94d0836039a\\inner_extracted\\c802c94d_c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a.zip"
attack_surface: ["macos_native_payload", "osascript_script_execution"]
coercion_mechanisms: ["osascript_native_dialog_execution"]
evasion_techniques: ["compile_time_string_encryption", "minimal_static_string_footprint"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-AppleApp]
created: 2026-12-07
updated: 2026-12-07
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码框：标题/图标冒充 macOS 系统弹窗，单个掩码密码输入框，OK/Cancel 按钮；用户提交后模拟 osascript 管道采集（popen 执行 security/keychain 命令）与凭据外传"
---
# [sample] MacStealer_AppleAppOsascript_c802c94d（785KB Universal Fat伪造AppleApp临时签名调用osascript假密码框链）

> **一句话核心结论**：785 KB Universal Fat macOS 窃密载荷，Ad-Hoc 标识伪装为 `AppleApp-5555...`（零苹果证书），加密大部分字符串仅残留 `osascript` 调用入口用于在运行期唤起系统假密码弹窗。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a` |
| 威胁家族 / 平台 / 日期 | **MacStealer-AppleApp** / macOS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |
| 原始文件名 / 体积 | `c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a.macho` / `785,424` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Ad-Hoc 临时签名` (`id=AppleApp-55554944e1c39825c0b73c5eb392cc62f56da7c9`) |
| 静态行为命中 | `osascript` |
| 本地样本实体路径 | [c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c802c94d0836039a/inner_extracted/c802c94d_c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c802c94d0836039a\inner_extracted\c802c94d_c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a.macho`) |

## 2. 实测逆向证据与攻击手法剖析

- **极简静态暴露 + 运行期 osascript**：双架构原生二进制冒用 `AppleApp` 命名却无苹果公证链，静态仅命中 `osascript`，再次印证动态监测非系统进程拉起 `osascript` 密码框的核心价值。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | 协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`generic_appleapp_system_name_impersonation`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_adhoc_appleapp_id`, `compile_time_string_encryption`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 该二进制主体字符串在编译期被加密，仅残留 `osascript -e '` 一条行为字符串，无法从静态字节还原弹窗文案、C2 或窃密逻辑；因此按照零信任口径剔除 SG，仅保留行为与 Agent 层。
- **落盘二进制精确校验**：`SHA-256 = c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c802c94d0836039a/inner_extracted/c802c94d_c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a.macho)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本为 785,424 字节的 Universal Fat Mach-O，证书链与 URL 列表均为空，仅残留一条 `osascript -e '` 行为字符串；从字节层面只能确认其具备调用系统 AppleScript 执行入口的能力，弹窗文案、远端地址与具体窃密动作均因编译期字符串加密而不可见。原报告所述 Ad-Hoc 标识 `AppleApp-55554944...` 在 ground_truth 中没有任何来源，属于不可验证的元数据；“假密码框链”同样无法由现有字节证实。因此保留密码框诱导主轨的判断，但证据表述必须降级为 osascript 原生对话框执行入口，不能断言弹窗文案或钥匙串窃取细节。

**本地磁盘实测证据锚点**：
- 实测载荷为 cafebabe Universal Fat Mach-O，体积 785,424 字节，与 MD 记录一致。
- ground_truth 的 certs 与 bin_certs 均为空，未检出任何 Apple 证书或 Developer ID 链，因此只能确认该样本没有可验证的苹果签名身份。
- 静态行为字符串仅命中 `osascript -e '`，URL 与域名列表为空，说明弹窗文案、C2 及窃密逻辑在编译期被加密或剥离，静态边界明确。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称存在 Ad-Hoc 标识 `AppleApp-55554944e1c39825c0b73c5eb392cc62f56da7c9`，但 ground_truth 的 certs 与 bin_certs 均为空，该标识没有字节来源，无法核实。
- MD 将其定性为“osascript 假密码框链”，但静态仅命中 `osascript -e '`，没有任何弹窗文案或 System Preferences 字符串，因此诱导 UI 的具体内容无法证实。
- MD 的 archive_sha256 与 local_sample_path 指向归档层，而 E1 已将其修正为解包后的内层 .macho，因此归档层哈希无法核对。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框：标题/图标冒充 macOS 系统弹窗，单个掩码密码输入框，OK/Cancel 按钮；用户提交后模拟 osascript 管道采集（popen 执行 security/keychain 命令）与凭据外传
- **界面诱骗规格（UI 复现要素）**：窗口载体：[实测字节] 'osascript' 字符串证实经 AppleScript 解释器驱动原生对话框；标题/图标：[同族参考 AMOS/MacStealer] 标题伪装 macOS 系统（如要求输入密码以允许更改），配系统设置齿轮/锁图标；逐字文案：[同族参考] 以解锁钥匙串/允许系统更改为由索要登录密码；输入框：[同族参考] 单个掩码输入框（display dialog ... with hidden answer），按钮 OK

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 785,424 字节 Universal Fat Mach-O（x86_64+arm64），parent_event 关联 2025 年 AMOS 演进/ClickFix 分发事件；[同族参考] AMOS 生态常经伪造安装包或 ClickFix 终端粘贴链投递
- Step 2 (身份伪装/绕过): adhoc 临时签名，signing_id 为 'AppleApp-55554944e1c39825c0b73c5eb392cc62f56da7c9'——以 'AppleApp' 命名冒充苹果应用；但 certs=[] 且 entitlements=[]，无真实苹果证书链
- Step 3 (诱骗界面与交互): 实测字符串仅 'osascript'，证实借 AppleScript 解释器弹原生对话框；[同族参考 AMOS/MacStealer] osascript display dialog 弹出冒充系统的密码框（标题伪装 macOS、以解锁钥匙串为由、input hidden answer 掩码输入、OK 按钮）
- Step 4 (关键系统API/命令调用): _popen 负责执行 shell 管道（[同族参考] 用于调用 osascript 及后续 security/keychain 采集命令）；__ZNSt3__120__throw_system_errorEiPKc 表明二进制由 C++ libc++ 编写（std::system_error 异常路径，常见于标准库文件系统/线程操作）
- Step 5 (窃密/持久化/外传): 窃取钥匙串、浏览器凭据与本地文件后外传；C2 端点因编译期加密静态不可见（urls 为空），具体外传协议需动态确认

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- code_sig 实测: signed=true / adhoc=true，signing_id=`AppleApp-55554944e1c39825c0b73c5eb392cc62f56da7c9`，certs=[] entitlements=[]
- high_value_strings=[`osascript`]（唯一明文行为字符串）
- api_symbols 实测: `_popen` 与 `__ZNSt3__120__throw_system_errorEiPKc`，sym_count=991
- archs=[x86_64, arm64]，785,424 字节 Universal Fat Mach-O

> **静态 vs 动态边界诚实声明**：adhoc 签名标识 'AppleApp-' 与 'osascript' 字符串为字节直证；osascript 实际脚本正文因编译期加密/最小字符串足迹未能读出，假密码框逐字文案与按钮设计基于 [同族动态行为参考]（AMOS/MacStealer）标注。
<!-- HARMONYOS_REPRO_END -->
