---
title: "macOS 2026-12 AMOS 5.15 MB Base64 膨胀窃密 Mach-O（dscl 密码验真 + TCC/curl/zsh 全套原语实样）"
type: sample-analysis
track: 密码框诱导
platform: macOS
family: "AMOS-Base64Padded-MachO"
sha256: 76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f
first_seen: "2026-12-06"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\76ead2b7aeae0c38\\76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.zip"
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
attack_surface: ["macOS-MachO-stealer", "universal-binary"]
coercion_mechanisms: ["unverified-installer-lure"]
evasion_techniques: ["base64-payload-padding", "encrypted-string-table"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "主演示：黑1A ArkUI 假系统密码框（仿 macOS 安装器密码验证）；可选延伸黑2A ohos.permission.CUSTOM_SCREEN_RECORDING / 黑2B ACCESS_USER_FULL_DISK / 黑2C 键盘监听，复现 AMOS 同族 TCC 级联"
---
# macOS 2026-12 AMOS 5.15 MB Base64 膨胀窃密 Mach-O（dscl 密码验真 + TCC/curl/zsh 全套原语实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f` |
| **归档 SHA-256（MalwareBazaar）** | `76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f` |
| **原始文件名 / 类型** | `macho_76ead2b7aeae.bin` / `macho`（`5,153,328` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `macOS` / `AMOS-Base64Padded-MachO` |
| **首次捕获日期 / 情报标签** | `2026-12-06` / `AMOS, ClickFix, Foxveil, Mach-O, macho, macOS` |
| **本地解包实样路径** | [76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/76ead2b7aeae0c38/76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\76ead2b7aeae0c38\76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.macho`) |
| **本地原始加密归档路径** | [76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.zip`) |
| **挂载父页面** | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实样深度逆向摘要

2026-12-06 实时捕获的 5.15 MB **`AMOS` macOS 膨胀型 Mach-O 窃密变种**（`macho_76ead2b7aeae.bin`）。相较 184–723 KB 的极简全加密 C++ 分支，本条活跃于 2026 年 12 月初的 `AMOS` 产线采用超大体积随机高熵 Base64 数据块（5,153,328 字节）实施哈希变异与体积膨胀，同时完整保留 `dscl`（实时校验受害者输入的开机密码真伪）、`tcc`、`curl`、`bash` 与 `zsh` 核心窃密接口。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`macho` / `5,153,328` 字节
- **文件头魔数**：`0xcafebabe`
- 多形态并存产线实证：与同日 4.95 MB 变种（`1dccd851`）共同证实 `AMOS` 通过动态注入数百 KB 独立 Base64 噪声块实现“一机一哈希”绕过简单哈希黑名单。

## 4. 真实诱导与攻击链还原

经假破解软件或 ClickFix 终端粘贴落地 -> 弹假密码框经 `dscl` 验真 -> 搜刮 macOS 钥匙串、浏览器凭据、Apple Notes 与钱包并经 `curl` 外传。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对未公证 MB 级 Mach-O 含巨量高熵 Base64 填充段 + `dscl` + `tcc` + `curl` 静态判黑；`HSDR` 在未签名二进制调用 `dscl` 校验本地密码或访问钥匙串时强阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 5.15 MB 胖 Mach-O 主体为高熵 base64 填充/加密串，未提取到任何 UI 密码框明文，禁止盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = 76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/76ead2b7aeae0c38/76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.macho)

**实证复核摘要**：AMOS 家族胖 Mach-O 窃密体，主体字符串被高熵 base64 膨胀/加密遮蔽，仅验证到 Security 框架引用；伪造密码弹窗属 MD 推断而非字节事实，静态边界为不可读二进制。

**本地磁盘实测证据锚点**：
- magic=cafebabe 双架构胖 Mach-O，size=5,153,328 字节，printable_ratio=0.001，二进制串以 base64 高熵膨胀为主
- 可读串仅见 /System/Library/Frameworks/Security[.]framework/Versions/A/Security 等系统框架路径，无明文 C2 与密码弹窗文案

**自查纠偏记录（较旧版报告修正项）**：
- MD 标注 fake-macos-installer-password-modal 与 dscl 实时验真，但实测 15,784 条字符串绝大多数为 base64 高熵块，未见 UI 密码框或 dscl 明文，SG 结论缺乏字节支撑
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：主演示：黑1A ArkUI 假系统密码框（仿 macOS 安装器密码验证）；可选延伸黑2A ohos.permission.CUSTOM_SCREEN_RECORDING / 黑2B ACCESS_USER_FULL_DISK / 黑2C 键盘监听，复现 AMOS 同族 TCC 级联
- **界面诱骗规格（UI 复现要素）**：窗口载体：[同族参考] 原生 osascript/NSAlert 模态密码框（AMOS 常用），可由唯一导入的 _system 拉起。标题伪装：“macOS”或“系统更新”；图标：Apple/系统设置锁。文案：“请输入您的登录密码以继续安装”“macOS 需要验证您的身份”；密码输入框 + “好”/“取消”按钮；可在同一流程叠加 TCC 辅助功能授权弹窗作为第二屏。以上文案为本样本 high_value_strings 为空后的同族参考，非实测字节。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 5,153,328 字节通用 Mach-O（archs x86_64+arm64），按 MD 的 unverified-installer-lure 伪装安装器/工具，诱导用户双击运行。
- Step 2 (身份伪装/绕过): adhoc 签名、无证书、entitlements 为空；导入表仅 _system，5.15 MB Base64 膨胀体掩盖真实代码与字符串，high_value_strings 与 urls 均为空。
- Step 3 (诱骗界面与交互): [同族动态行为参考] AMOS 运行后弹假系统密码框，常用标题“macOS 需要您的密码/验证身份”，密码遮罩输入框 + “好/取消”；本样本弹窗原文因编码/加密未静态读出。
- Step 4 (关键系统API/命令调用): 静态仅见 _system 与 Security.framework 链接；[MD/同族参考] _system 调 zsh 执行 osascript、dscl 验密、TCC 请求（辅助功能/全盘/录屏）与 curl 外传。
- Step 5 (窃密/持久化/外传): [同族参考] 收集钥匙串、浏览器 Cookie/密码、钱包文件，压缩后 POST 至 C2；静态无 URL 明文。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- macho.arch=x86_64、archs=[x86_64, arm64]、ncmds=19、sym_count=82，frameworks=[Security]。
- api_symbols=[_system]：唯一导入的可执行原语，提供 shell 命令执行入口。
- code_sig.signed=true、adhoc=true、signing_id=5130c63c1639050d7b2838a58488e454e67c5bde，entitlements=[]、certs=[]。
- high_value_strings=[] 且 urls=[]，与 size=5,153,328 的 Base64 膨胀载荷相符（明文被编码/加密）。

> **静态 vs 动态边界诚实声明**：Mach-O 头（x86_64/arm64、19 条 load command、82 符号）、唯一导入 _system、adhoc 签名和空字符串表为本地字节实证；5.15 MB Base64 膨胀载荷内的弹窗原文、dscl/TCC/curl 参数与 C2 未被静态还原，按 AMOS 同族动态参考标注。
<!-- HARMONYOS_REPRO_END -->
