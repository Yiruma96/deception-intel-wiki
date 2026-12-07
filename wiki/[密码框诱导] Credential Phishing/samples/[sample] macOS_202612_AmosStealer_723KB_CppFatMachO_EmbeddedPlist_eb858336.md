---
title: "macOS 2026-12 AmosStealer 723 KB 全加密 C++ 胖二进制（内嵌 Apple PropertyList 声明 + 零明文 C2 实样）"
type: sample-analysis
track: 密码框诱导
platform: macOS
family: "AmosStealer-Cpp-FatMachO"
sha256: eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c
first_seen: "2026-12-02"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\eb858336090d83a9\\eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.zip"
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
attack_surface: ["macOS-C++-stealer", "embedded-entitlements-plist"]
coercion_mechanisms: ["unverified-utility-dmg-lure"]
evasion_techniques: ["compile-time-string-encryption", "embedded-entitlement-plist"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "主演示：黑1A ArkUI 假系统密码框（C++/Qt 自绘等价）；配套文件收集沙箱（递归遍历/复制/删除）演示窃密前置链"
---
# macOS 2026-12 AmosStealer 723 KB 全加密 C++ 胖二进制（内嵌 Apple PropertyList 声明 + 零明文 C2 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c` |
| **归档 SHA-256（MalwareBazaar）** | `eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c` |
| **原始文件名 / 类型** | `amos_npdobmmptp4f1a27.macho` / `macho`（`723,072` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `macOS` / `AmosStealer-Cpp-FatMachO` |
| **首次捕获日期 / 情报标签** | `2026-12-02` / `AMOS, AmosStealer, Mach-O, machO, macOS, MioLab, stealer` |
| **本地解包实样路径** | [eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/eb858336090d83a9/eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\eb858336090d83a9\eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.macho`) |
| **本地原始加密归档路径** | [eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.zip`) |
| **挂载父页面** | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实样深度逆向摘要

2026-12-02 实时捕获的 723 KB **`AmosStealer` 自动化产线变种 `amos_npdobmmptp4f1a27.macho`**（`0xcafebabe` 通用胖二进制，同日批量生成 `amos_gfirnuju57umlktk.macho` 等多态哈希）。二进制在 Mach-O `__TEXT,__info_plist` 段内嵌标准 Apple `PropertyList-1.0.dtd` XML 以伪装规范桌面应用元数据，但全部密码弹窗文案与 C2 地址均经编译期全量加密，仅暴露 `libc++.1.dylib` 与 `libSystem.B.dylib` 基础链接。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`macho` / `723,072` 字节
- **文件头魔数**：`0xcafebabe`
- **提取网络指标（已去活）**：`hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`
- 编译期加密 + 内嵌 Plist 规范化伪装：723,072 字节双架构胖二进制保留合法 `<!DOCTYPE plist ... PropertyList-1.0.dtd>` 段，却隐藏全部敏感字符串。

## 4. 真实诱导与攻击链还原

由假下载页或 ClickFix 终端粘贴落地运行 -> 内存解密触发 macOS 密码弹窗与钥匙串/浏览器/钱包窃密。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`HSDR` 在未公证 `0xcafebabe` 二进制尝试读取 `login.keychain-db` 或遍历浏览器/加密钱包目录时实时拦截，联动 `page-tagger` 识别假系统弹窗。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 仅验证到内嵌 Apple 权限声明 plist，主体代码编译期全字符串加密，无 UI 密码框明文，SG 不可解。
- **落盘二进制精确校验**：`SHA-256 = eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/eb858336090d83a9/eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.macho)

**实证复核摘要**：小体积 C++ 胖 Mach-O 窃密体，仅静态可读内嵌 Apple 权限声明段，主体代码与 C2 均编译期加密；伪造密码框属未验证推断，静态边界为元数据加少量明文字符串。

**本地磁盘实测证据锚点**：
- 内嵌 plist 含 com[.]apple[.]security[.]get-task-allow 及 temporary-exception[.]files[.]absolute-path[.]read-only / mach-lookup[.]global-name 特权声明
- 723,072 字节胖 Mach-O、printable_ratio=0.001、仅 987 条串，无明文 C2 或密码弹窗文案，主体为全字符串加密

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称伪造工具 DMG 执行诱导，实测仅见权限声明 plist 与零明文 C2，无诱导界面或密码框字节证据
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：主演示：黑1A ArkUI 假系统密码框（C++/Qt 自绘等价）；配套文件收集沙箱（递归遍历/复制/删除）演示窃密前置链
- **界面诱骗规格（UI 复现要素）**：窗口载体：[同族参考] AmosStealer 系原生/自绘假密码框；C++ 变体可用 Qt/自绘窗口复现。标题伪装：“macOS”或伪装工具名（如“系统清理/格式转换工具”）；图标：工具图标或系统锁；文案：“请输入密码以继续”“需要验证您的身份以完成安装”；密码框 + “好”/“取消”。本样本 267 个符号均为文件系统原语，无 UI 字符串，故全部文案标注同族参考。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 723,072 字节 x86_64 Mach-O（ncmds=18、sym_count=267），MD 标注 unverified-utility-dmg-lure，伪装实用工具 DMG 诱导运行。
- Step 2 (身份伪装/绕过): C++ 静态链接实现，字符串全加密并内嵌 Apple PropertyList 声明；deep_gt 无 ObjC 类/方法、无明文 URL，规避 Objective-C 与字符串检测。
- Step 3 (诱骗界面与交互): [同族动态行为参考] AmosStealer 家族弹假系统密码框；本样本符号均为 std::__fs 文件系统原语，未见 UI 字符串，弹窗形态按同族档案标注。
- Step 4 (关键系统API/命令调用): 静态实证 recursive_directory_iterator、copy_file、remove_all、basic_ifstream/ofstream；[同族参考] 另有 osascript/dscl/curl 原语（本变体节选中未出现）。
- Step 5 (窃密/持久化/外传): 递归遍历用户目录→复制/暂存敏感文件→remove_all 清理痕迹→[同族参考] 压缩外传 C2；C2 地址静态不可见。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- sym_count=267，含 __ZNKSt3__14__fs10filesystem28recursive_directory_iterator13__dereferenceEv 与 __increment 系列，证明递归目录遍历能力。
- __ZNSt3__14__fs10filesystem11__copy_fileERKNS1_4pathES4_NS1_12copy_optionsEPNS_10error_codeE 与 __ZNSt3__14__fs10filesystem12__remove_allERKNS1_4pathEPNS_10error_codeE：复制与删除原语。
- __ZNSt3__114basic_ifstreamIcNS_11char_traitsIcEEEC1B8ne200100INS_4__fs10filesystem4pathEvEERKT_j 与 basic_ofstream 构造：本地文件读写/暂存能力。
- size=723,072、macho.arch=x86_64、ncmds=18；deep_gt 未给出 high_value_strings/urls 明文，符合全加密 C++ 变体。

> **静态 vs 动态边界诚实声明**：267 个 C++ filesystem 符号（recursive_directory_iterator、copy_file、remove_all、fstream）为实证，足以证明文件遍历/复制/清理能力；但没有任何 UI 字符串或 URL 明文，假密码框与 C2 链只能按 AmosStealer 同族动态参考标注。
<!-- HARMONYOS_REPRO_END -->
