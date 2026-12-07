---
title: "macOS 2025-10 OdysseyStealer（首次入库家族）Launcher 184 KB C++ 通用胖二进制窃密器实样"
type: sample-analysis
track: 其他用户行为诱骗
platform: macOS
family: "OdysseyStealer-MachO"
sha256: eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732
first_seen: "2025-10-13"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\eb901e83388f3ad0\\eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["macos-universal-macho", "stealer-launcher"]
coercion_mechanisms: ["fake-app-launcher"]
evasion_techniques: ["compact-fat-macho", "compile-time-string-encryption"]
solvable_layers: ["3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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
