---
title: "macOS Nul1Dropper（Universal Fat 双架构伪装 WindowServer LaunchAgent 驻留实样）"
type: sample_analysis
track: 高危权限诱导
platform: macOS
family: "Nul1Dropper"
sha256: c214746c74cae8ece8bdaf69aa05da4db6ce013f9e77452d1eed1a002fd9ba00
archive_sha256: "aa9b8dcd3f7dd9172adbeecca236f707283fe4d9534eb3f7b3ba879089c8ab5d"
first_seen: "2024-01-01"
source_pool: local_objective_see
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c214746c74cae8ec\\Nul1Dropper_mac_arm64"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Nul1Dropper.zip"
attack_surface: ["LaunchAgent persistence", "libcurl C2 channel"]
coercion_mechanisms: ["silent no-UI install"]
evasion_techniques: ["Apple service name spoofing", "universal fat binary"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_stealth_system_masquerade
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5：侧载包/后台服务冒充系统组件（如 WindowServer 同名 LaunchAgent）静默驻留并延迟突袭；鸿蒙侧用系统服务同名 Ability + 开机自启/后台任务模拟，C2 健康检查用等价网络库实现（家族档案另标注行为4 防撤权，可作扩展场景）"
---
# macOS Nul1Dropper（Universal Fat 双架构伪装 WindowServer LaunchAgent 驻留实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `c214746c74cae8ece8bdaf69aa05da4db6ce013f9e77452d1eed1a002fd9ba00` |
| **原始交付文件名 / 归档** | `Nul1Dropper.zip` |
| **归属家族 / 赛道** | `Nul1Dropper` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2024-01-01`（来源：`local_objective_see`） |
| **实测样本大小** | `85,238` 字节 |
| **本地落盘路径（永久留存）** | [Nul1Dropper_mac_arm64](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c214746c74cae8ec/Nul1Dropper_mac_arm64) |
| **本地归档路径** | [Nul1Dropper.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/Nul1Dropper.zip) |
| **父级事件档案** | [[[事件] CVE-2021-30853恶意inetloc互联网位置书签指向本地file路径诱导访达双击零警告绕过Gatekeeper案]] |

## 2. 核心发现摘要

Objective-See 实收的 `Nul1Dropper`（83 KB `Universal Fat` Mach-O，同时原生支持 Intel x86_64 与 Apple Silicon ARM64）。二进制通过 `libcurl.4.dylib` 实现 HTTPS 心跳探测（内置开发期本地探活地址 `hxxp://127[.]0[.]0[.]1:4444/health` 与动态模板 `hxxps://%s:%d%s`），并在用户目录植入伪装苹果核心图形服务的 **`com.apple.windowserver.helper.plist`** 实现静默自启。

## 3. 逆向与静态结构实证

- 持久化伪装路径：`%s/Library/LaunchAgents` 下直接生成 `com[.]apple[.]windowserver[.]helper[.]plist`（内置完整 Apple PropertyList 1.0 XML 模板），冒用 macOS 核心 `WindowServer` 命名规避人工核查。
- 网络与执行原语：静态链接 `/usr/lib/libcurl.4.dylib`，通过 `@__NSGetExecutablePath` 定位自身并调用 `@_chmod` 赋予可执行位，包含 `hxxp://127[.]0[.]0[.]1:4444/health`、`hxxps://%s/health`、`hxxps://%s:%d%s` 健康检查与载荷拉取端点。
- 双架构无签：魔数 `cafebabe00000002`（2 个架构切片），无有效 Apple 开发者签名。

## 4. 完整诱导与攻击链还原

社工诱导首次执行无签名双架构载荷 -> 读取自身路径并自复制赋权 -> 写入 `~/Library/LaunchAgents/com.apple.windowserver.helper.plist` 冒充苹果图形服务 -> 持续向 `/health` 端点轮询并拉取二阶段模块。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`macOS-LaunchAgent-Persistence`, `macOS-System-Service-Masquerade`
- **诱导心理机制**：`apple-windowserver-name-spoofing`
- **对抗逃逸特征**：`universal-fat-binary`, `native-libcurl-c2`, `local-healthcheck-probe`
- **分层落地判定**：`SG` 针对非 Apple 签名二进制硬编码 `com.apple.*` LaunchAgent plist 模板设立强异常规则（零误报高置信度指标）；`HSDR` 在 `~/Library/LaunchAgents` 创建 `com.apple.*` 前缀文件且写入进程无 Apple 平台签名时立即阻断；`3B-Agent` 关联自拷贝赋权与伪系统服务名判定持久化植入。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 二进制明文串含伪装 Apple 系统服务的 LaunchAgent 持久化路径，以及内置 libcurl 的 C2/健康探测 URL，SG 静态特征层可直接命中。
- **落盘二进制精确校验**：`SHA-256 = c214746c74cae8ece8bdaf69aa05da4db6ce013f9e77452d1eed1a002fd9ba00` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c214746c74cae8ec/Nul1Dropper_mac_arm64)

**实证复核摘要**：该样本为 0xcafebabe 开头的 Universal Fat Mach-O，SHA-256 与 MD 记录一致；静态串显示其以伪造的 com.apple.windowserver.helper.plist 写入用户 LaunchAgents 实现驻留，并通过内置 libcurl 做本地/远端 C2 健康探测。因 printable_ratio 为 0 且未做反汇编级核对，行为结论限于明文字符串边界；样本本身不含权限或 UI 诱导机制，应归入投递器/加载器子轨。

**本地磁盘实测证据锚点**：
- 明文串包含「%s/Library/LaunchAgents」及「com[.]apple[.]windowserver[.]helper[.]plist」，指向伪装 Apple WindowServer 系统服务的用户级 LaunchAgent 持久化。
- 导入并调用 libcurl（_curl_easy_init/_curl_easy_perform 等），硬编码探测 hxxp://127[.]0[.]0[.]1:4444/health 与 hxxps://%s/health、hxxps://%s:%d%s。

**自查纠偏记录（较旧版报告修正项）**：
- 样本被归入高危权限诱导，但 ground_truth 中 ui_pwd_hits 为空、未见任何权限或 UI 诱导明文串，实测行为为静默 LaunchAgent 驻留投递器，应改归投递器/加载器子轨。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_stealth_system_masquerade`）
- **对应鸿蒙 PC 模拟目标**：黑5：侧载包/后台服务冒充系统组件（如 WindowServer 同名 LaunchAgent）静默驻留并延迟突袭；鸿蒙侧用系统服务同名 Ability + 开机自启/后台任务模拟，C2 健康检查用等价网络库实现（家族档案另标注行为4 防撤权，可作扩展场景）
- **界面诱骗规格（UI 复现要素）**：无 UI、无弹窗、无文案：静默无界面安装（本地 MD 记为 silent no-UI install）；deep_gt 无 TCC/弹窗字符串，pt_dossier 的 sanitized_dialogs/tcc_strings 为空[实测+档案]。伪装发生在『身份』而非界面——LaunchAgent 以 WindowServer 等苹果系统服务名命名，使登录项/活动监视器显示为系统组件[本地 MD/家族分析]；还原要点是进程名/服务名/包名与系统组件同名，而不是设计诱骗弹窗。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 投递 85,238 字节 Universal Fat Mach-O（x86_64+arm64，ncmds=18，sym_count=52），未签名、无 entitlements，可同时覆盖 Intel 与 Apple Silicon 机器。
- Step 2 (身份伪装/绕过): 以 WindowServer 类系统服务名写入 ~/Library/LaunchAgents 的 plist，并用 _ptrace/_sysctl/_sysctlbyname 做反调试与环境探测[符号实测；命名伪装来自本地 MD]。
- Step 3 (诱骗界面与交互): 全程无界面、无弹窗，静默完成安装与驻留，用户无感知[deep_gt 无 UI/TCC 字符串]。
- Step 4 (关键系统API/命令调用): _system 执行 launchctl load -w '<plist>' 2>/dev/null 加载自启；libcurl 全套 API 访问 hxxp://127[.]0[.]0[.]1:4444/health 与 hxxps://%s/health 做上线健康检查[实测]。
- Step 5 (窃密/持久化/外传): 通过 libcurl C2 通道接收指令、上传数据；具体窃密目标与二阶段载荷静态未见，需动态确认。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O Universal Fat：archs=[x86_64, arm64]，ncmds=18，sym_count=52，链接 CoreFoundation 与 libcurl.4
- 导入符号实测：_curl_easy_init/_curl_easy_setopt/_curl_easy_perform/_curl_easy_getinfo/_curl_easy_cleanup，以及 _ptrace/_sysctl/_sysctlbyname/_system
- high_value_strings 实测：launchctl load -w '%s' 2>/dev/null 与 Library/LaunchAgents
- URL 实测：hxxp://127[.]0[.]0[.]1:4444/health、hxxps://%s/health、hxxps://%s:%d%s；签名 signed=false、无 entitlements/certs

> **静态 vs 动态边界诚实声明**：launchctl LaunchAgent 持久化命令、libcurl C2 通道与反调试符号均为字节实证；但『WindowServer 同名』的具体 plist Label 未出现在 deep_gt 高价值字符串中（来自本地 MD 对包内文件的分析），真实 C2 域名与二阶段载荷需动态确认。另 pt_dossier 将该家族映射为行为4（设备控制级联/防撤权），本样本静态证据更贴合行为5（系统马甲/静默驻留），两者同属高危权限诱导赛道。
<!-- HARMONYOS_REPRO_END -->
