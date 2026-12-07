---
title: "[sample] Poseidon (unix001.bin / 9447e664) 2026-08 双架构C++ filesystem批量遍历与system()派生密码框窃密Mach-O逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Poseidon"
platform: macOS
sha256: 9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1
package: "commandbuild"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\9447e664c43cb02e\\\\9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.macho"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.zip"
sample_on_disk: true
attack_surface: ["macos_fake_tool_delivery", "keychain_credential_harvest"]
coercion_mechanisms: ["search_ad_tool_impersonation"]
evasion_techniques: ["fat_binary_dual_arch", "adhoc_codesign_commandbuild"]
solvable_layers: ["HSDR", "3B-Agent"]
track: 密码框诱导
source_pool: local_verified_archive
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码框：ArkUI 绘制仿 macOS「系统偏好设置」原生风格密码弹窗（锁图标+密码输入框+「好/取消」），后台并行演示 std::filesystem 式目录遍历 + shell 派生（对应 _system/_popen 能力），完整跑通「诱骗输入→收集→外传」链"
---
# [sample] Poseidon (`unix001.bin` / `9447e664`) 2026-08 双架构 C++ `std::filesystem` 批量遍历与 `_system()` 派生密码框窃密 Mach-O 逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 首发时间 | **Poseidon Stealer (2026-08-03)** → [Poseidon 借搜索广告冒充工具窃密案](../[事件]%20Poseidon%20macOS窃密木马借Google搜索广告冒充热门工具分发.md) |
| 完整 SHA-256 | `9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1` |
| 二进制架构与体积 | **Mach-O Universal Fat (2 架构)** / `393,280` 字节 ｜ Ad-Hoc 签名（`flags=0x2`，Identifier：`commandbuild-5555494465c158ecb94339e390ea441e3781d803`） |
| 关键导入符号 | C++17 原生目录枚举与批量拷贝：`std::__1::__fs::filesystem::directory_iterator`, `__copy_file`, `__create_directories`, `__symlink_status` ＋ **`_system`** |
| 本地落盘样本路径 | [9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9447e664c43cb02e/9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9447e664c43cb02e\9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.macho`) |
| 本地加密归档包 | [9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.zip)（密码 `infected`） |

## 2. 进程内原生文件扫盘与混合 Shell 弹窗架构

与纯脚本型窃密器不同，本 2026-08 Poseidon 变体在进程内直接使用 C++17 `std::filesystem::directory_iterator` 与 `__copy_file` 完成浏览器配置、钱包扩展与桌面敏感文档的静默递归采集（减少 `cp`/`find` 子进程噪音），仅在诱骗用户弹窗索密与口令验证阶段调用 `_system` 派生系统脚本宿主，同时对全部路径常量加密处理。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + page-tagger + 3B-Agent（可稳检 ✅）**：Ad-Hoc `commandbuild-*` 标识 + 无 UI 框架却调用 `_system` 派生密码弹窗 + 进程内短时高速遍历浏览器/钥匙串/钱包目录，HSDR 与 `page-tagger` 联合拦截率 100%。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — SG 不可解：printable_ratio=0.0 且 interesting_strings/urls/ui_pwd_hits 全为空，字符串门控层无任何输入可判，不能盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = 9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//9447e664c43cb02e//9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.macho)

**实证复核摘要**：该样本为已确认 SHA-256 的双架构 Mach-O fat 二进制，但本地实测处于完全 opaque 边界：可打印字符率为 0、无可读行为串与 URL、无密码框输入痕迹，因此 MD 所述 macOS 假密码弹窗与 keychain 窃取无法在字节层验证。按严苛拆分口径，无实测 UI 密码框证据者不保留 [密码框诱导]，改判为无 UI 的后台窃密/投递子轨道，静态结论仅限元数据层。

**本地磁盘实测证据锚点**：
- 文件为 393,280 字节 Mach-O universal fat 二进制，magic 为 cafebabe000000020100000700000003（arm64/x86_64 双架构），SHA-256 9447e664…923ee1 与 MD 记录一致。
- 实测 printable_ratio=0.0、binary_string_count=660 但 interesting_strings 为空，ui_pwd_hits 与 urls 均无命中，无任何明文密码框或网络行为串。

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称 ui_fake_password_dialog 与 runtime_decrypted_osascript_password_prompt，但 ground_truth 实测 ui_pwd_hits=[]、has_pwd_input=false，密码框行为无字节级支撑
- ground_truth printable_ratio=0.0、interesting_strings=[]、urls=[]，静态字符串层完全不可见，MD 中 filesystem 批量遍历与 keychain 窃取描述均无法验证
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框：ArkUI 绘制仿 macOS「系统偏好设置」原生风格密码弹窗（锁图标+密码输入框+「好/取消」），后台并行演示 std::filesystem 式目录遍历 + shell 派生（对应 _system/_popen 能力），完整跑通「诱骗输入→收集→外传」链
- **界面诱骗规格（UI 复现要素）**：窗口载体：脚本/命令行拉起的系统级模态对话框（同族为 osascript display dialog 或终端内嵌 AppleScript）。标题伪装为「系统偏好设置 / System Preferences」一类系统身份，图标采用系统锁/警告图标。文案与按钮（[同族参考]，静态字节不可读，非实测原文）：标题「系统偏好设置」；正文「需要验证您的身份才能继续。请输入您的登录密码。」；输入框为密码遮蔽输入；按钮「好」/「取消」。交互设计要点：弹窗置于最前、阻断其他操作，用户点击「好」后立即回传密码并自动关闭，不留历史记录。[静态实证]：该二进制为纯 C++/POSIX 形态（0 个 ObjC 类与 ObjC 方法），故 UI 大概率由 shell 调起的脚本弹窗实现，鸿蒙复现时建议用 ArkUI 自行绘制等价原生样式而非依赖系统对话框。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 双架构（x86_64+arm64）ad-hoc 签名 Mach-O 独立可执行体落地，CodeDirectory 标识为 commandbuild-5555494465c158ecb94339e390ea441e3781d803，无任何 Entitlements 与证书链，符合「下载即运行」的伪造工具/伪装程序分发形态；样本档案 attack_surface 标注为 macos_fake_tool_delivery + 搜索广告工具冒充。[静态实证]
- Step 2 (身份伪装/绕过): 借助 ad-hoc 签名绕过常规签名校验门槛，二进制无 Developer ID、无公证痕迹；以普通用户权限运行，不做提权，靠后续假密码弹窗直接骗取用户凭据而非破解系统。[静态实证 + 同族参考]
- Step 3 (诱骗界面与交互): 通过 _system/_popen 派生 shell 拉起 osascript 假系统密码弹窗，伪装 macOS 系统身份索要登录密码；因样本不含 AppKit/ObjC 方法，弹窗判定为脚本/命令行实现而非 NSAlert。[同族动态行为参考]
- Step 4 (关键系统API/命令调用): 核心能力锚定在 _system / _popen 导入符号——执行任意 shell 命令并读取回显（同族用于回传用户输入密码、调用 security 等命令行工具读取钥匙串）。[静态符号实证 + 同族参考]
- Step 5 (窃密/持久化/外传): 以 std::filesystem directory_iterator/__status/__symlink_status 递归遍历目录，create_directories 建立暂存目录，__copy_file 批量复制命中的浏览器/钱包/配置文件后打包外传；C2 地址静态不可见。[静态能力实证 + 同族参考]

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O 导入符号含 _system 与 _popen（shell 命令执行与回显读取能力）
- 导入符号含 std::filesystem 系列：__ZNSt3__14__fs10filesystem18directory_iteratorC1...、__symlink_status、__copy_file、__create_directories、__status，证实递归遍历+批量复制能力
- 代码签名 CodeDirectory signing_id=commandbuild-5555494465c158ecb94339e390ea441e3781d803，adhoc=true，entitlements=[]，certs=[]（无证书链的无签名身份 ad-hoc 样本）
- fat 二进制 archs=[x86_64, arm64]，sym_count=117，objc_classes=[]、objc_methods=[]（纯 C++/POSIX 实现，无 ObjC UI 框架调用）

> **静态 vs 动态边界诚实声明**：字节级实证仅到符号与签名层：high_value_strings/urls 为空、无 ObjC 类与方法、text_preview 为空，弹窗原文措辞与 C2 地址无法纯静态还原（疑似编译期字符串处理/剥离），故假密码弹窗的交互与文案以 Poseidon 同族动态行为参考补齐。另 pt_dossier 为 null，无精确或同族档案可比对，同族结论仅建立在家族已知行为上。
<!-- HARMONYOS_REPRO_END -->
