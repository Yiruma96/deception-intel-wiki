---
title: "[sample] macOS_MB_ResightMac_UniversalCppStealer_3fa5c736（本地MB库macOS实样resightmac：811KB C++双架构Ad-Hoc无明文窃密载荷）"
category: 密码框诱导
platform: macOS
family: ResightMac-Stealer
sha256: 3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e
archive_sha256: f5e57bd1222ba51039c761f6311f79f4f4de903e89787c1eeea8c0fd6184601a
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\3fa5c736efc543db\\3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["unsigned_universal_fat_macho", "opaque_native_binary"]
coercion_mechanisms: ["no_verified_coercion_surface"]
evasion_techniques: ["stripped_behavior_strings", "no_signature_cert_chain"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI 假系统密码框（主）+ 后台文件收集/清痕：鸿蒙侧用沙箱目录模拟递归枚举用户数据、复制到临时目录后删除"
---
# [sample] macOS_MB_ResightMac_UniversalCppStealer_3fa5c736（本地MB库macOS实样resightmac：811KB C++双架构Ad-Hoc无明文窃密载荷）

> **一句话画像**：本地 MalwareBazaar macOS 恶意库实样 **`resightmac`**（811.0 KB Universal Fat C++，`adhoc=True`、`id=resightmac`）：采用 `libc++` 双架构编译并对全部字符串、弹窗话术与外传域名做高强度隐藏（静态明文关键词零暴露），作为无开发者公证的中型原生窃密载荷配合社工引导在目标终端执行。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `ResightMac-Stealer` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.macho` / `Universal Fat` / `811,040` 字节 |
| 代码签名链 / CodeSign ID | `Ad-Hoc 临时签名` / `resightmac` |
| 编译器与运行时 / 静态行为命中 | `cpp` / `packed_or_container_payload` |
| 本地解包实体路径 | [3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.macho](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3fa5c736efc543db/3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3fa5c736efc543db\3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.macho`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.zip`) |
| 挂载主事件档案 | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 实际攻击手法与静态逆向实证

- **中型无明文 C++ 双架构窃密器实证**：在 `169 KB`（`Odyssey`）至 `5.1 MB`（`AMOS`）之间补齐 `811 KB` 中等体积无明文 C++ 实样，进一步量化 2025–2026 macOS 窃密器静态脱敏比例——凸显运行期 `HSDR` 行为监控对静态加密载荷的不可替代性。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_credential_and_keychain_stealer, macos_unsigned_universal_fat_binary`
  - 诱导/胁迫机制：`fake_mac_utility_resightmac_masquerade`
  - 规避与对抗特征：`811kb_stripped_cpp_universal_fat, adhoc_codesign_resightmac_zero_cleartext`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对来自外部下载/终端执行的无公证 Ad-Hoc Universal Fat 高熵 C++ 载荷提升风险权重。
  - **HSDR（高敏行为识别）**：在运行期捕获其调用 `osascript`/原生密码框、读取浏览器 SQLite 与钱包文件及压缩外传，完成动态兜底闭环。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — bin_beh 为空、无任何明文行为字符串的原生 Mach-O，静态层无法形成有效检测特征，按零信任原则剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3fa5c736efc543db/3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.macho)

**实证复核摘要**：实样为 811,040 字节的 Universal Fat Mach-O（cafebabe00000002，2 个架构切片），本地取证显示其无任何签名证书链，且未暴露任何行为字符串——弹窗文案、外传域名与文件路径均无明文，属典型不透明原生二进制。原报告所述 C++/libc++、Ad-Hoc 标识 resightmac、假工具诱骗话术与钥匙串窃密等属性均无法由 ground_truth 复核，静态分析边界止于文件头、签名空集与行为字符串空集。样本应保留但按不透明二进制口径重写：剔除 SG 层，仅保留行为侧可观测层（HSDR/3B-Agent），并删除未经字节验证的家族行为断言。

**本地磁盘实测证据锚点**：
- 魔数 cafebabe00000002 证实样本为 Universal Fat Mach-O 且 Fat 头声明 2 个架构切片，总大小 811,040 字节。
- bin_certs 为空数组：本地取证未提取到任何代码签名证书链，与无正式开发者签名/公证的判断相容。
- bin_beh 为空数组：行为字符串扫描零命中，弹窗话术、域名/URL 与文件路径均未以明文暴露。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称的 C++/libc++ 运行时、Ad-Hoc 签名标识 id=resightmac、假工具诱骗话术与钥匙串/凭据窃密语义，在 ground_truth 中均无对应证据：bin_certs 为空、bin_beh 为空，无法复核；fat 头仅能证实双架构切片，不能证实语言与行为。
- 原 MD 将 SG 列入可解层，但该样本为无明文行为特征的原生二进制，静态层不具备可检测面，与不透明二进制事实矛盾。
- 原 MD 的 fake_mac_utility_resightmac_masquerade 等话术缺少字节层依据，属推断性表述。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI 假系统密码框（主）+ 后台文件收集/清痕：鸿蒙侧用沙箱目录模拟递归枚举用户数据、复制到临时目录后删除
- **界面诱骗规格（UI 复现要素）**：[实测字节] 静态无弹窗文案：high_value_strings=[]、urls=[]、无 ObjC 类/方法、frameworks 为空；仅见 811,040 字节双架构 C++ 窃密器与 filesystem 收集链。[同族参考] AMOS 系以系统认证风格弹窗（Apple 锁图标 + 隐藏密码输入框 + “好/取消”）索取登录密码；本样本是否弹框无静态字节支持，复刻前必须动态确认——若实测静默无弹窗，应撤出本赛道，改判静默窃密。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 811,040 字节通用双架构裸 Mach-O（Ad-Hoc、无证书链），经伪应用或捆绑宿主诱导用户双击运行；具体外层包裹静态未证实。
- Step 2 (身份伪装/绕过): ad-hoc 临时签名无开发者身份与公证，规避身份溯源；裸二进制无 Info.plist 可查，伪装依赖宿主文件名与图标。
- Step 3 (诱骗界面与交互): 静态无任何可读弹窗字节；按同类 macOS 窃密木马行为模式标注 [同族动态行为参考] 假系统密码框索取密码，待真机验证。
- Step 4 (关键系统API/命令调用): std::filesystem recursive_directory_iterator 递归遍历 + __copy_file 复制 + __create_directories 建目录 + __temp_directory_path 临时暂存 + __remove_all/__remove 清痕，构成“收集→暂存→清理”三段式。
- Step 5 (窃密/持久化/外传): 无明文 URL/域名（urls=[]）；[同族参考] 收集数据打包上传 C2 后删除临时文件；持久化细节静态不可见。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- std::filesystem recursive_directory_iterator::__dereference/__increment、__copy_file、__create_directories、__temp_directory_path、__remove_all 等收集-暂存-清痕符号链
- 149 个符号、18 条 load command，无 ObjC 类/方法、无 frameworks
- 811,040 字节双架构 Mach-O，high_value_strings=[]、urls=[] 全空（行为字符串已剥离）

> **静态 vs 动态边界诚实声明**：文件收集、临时目录暂存与清痕能力由 C++ filesystem 符号实证；因二进制字符串剥离，假密码框与 C2 无静态字节支持，标注为同族动态参考（opaque_binary_behavior_only），需在鸿蒙复现前用真机动态确认，若实测无弹窗应改判为静默窃密。
<!-- HARMONYOS_REPRO_END -->
