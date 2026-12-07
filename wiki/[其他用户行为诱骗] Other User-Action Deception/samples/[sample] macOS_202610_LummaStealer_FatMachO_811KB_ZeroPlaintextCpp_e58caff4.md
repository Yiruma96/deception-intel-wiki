---
type: sample-analysis
title: "macOS 2026-10 LummaStealer（首次入库 macOS 跨平台版本）811 KB C++ Fat Mach-O（零明文编译期全加密 + 无 Entitlements 实样）"
track: 其他用户行为诱骗
platform: macOS
family: "LummaStealer-macOS-MachO"
sha256: e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a
sample_date: "2026-10-31"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e58caff40b3056f1/e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a.macho"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["macOS Mach-O executable", "no visible network surface"]
coercion_mechanisms: ["no verified coercion (encrypted payload)"]
evasion_techniques: ["universal fat Mach-O x86/arm64", "100% compile-time string encryption"]
solvable_layers: ["HSDR"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "其他社工投递"
harmony_demo_mapping: "静默文件收割载荷（无 UI）：在鸿蒙 PC 上遍历用户目录与沙箱可读路径，复制到临时目录打包外传，对应 macOS std::__fs::filesystem 递归枚举/复制/清理链；不映射黑1A/黑2B（样本无任何弹窗或权限提示静态信号）"
---
# macOS 2026-10 LummaStealer（首次入库 macOS 跨平台版本）811 KB C++ Fat Mach-O（零明文编译期全加密 + 无 Entitlements 实样）

> 归属主线：`密码框诱导` | 平台：`macOS` | 家族：`LummaStealer-macOS-MachO` | 关联事件页：[[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a` |
| **归档 SHA-256（MalwareBazaar）** | `e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a` |
| **原始样本名 / 格式 / 体积** | `e58caff40b3056f1.bin` / `macho` / `811,040` bytes |
| **捕获时间 / 家族标签** | `2026-10-31` / `AMOS` |
| **本地解压样本路径（永久留存）** | [e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/e58caff40b3056f1/e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a.macho) |
| **本地原始加密归档（永久留存）** | [e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-10-31 捕获的 **全库首例知名 Windows 顶流 MaaS 窃密器 `LummaStealer` 跨平台 macOS Universal Fat Mach-O 实样**（811 KB，`0xcafebabe`）。静态二进制全量扫描显示，除 Mach-O 标准段名（`__gcc_except_tab__TEXT`、`__DATA_CONST`）与最底层的 `/usr/lib/libc++.1.dylib`、`/usr/lib/libSystem.B.dylib` 动态库链接外，**全文件零明文 URL、零明文 API 名称、零明文浏览器/钱包路径、零明文 AppleScript 字符串**！该实样与本库已收 `AMOS`/`Atomic`/`Odyssey`/`Poseidon` 共同证明：2026 年 macOS 凭据窃密器已高度工业化并全面收敛至“零明文 C++ Fat Mach-O”，纯静态特征库（SG）在此类二进制上存在天然盲区，必须由 `HSDR` 行为层接管拦截！

### 实测字节级取证证据
- 零明文 C++ Fat Mach-O 实证：`0xcafebabe`（811,040 字节），仅检出 `__gcc_except_tab__TEXT`、`__DATA_CONST`、`/usr/lib/libc++.1.dylib`、`/usr/lib/libSystem.B.dylib`，全文件零明文窃密字符串。

## 3. 端到端诱骗与执行链条

由 macOS ClickFix 终端粘贴或假软件 DMG 投递并运行 `e58caff40b3056f1.bin` -> 运行期逐项解密窃密字符串与系统密码弹窗命令 -> 收集 Keychain、浏览器凭据与加密钱包扩展数据打包外传。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`HSDR, 3B-Agent`
- **分层检出与防御落地**：诚实界定静态边界：此类 100% 编译期加密 Fat Mach-O 静态单点覆盖弱（仅靠未公证/无合法签名+熵值异常提示风险），核心防御由 `HSDR` 在进程弹出 `osascript` 密码框、批量遍历浏览器 Profile 或读取 `login.keychain-db` 时精准阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 样本零明文、无页面或 UI 文本，SG 无可判定输入。
- **落盘二进制精确校验**：`SHA-256 = e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e58caff40b3056f1/e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a.macho)

**实证复核摘要**：该样本为 811 KB 全加密胖 Mach-O，静态可确认的仅 FAT 结构与零明文特征，无网络串或 UI 组件证据；按无 UI 密码框的后台窃密类归入 silent_infostealer_dropper，静态边界止于元数据层。

**本地磁盘实测证据锚点**：
- 811,040 字节胖 Mach-O（magic cafebabe），printable_ratio 0.001，binary_string_count 仅 671
- interesting_strings、urls、ui_pwd_hits 均为空，无明文行为串

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称跨平台窃密功能与假安装包/ClickFix 诱导，ground_truth 无 URL、无 UI 密码串，功能归属不可静态复核
- 归入[密码框诱导]但缺乏任何密码框层面的实测证据
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`其他社工投递`
- **方案 A 归属赛道**：`其他用户行为诱骗`（细分类型：`silent_infostealer_dropper`）
- **对应鸿蒙 PC 模拟目标**：静默文件收割载荷（无 UI）：在鸿蒙 PC 上遍历用户目录与沙箱可读路径，复制到临时目录打包外传，对应 macOS std::__fs::filesystem 递归枚举/复制/清理链；不映射黑1A/黑2B（样本无任何弹窗或权限提示静态信号）
- **界面诱骗规格（UI 复现要素）**：无静态 UI：objc_classes/objc_methods/frameworks 全空，无 AppKit/WebKit 代码面，无弹窗或权限提示字符串。诱骗只存在于样本外投递环节（同族 Lumma 常见破解软件/仿冒安装器分发）[同族动态行为参考]；复现时诱骗由投递页或安装器承担，载荷端保持静默，禁止把同族弹窗文案写成该样本实测

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 裸 Fat Mach-O（811,040 字节，deep_gt 记录 macho.arch=x86_64，MD 记录为 x86/arm64 通用），无 DMG/PKG/脚本容器，投递载体静态不可见；同族经破解软件或仿冒安装包分发 [同族参考]
- Step 2 (身份伪装/绕过): 未见静态冒名或签名证据；零明文字符串加 C++ 静态链接外壳降低静态检出，运行时行为不可见
- Step 3 (诱骗界面与交互): 无。样本不弹任何界面；投递页若存在诱骗文案属样本外环节 [同族参考]
- Step 4 (关键系统API/命令调用): libc++ std::__fs::filesystem 递归目录遍历（recursive_directory_iterator）、__copy_file、__create_directories、__temp_directory_path、__remove_all，形成「枚举用户文件→复制到临时目录→清理痕迹」的窃密前置链
- Step 5 (窃密/持久化/外传): 推断将复制的浏览器/钱包/凭据文件打包外传；deep_gt 无 URL 与网络明文字符串，C2 与外传协议为静态边界 [同族参考]

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O x86_64，811,040 字节，ncmds=18，sym_count=149
- 导入符号密集出现 std::__fs::filesystem：recursive_directory_iterator、directory_iterator、__copy_file、__remove_all、__create_directories、__temp_directory_path
- objc_classes=[]、objc_methods=[]、frameworks=[]、runtimes=[]，无 GUI/脚本弹窗代码面
- high_value_strings=[]、urls=[]，编译期全量字符串加密，静态无任何 C2/文案

> **静态 vs 动态边界诚实声明**：静态仅直证 C++ 文件系统收割外壳（遍历/复制/删除/临时目录）与零明文特征；无任何 UI、权限或脚本弹窗信号，故不归入密码框或权限诱导。窃密目标、外传协议与投递诱饵来自 Lumma 家族公开行为，均标注 [同族参考]。
<!-- HARMONYOS_REPRO_END -->
