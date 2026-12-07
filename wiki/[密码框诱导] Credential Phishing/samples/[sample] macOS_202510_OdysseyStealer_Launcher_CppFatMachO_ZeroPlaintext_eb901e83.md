---
title: "macOS 2025-10 OdysseyStealer（首次入库家族）Launcher 184 KB C++ 通用胖二进制窃密器实样"
type: sample-analysis
track: 密码框诱导
platform: macOS
family: "OdysseyStealer-MachO"
sha256: eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732
first_seen: "2025-10-13"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\eb901e83388f3ad0\\eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732.zip"
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
attack_surface: ["macos-universal-macho", "stealer-launcher"]
coercion_mechanisms: ["fake-app-launcher"]
evasion_techniques: ["compact-fat-macho", "compile-time-string-encryption"]
solvable_layers: ["3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码框（Launcher 前置链）：鸿蒙 PC 上用 184 KB 小型 Ability 作为启动器，静默用系统命令拉起主载荷，再由主载荷弹仿系统密码框索要凭据；启动器本身无 UI。"
---
# macOS 2025-10 OdysseyStealer（首次入库家族）Launcher 184 KB C++ 通用胖二进制窃密器实样

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732` |
| **归档 SHA-256（MalwareBazaar）** | `eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732` |
| **原始文件名 / 类型** | `Launcher` / `macho`（`184,096` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `macOS` / `OdysseyStealer-MachO` |
| **首次捕获日期 / 情报标签** | `2025-10-13` / `machO, macOS, OdysseyStealer, V1` |
| **本地解包实样路径** | [eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/eb901e83388f3ad0/eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\eb901e83388f3ad0\eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732.macho`) |
| **本地原始加密归档路径** | [eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732.zip`) |
| **挂载父页面** | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 实样深度逆向摘要

2025-10-13 捕获的 **全库首例 `OdysseyStealer` 真实在野 Mach-O 样本 `Launcher`**（仅 184 KB 的高度紧凑 `0xcafebabe` 通用胖二进制）。作为 2025–2026 接棒 `AMOS` 与 `Poseidon` 的新生代 macOS MaaS 窃密主力，`OdysseyStealer` 同样完全摒弃裸脚本与明文字符串，以极小 184 KB 原生 C++ 双架构编译体（仅链接 `libSystem.B.dylib` 与 `libc++.1.dylib`）隐藏全部密码弹窗与 C2 逻辑，专门通过 ClickFix 终端粘贴与假破解应用 `Launcher` 入口投递。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`macho` / `184,096` 字节
- **文件头魔数**：`0xcafebabe`
- 补齐 2025–2026 macOS 新生代窃密全家桶：连同本库已落盘的 `AMOS`/`AtomicStealer`/`MacSync`/`Poseidon`/`Banshee`，本样本正式填补 `OdysseyStealer` 实样空缺。
- 极致紧凑全加密体积：双架构胖二进制仅 184,096 字节，编译期字符串全加密。

## 4. 真实诱导与攻击链还原

伪装为破解/开源工具包内的 `Launcher` 主程序或经 ClickFix 下载执行 -> 内存解密唤起假 macOS 系统密码弹窗 -> 窃取钥匙串、Safari/Chrome 凭据、Apple Notes 与加密货币钱包外传。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`HSDR` 在未公证紧凑 Mach-O `Launcher` 读取浏览器凭据库/Apple Notes/钥匙串或通过 `osascript`/`SwiftUI` 弹出密码框时实时阻断，配合 `page-tagger` 拦截前端 ClickFix 引导页。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`3B-Agent` — printable_ratio=0.001，仅 141 条字符串且 interesting_strings 与 urls 全空，该样本属于不透明二进制，SG 层没有可判定的静态面，禁止盲目把该样本标记为 SG 可解。
- **落盘二进制精确校验**：`SHA-256 = eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/eb901e83388f3ad0/eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732.macho)

**实证复核摘要**：这是一个 184 KB 的紧凑双架构 Launcher，体积与加密形态符合窃密器投递器画像，但可读静态信息几乎为零，只能给出 opaque_binary 边界判定。其欺骗 UI 要素完全无法从字节层面确认，应在口径上归入 silent_infostealer_dropper 子轨。

**本地磁盘实测证据锚点**：
- 184,096 字节的 Universal Fat MachO（cafebabe），sha256 与 MD 一致，字符串总数仅 141 条
- printable_ratio=0.001，无 interesting_strings、无 URL、无 UI 关键词，属于全加密不透明体

**自查纠偏记录（较旧版报告修正项）**：
- MD 的 parent_page 提到结合 ClickFix 与 SwiftUI 假弹窗，但实测 urls、ui_pwd_hits 均为空，弹窗行为在样本字节层面不可验证
- track 标注为密码框诱导，但实测没有密码输入或 UI 字符串证据，也未见给该 Launcher 样本设定的独立欺骗 UI
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框（Launcher 前置链）：鸿蒙 PC 上用 184 KB 小型 Ability 作为启动器，静默用系统命令拉起主载荷，再由主载荷弹仿系统密码框索要凭据；启动器本身无 UI。
- **界面诱骗规格（UI 复现要素）**：[同族参考] OdysseyStealer 家族主载荷弹仿 macOS 系统密码/授权框。[静态边界] 本 Launcher 本体 high_value_strings 与 urls 均为空，无任何明文 UI 文本；启动器阶段为纯后台执行，不做任何可见窗口——复现时请把诱骗 UI 放在被拉起的主载荷里。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 184,096 字节 C++ 编写的 x86_64+arm64 通用胖二进制，签名 ID 为 Launcher-5555494484705559c0ce438cb5e55e146f88ac9c，以小型启动器形态作为 DMG 内或独立载荷投放（2025-10-13）。
- Step 2 (身份伪装/绕过): adhoc=true、certs 为空，Gatekeeper 拦截后需用户手动放行；fat 二进制同时兼容 Intel 与 Apple Silicon 以扩大命中。
- Step 3 (诱骗界面与交互): 启动器自身无弹窗（静态无 UI 字符串）；[同族参考] 由其拉起的主载荷弹仿系统密码框。
- Step 4 (关键系统API/命令调用): 唯一导入 API 为 libc `_system`，通过 shell 执行外部命令（同族推测为 osascript 弹框 / curl 下载主载荷）。
- Step 5 (窃密/持久化/外传): [同族参考] 主载荷窃取钥匙串、浏览器凭据与钱包并外传 C2；本样本静态无 URL。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- CodeDirectory `signing_id=Launcher-5555494484705559c0ce438cb5e55e146f88ac9c`、`adhoc=true`、certs 为空（自签名，须 Gatekeeper 手动放行）
- Mach-O 唯一导入 API `_system`（libc，shell 命令执行能力）
- 通用胖二进制 x86_64+arm64，仅 17 个 load command、15 个符号，`high_value_strings`/`urls` 均为空（极简 Launcher，编译期全加密）

> **静态 vs 动态边界诚实声明**：静态仅能证实 adhoc 签名、极简符号表（15 个符号）与 `_system` shell 能力；无任何明文 UI/URL/C2，假密码框与窃密细节全部来自 OdysseyStealer 家族动态参考，不冒充字节直出。
<!-- HARMONYOS_REPRO_END -->
