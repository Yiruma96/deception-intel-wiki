---
title: "macOS 2026-06 AmosStealer 年中迭代体 Fanave.bin（750 KB 全加密 C++ 胖二进制 + 内嵌 Plist 纵向对照实样）"
type: sample-analysis
track: 密码框诱导
platform: macOS
family: "AmosStealer-Cpp-FatMachO"
sha256: f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281
first_seen: "2026-06-17"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f284297b7bf55161\\f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.zip"
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
attack_surface: ["macOS Mach-O executable", "Apple entitlement metadata"]
coercion_mechanisms: ["no verified lure (encrypted payload)"]
evasion_techniques: ["universal fat Mach-O (cafebabe)", "compile-time string encryption"]
solvable_layers: ["HSDR"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI CustomDialog 假系统密码框（脚本/原生混合路线）+ 文件替换链：鸿蒙侧先弹伪系统更新密码框，取得凭据后递归遍历沙箱/公共目录、复制并删除原钱包文件完成替换，再外传"
---
# macOS 2026-06 AmosStealer 年中迭代体 Fanave.bin（750 KB 全加密 C++ 胖二进制 + 内嵌 Plist 纵向对照实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281` |
| **归档 SHA-256（MalwareBazaar）** | `f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281` |
| **原始文件名 / 类型** | `Fanave.bin` / `macho`（`750,400` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `macOS` / `AmosStealer-Cpp-FatMachO` |
| **首次捕获日期 / 情报标签** | `2026-06-17` / `AMOS, AmosStealer, ClickFix, Mach-O, machO, macOS, MioLab` |
| **本地解包实样路径** | [f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f284297b7bf55161/f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f284297b7bf55161\f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.macho`) |
| **本地原始加密归档路径** | [f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.zip`) |
| **挂载父页面** | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实样深度逆向摘要

2026-06-17 捕获的 750 KB **`AmosStealer` 2026 年中版本 `Fanave.bin`**（同日另见 723 KB `Dezuboh.bin`）。与 2026 年 12 月 `eb858336`（723 KB）形成跨越 6 个月的纵向代码演进对照：证明 `AmosStealer` 自 2026 年中起便彻底稳定在 **720–750 KB 全加密无明文 C++ Universal Fat Mach-O + 内嵌 Apple Plist** 架构，长期稳定绕过纯静态字符串特征查杀。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`macho` / `750,400` 字节
- **文件头魔数**：`0xcafebabe`
- **提取网络指标（已去活）**：`hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`
- 6 个月跨周期架构稳定性铁证：2026-06（750 KB `Fanave.bin`）至 2026-12（723 KB `amos_*.macho`）共享一致的双架构编译与全字符串加密范式。

## 4. 真实诱导与攻击链还原

以虚假工具软件名 `Fanave` 诱骗在 macOS 绕过 Gatekeeper 执行 -> 内存解密唤起假密码弹窗并窃取钥匙串、浏览器凭据与加密钱包。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：进一步证实端侧必须以 `HSDR` 敏感资产访问监控与 `page-tagger` 密码框视觉检测为主导，而非依赖极易被全加密绕过的静态字符串匹配。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 样本为全加密胖 Mach-O，无任何可读页面/UI 文本，不构成 SG 可判定输入。
- **落盘二进制精确校验**：`SHA-256 = f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f284297b7bf55161/f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.macho)

**实证复核摘要**：该样本为 750 KB 全加密胖 Mach-O，静态仅能确认 Mach-O 结构与内嵌 entitlements 元数据，未见任何 UI 密码框或网络串，行为层被编译期加密遮蔽；据此按后台窃密/投递类归入 silent_infostealer_dropper，判定止于静态元数据与行为边界。

**本地磁盘实测证据锚点**：
- Mach-O magic 为 cafebabe（FAT 胖二进制），大小 750,400 字节，printable_ratio 仅 0.001
- 仅 987 条字符串，可见内容为内嵌 entitlements plist（get-task-allow、temporary-exception.files.absolute-path.read-only、mach-lookup.global-name）及 Apple plist DTD（hxxp://www[.]apple[.]com/...），无 URL/域名

**自查纠偏记录（较旧版报告修正项）**：
- MD 归入[密码框诱导]，但 ground_truth 中 ui_pwd_hits/urls 均为空、has_pwd_input=false，无假密码弹窗证据
- MD 将 page-tagger 列为可解层，零明文胖二进制不支持该层级
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI CustomDialog 假系统密码框（脚本/原生混合路线）+ 文件替换链：鸿蒙侧先弹伪系统更新密码框，取得凭据后递归遍历沙箱/公共目录、复制并删除原钱包文件完成替换，再外传
- **界面诱骗规格（UI 复现要素）**：[同族参考] 加密 C++ AMOS 变体，运行期以 osascript/系统模态弹假密码框：标题口吻为“需要你的密码才能完成安装/更新”，隐藏回显，按钮为“好/继续”；被拒或超时后重复弹出，常与伪造安装进度窗交替出现以强化紧迫感。注：本样本 hi-value 字符串为空、符号表无 UI 相关导入，故全部文案标为同族参考，不做字节声称。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 750,400 字节 universal fat Mach-O（cafebabe，x86_64+arm64），落盘名伪装为 Fanave.bin，常见于假会议软件/假浏览器更新的下载链。
- Step 2 (身份伪装/绕过): 纯 C++ 实现，objc_classes/objc_methods 全空，规避 Objective-C 运行时特征；字符串编译期加密，静态无 IOC、无 URL 明文。
- Step 3 (诱骗界面与交互): [同族参考] 运行后弹假系统密码框（行为1A），伴随假“安装/更新需要授权”提示，诱导输入登录密码。
- Step 4 (关键系统API/命令调用): std::filesystem recursive_directory_iterator 递归遍历目录 → copy_file 复制目标 → basic_ofstream 按路径写文件 → remove_all 删除原文件，构成“收集→替换→清理”的完整文件操作链。
- Step 5 (窃密/持久化/外传): [同族参考] 打包钥匙串、浏览器凭据/Cookie、钱包数据回传 C2，并以替换后的二进制实现后续盗币/持久化。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- __ZNSt3__14__fs10filesystem28recursive_directory_iterator13__dereferenceEv 与 ...18directory_iterator11__incrementEPNS_10error_codeE（递归目录遍历，sym_count=267 的 C++ 文件系统密集导入）
- __ZNSt3__14__fs10filesystem11__copy_fileERKNS1_4pathES4_NS1_12copy_optionsEPNS_10error_codeE（路径到路径复制，符合钱包/应用替换模式）
- __ZNSt3__14__fs10filesystem12__remove_allERKNS1_4pathEPNS_10error_codeE（递归删除源目录，清理痕迹）
- __ZNSt3__114basic_ofstreamIcNS_11char_traitsIcEEEC1B8ne200100INS_4__fs10filesystem4pathEvEERKT_j 与 __ZNKSt3__14__fs10filesystem4path11__extensionEv（按路径与扩展名筛选写文件）

> **静态 vs 动态边界诚实声明**：符号表与二进制结构直接证实其为 C++ 文件系统操作型窃密器（遍历/复制/删除/写入），且无 ObjC 类与明文串；假密码框文案、外传域名与第二阶段载荷因编译期字符串加密及本次 deep_gt 节选截断无法静态还原，全部按 AMOS 同族动态行为标注。
<!-- HARMONYOS_REPRO_END -->
