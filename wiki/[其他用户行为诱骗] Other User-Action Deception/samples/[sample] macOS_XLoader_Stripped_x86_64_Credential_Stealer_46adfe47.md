---
title: "macOS XLoader（124KB 深度去符号 x86_64 Mach-O 凭据窃取与键盘记录实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: macOS
family: "XLoader (FormBook macOS)"
sha256: 46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d
archive_sha256: "73510fb2dd55c8d39fceccaac4a6c695e2db4ec3d4e19f47da648527ca4ab970"
first_seen: "2021-08-02"
source_pool: local_malwarebazaar_mac
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\46adfe4740a12645\\46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d.zip"
attack_surface: ["macOS-x86_64-Mach-O", "unsigned-no-cert-chain", "opaque-no-plaintext-behavior"]
coercion_mechanisms: ["unverified-social-engineering-lure"]
evasion_techniques: ["no-code-signing-certificate", "no-extractable-behavior-strings", "opaque-encrypted-content"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "其他社工投递"
harmony_demo_mapping: "静默驻留对照组：模拟键盘事件采集（对照键盘记录）与浏览器/凭据文件读取后外传，无弹窗；用于对照有 UI 的密码框诱导样本"
---
# macOS XLoader（124KB 深度去符号 x86_64 Mach-O 凭据窃取与键盘记录实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d` |
| **原始交付文件名 / 归档** | `46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d` |
| **归属家族 / 赛道** | `XLoader (FormBook macOS)` / **密码框诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2021-08-02`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `127,824` 字节 |
| **本地落盘路径（永久留存）** | [46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/46adfe4740a12645/46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d) |
| **本地归档路径** | [46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d.zip) |
| **父级事件档案** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 核心发现摘要

跨平台 MaaS `FormBook` 的 macOS 演进版 **`XLoader`** 实样（124 KB `x86_64` 64 位 Mach-O，魔数 `cffaedfe07000001`）。静态反汇编/字符串审验显示该样本采用了极度彻底的符号剥离与全量字符串加密（仅依赖 `/usr/lib/libSystem.B.dylib` 与 `/usr/lib/dyld`，明文区几乎为零），是 macOS 端“纯静态字符串特征全面失效”的典型对抗样本。

## 3. 逆向与静态结构实证

- 极限静态对抗：124 KB 完整可执行体中未暴露任何明文 URL、API 路径或提示文案，导入依赖被压至仅剩 `/usr/lib/dyld` 与 `/usr/lib/libSystem.B.dylib`，所有高敏框架与 C2 均在运行时动态解密解析。
- 跨平台 MaaS 联动：与 Wave 33 Windows `FormBook` `.wsf`（`d8911e00`）构成跨 Windows/macOS 同家族实证对照，印证商业化窃密套件通过伪装财务对账单或跨平台 Java/办公附件同时收割双端凭据。
- 无签名风险：未携带有效 Apple Developer ID 签名，需配合社工欺骗或旧版系统/Java 渠道落地。

## 4. 完整诱导与攻击链还原

以跨平台发票/对账单或假 Java 包投递至 macOS -> 诱导打开后释放无签名 124 KB `XLoader` Mach-O -> 运行时解密内存配置并驻留 `LaunchAgents` -> 后台窃取浏览器保存密码、剪贴板与键盘击键。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`macOS-Native-MachO-Infostealer`, `macOS-Keylogger-Clipboard-Stealer`
- **诱导心理机制**：`fake-java-office-attachment-lure`
- **对抗逃逸特征**：`heavy-string-encryption`, `stripped-symbol-table`, `minimal-libc-imports`
- **分层落地判定**：`SG` 针对“高熵加密代码段 + 极简 `libSystem.B.dylib` 单依赖 + 全量去符号 + 无有效商业签名”组合赋予高静态可疑分；`HSDR` 在其运行时动态加载敏感框架、读取浏览器密码库或注册 `CGEventTap` 键盘钩子时精准拦截；`3B-Agent` 结合邮件/文档下载源与异常运行时 API 解析确认为高危窃密体。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实测仅能确认 64 位小端 x86_64 Mach-O 魔数与无签名证书状态，bin_beh 为空、无可提取行为明文字符串，SG 静态层缺乏可验证的语义证据，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/46adfe4740a12645/46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d)

**实证复核摘要**：该样本确为磁盘留存的 127,824 字节 x86_64 Mach-O，哈希与归档名一致、无内嵌签名证书，平台与架构归属可由字节实证。但二进制未暴露任何行为明文字符串（bin_beh 为空），原报告据此宣称的键盘记录/剪贴板窃取、假 Java/Office 附件诱饵及 SG 静态层可解性均无法在本地字节中复核，构成对不透明二进制的静态能力过度声明。诚实口径应剔除 SG 层，仅保留 HSDR 与 3B-Agent 的行为沙箱层，并将 analysis_depth 限定为 opaque_binary_behavior_only；其 XLoader 家族归属与诱饵叙事只能标注为外部情报推断，密码框类 UI 诱骗在字节层面未能证实。

**本地磁盘实测证据锚点**：
- 落盘文件 127,824 字节，实际 SHA-256 与磁盘文件名 46adfe47…5d 完全一致，属内容寻址留存样本。
- 魔数 cffaedfe07000001 判定为 64 位小端 Mach-O，CPU 类型 0x01000007 即 x86_64，与 macOS 平台归属一致。
- bin_certs 与 bin_beh 均为空数组：无可提取签名证书链，亦无任何行为明文字符串可作交叉验证。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告将 SG 列入 solvable_layers 并宣称键盘记录/剪贴板窃取等行为，但 ground_truth 中 bin_beh=[]，二进制为不透明内容，未提取到任何行为明文字符串，SG 静态层结论无本证支撑。
- coercion_mechanisms「fake-java-office-attachment-lure」在本地字节中无任何对应明文证据，属外部家族情报推断而非实测。
- bin_certs=[] 显示无内嵌签名证书链（未签名或 ad-hoc），原报告未记录该签名状态这一可实证事实。
- 「深度去符号」表述无法由魔数单独证实（符号表有无未在 ground_truth 中给出），应降级为推断口径。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`其他社工投递`
- **方案 A 归属赛道**：`其他用户行为诱骗`（细分类型：`silent_infostealer_dropper`）
- **对应鸿蒙 PC 模拟目标**：静默驻留对照组：模拟键盘事件采集（对照键盘记录）与浏览器/凭据文件读取后外传，无弹窗；用于对照有 UI 的密码框诱导样本
- **界面诱骗规格（UI 复现要素）**：[实测字节] 无任何明文弹窗/文案（deep_gt 全空）；[同族参考] XLoader/FormBook 投递侧借伪造办公文档（PDF/Word 图标）或伪装合法软件安装器诱导打开，运行期无假密码框——现有 MD 定性为凭据窃取+键盘记录，复现时 UI 仅保留'双击伪文档'投递载体，无弹窗交互

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): MalwareBazaar 2021-08-02 收录，127,824 字节 x86_64 Mach-O；[同族参考] XLoader/FormBook 以伪造办公文档/软件安装器诱饵分发
- Step 2 (身份伪装/绕过): 无签名、无证书、LC_SYMTAB 仅 4 个符号（深度去符号），刻意抹除身份与行为指纹
- Step 3 (诱骗界面与交互): deep_gt 无任何明文 UI 字符串，静态无法证实任何弹窗/诱骗界面；现有 MD 的'凭据窃取与键盘记录'定性不含假密码框行为证据
- Step 4 (关键系统API/命令调用): api_symbols 为空、无框架依赖记录，具体系统调用纯静态不可定位；[同族参考] XLoader macOS 版以键盘事件监听/劫持 + 浏览器凭据数据库（Keychain/Cookie/自动填充）读取为核心
- Step 5 (窃密/持久化/外传): 窃取数据经加密 C2 信道外传，字符串表无明文端点；持久化机制静态不可见

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O x86_64，ncmds=14、LC_SYMTAB sym_count=4（深度去符号）
- code_sig: signed=false，certs=[] entitlements=[]
- frameworks=[]、api_symbols=[]、objc_classes/methods=[]、high_value_strings=[]、urls=[]（全空静态指纹）

> **静态 vs 动态边界诚实声明**：仅 Mach-O 头、4 个符号与'无签名/无明文'可作静态铁证；XLoader 家族的键盘记录与凭据窃取链为 [同族动态行为参考]，弹窗环节无任何静态证据，故不归入密码框诱导。
<!-- HARMONYOS_REPRO_END -->
