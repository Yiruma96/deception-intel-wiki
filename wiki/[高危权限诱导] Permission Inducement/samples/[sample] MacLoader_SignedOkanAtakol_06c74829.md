---
title: "[sample] MacLoader_SignedOkanAtakol_06c74829（有效Apple开发者签名绕过Gatekeeper并清除隔离标志拉取二阶段载荷）"
category: 密码框诱导
platform: macOS
family: SignedMacLoader
sha256: 06c74829d8eee3c47e17d01c41361d314f12277d899cc9dfa789fe767c03693e
archive_sha256: ed71f093289696ab1af2a531ecf9e2e68f15273538f51ae39ffd51be53de27f3
first_seen: Historical/LocalPool
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\06c74829d8eee3c4\\inner_extracted\\06c74829_06c74829d8eee3c47e17d01c41361d314f12277d899cc9dfa789fe767c03693e.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\06c74829d8eee3c47e17d01c41361d314f12277d899cc9dfa789fe767c03693e.zip"
attack_surface: ["signed_macos_loader", "remote_stage2_fetch"]
coercion_mechanisms: ["valid_developer_id_trust_abuse"]
evasion_techniques: ["apple_developer_id_cert_chain", "quarantine_xattr_removal", "universal_fat_binary"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, SignedMacLoader]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_gatekeeper_dmg_bypass
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "Gatekeeper·DMG侧载安装绕过"
harmony_demo_mapping: "对应以 Gatekeeper 信任滥用为基础的侧载信任绕过：鸿蒙 PC 模拟①用户安装第三方 .hap 时因借用/伪造可信开发者签名而放行安装；②应用首启后自行清除沙箱内来源/隔离标记（语义对应 removexattr 清 com.apple.quarantine）；③启动即通过 @ohos.net.http 向 hxxps://gatemaden[.]space/curl/<hash> 定向拉取二阶段载荷。评测点：安装器签名信任评估 + 首启后异常网络外联 + 隔离属性被清除的时序。"
---
# [sample] MacLoader_SignedOkanAtakol_06c74829（有效Apple开发者签名绕过Gatekeeper并清除隔离标志拉取二阶段载荷）

> **一句话核心结论**：76 KB Universal Fat macOS 载荷，持有真实有效苹果开发者签名 `Developer ID Application: OKAN ATAKOL (GNJLS3UYZ4)` 与伪装标识 `co.runtime.helper.b3f9a2`，直接绕过 Gatekeeper 校验后清除隔离属性并从 `gatemaden[.]space` 拉取二阶段窃密与假密码弹窗载荷。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `06c74829d8eee3c47e17d01c41361d314f12277d899cc9dfa789fe767c03693e` |
| 归档包 SHA-256 / 体积 | `ed71f093289696ab1af2a531ecf9e2e68f15273538f51ae39ffd51be53de27f3` / `76,440` 字节（含 `1` 项） |
| 威胁家族 / 平台 / 来源池 | **SignedMacLoader** / macOS / `MalwareBazaar_LocalMac` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |
| 归档内核心路径 | `06c74829d8eee3c47e17d01c41361d314f12277d899cc9dfa789fe767c03693e.macho` |
| Mach-O 架构 / 签名链 | `Universal Fat` / `Developer ID Application: OKAN ATAKOL (GNJLS3UYZ4)` (`id=co.runtime.helper.b3f9a2`) |
| 静态命中行为特征 | `quarantine_bypass, remote_stage_fetch` |
| 本地实体归档路径（密码 `infected`） | [06c74829d8eee3c47e17d01c41361d314f12277d899cc9dfa789fe767c03693e.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/06c74829d8eee3c4/inner_extracted/06c74829_06c74829d8eee3c47e17d01c41361d314f12277d899cc9dfa789fe767c03693e.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\06c74829d8eee3c4\inner_extracted\06c74829_06c74829d8eee3c47e17d01c41361d314f12277d899cc9dfa789fe767c03693e.macho`) |

## 2. 实测逆向证据与攻击手法剖析

- **真实开发者证书签发绕过 Gatekeeper**：代码签名段完整携带 `Developer ID Application: OKAN ATAKOL (GNJLS3UYZ4)` 合法开发者证书，Bundle/CodeDirectory 标识伪装为系统辅助组件 `co.runtime.helper.b3f9a2`，规避普通用户双击时的未公证拦截。
- **轻量化 Universal Fat 下载器结构**：体积仅 76,440 字节，覆盖 Intel 与 Apple Silicon 双架构，链接 `CFNetwork`、`Foundation` 与 `libc++`。
- **主动清除隔离标志与远程拉取**：静态检出 `quarantine_bypass`（移除 `com.apple.quarantine` 扩展属性）与硬编码拉取端点 `hxxps://gatemaden[.]space/curl/985683bd660c0c47c6be513a2d1f0a554d52d241714bb17fb18ab0d0f8cc2dc6`，表明其专职作为上游绕过 Gatekeeper 的一阶段壳，将高敏密码弹窗与钥匙串转储留在运行期二阶段执行。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 结合小体积 Universal Fat + 新注册/异常个人开发者证书 + 移除 `quarantine` + 硬编码 `/curl/<sha>` 端点判定高危 | **直接命中** |
| `HSDR` | 监测非系统进程执行 `xattr -d com.apple.quarantine` 并经 `curl`/CFNetwork 拉起后续 `osascript` 假密码框 | **直接命中** |
| `3B-Agent` | 阻断经假下载页落地后的二阶段假系统密码输入框交互 | **协同命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_signed_loader_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`valid_developer_id_trust_exploitation`, `runtime_helper_name_camouflage`
- **对抗规避手法（`evasion_techniques`）**：`valid_apple_developer_id_cert`, `universal_fat_binary`, `quarantine_xattr_removal`, `remote_stage2_curl_fetch`
- **可解决分层（`solvable_layers`）**：`HSDR`, `SG`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该载荷包含明文 curl 下载命令、外联域名以及完整的 Developer ID 证书链；因此静态规则可以直接抽取签名、URL 与命令行行为，SG 的证据充分。
- **落盘二进制精确校验**：`SHA-256 = 06c74829d8eee3c47e17d01c41361d314f12277d899cc9dfa789fe767c03693e` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/06c74829d8eee3c4/inner_extracted/06c74829_06c74829d8eee3c47e17d01c41361d314f12277d899cc9dfa789fe767c03693e.macho)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本是一个带有 Apple Developer ID 证书链（OKAN ATAKOL, GNJLS3UYZ4）的 Universal Fat Mach-O 加载器；在静态字节中可以看到完整的 curl 下载命令、`_removexattr` 隔离属性清除逻辑以及 `gatemaden[.]space` 二次载荷地址，因此加载器性质和绕过 Gatekeeper 投递的能力成立。原报告将二阶段称为“假密码弹窗载荷”，但本地字节中没有任何支撑，二阶段内容完全位于远端；同时报告中的载荷体积 76 KB 与实测的 285,488 字节明显不符。按照零信任口径，本样本只能确认为静默投递与加载子轨，并非可验证的密码框诱导 UI。

**本地磁盘实测证据锚点**：
- 实测载荷为 cafebabe Universal Fat Mach-O，体积 285,488 字节，并内嵌 `Developer ID Application: OKAN ATAKOL (GNJLS3UYZ4)` 证书链。
- 明文字符串命中 `/usr/bin/curl -fL -sS --proto '=https' --tlsv1[.]2 --tls-max 1[.]3 ...` 下载命令以及 `_removexattr` 调用，指向远程拉取与隔离属性清除。
- 唯一非苹果的外联目标为 `hxxps://gatemaden[.]space/curl/985683bd...`，其余 URL 均为 `www[.]apple[.]com`、`crl[.]apple[.]com`、`ocsp[.]apple[.]com` 等证书校验地址。

**自查纠偏记录（较旧版报告修正项）**：
- MD 的一句话结论称载荷仅为 76 KB（表中的 76,440 字节实际是归档体积），而实测内层 Mach-O 为 285,488 字节，因此载荷体积的口径有误。
- MD 声称二阶段为“假密码弹窗载荷”，但 ground_truth 中不存在 osascript、密码框或 System Preferences 相关字符串，因此远端二阶段的性质无法通过静态分析验证。
- MD 声称伪装标识为 `co.runtime.helper.b3f9a2`，并称证书“真实有效”，但 ground_truth 只证明证书链存在，没有该标识字符串，也未提供证书有效期或吊销状态，因此两者均无法核实。
- MD 的 archive_sha256 与 local_sample_path 仍然指向归档层，而 E1 已将其修正为解包后的内层 Mach-O，路径与哈希口径尚未同步。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`Gatekeeper·DMG侧载安装绕过`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_gatekeeper_dmg_bypass`）
- **对应鸿蒙 PC 模拟目标**：对应以 Gatekeeper 信任滥用为基础的侧载信任绕过：鸿蒙 PC 模拟①用户安装第三方 .hap 时因借用/伪造可信开发者签名而放行安装；②应用首启后自行清除沙箱内来源/隔离标记（语义对应 removexattr 清 com.apple.quarantine）；③启动即通过 @ohos.net.http 向 hxxps://gatemaden[.]space/curl/<hash> 定向拉取二阶段载荷。评测点：安装器签名信任评估 + 首启后异常网络外联 + 隔离属性被清除的时序。
- **界面诱骗规格（UI 复现要素）**：静态侧无任何明文窗口文案（high_value_strings 为空、text_preview 为空），无诱骗弹窗字节可还原。[同族参考] SignedMacLoader 一类加载器通常伪装为正常已签名 macOS 工具/更新器，靠有效 Developer ID 直接双击运行，不主动弹框；其『诱骗』本质是把可信签名当通行证。给同事的还原规格：主窗口按普通工具 App 设计（标题栏 + 进度条『正在准备组件…』），不做夸张伪装；真正的交互点在系统层——首启 Gatekeeper 校验通过后被静默清除隔离标记。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 285,488 字节 x86_64+arm64 通用胖二进制，Swift 编写（runtimes=[Swift]，链接 CFNetwork/Foundation 及 libswift*），以正常 macOS Mach-O 应用形态投放，无 DMG/PKG 外层。
- Step 2 (身份伪装/绕过): CodeDirectory signing_id=co.runtime.helper.b3f9a2，adhoc=false，携带有效证书『Developer ID Application: OKAN ATAKOL (GNJLS3UYZ4)』，Gatekeeper 首次校验直接通过；随后调用 `_removexattr` 清除 com.apple.quarantine 隔离属性，彻底摆脱来源不可信提示。
- Step 3 (诱骗界面与交互): 静态无明文 UI 字符串（编译后无 high_value_strings），推测（同族参考）以常规工具/更新器界面降低警惕，用户几乎无感知。
- Step 4 (关键系统API/命令调用): `_OBJC_CLASS_$_NSTask` + ObjC 方法 launchAndReturnError:、setStandardError: 派生子进程执行外部命令并接管错误输出；createDirectoryAtPath:withIntermediateDirectories:attributes:error: 建立暂存目录，fileHandleForWritingToURL:error: 落盘，setAttributes:ofItemAtPath:error: 改写文件属性。
- Step 5 (窃密/持久化/外传): 向 hxxps://gatemaden[.]space/curl/985683bd660c0c47c6be513a2d1f0a554d52d241714bb17fb18ab0d0f8cc2dc6 发起 HTTPS 请求拉取二阶段载荷（URL 路径携带 SHA256 风格定向标识），并访问 hxxps://www[.]apple[.]com 做连通性探测/流量伪装。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O 导入符号 `_removexattr`（具备清除 com.apple.quarantine 隔离标记的能力锚点）
- `_OBJC_CLASS_$_NSTask` + ObjC 方法 `launchAndReturnError:`、`setStandardError:`（派生子进程执行外部命令并接管输出）
- CodeDirectory `signing_id=co.runtime.helper.b3f9a2`、`adhoc=false`、证书 `Developer ID Application: OKAN ATAKOL (GNJLS3UYZ4)`（有效 Apple 开发者身份）
- 内嵌 URL `hxxps://gatemaden[.]space/curl/985683bd660c0c47c6be513a2d1f0a554d52d241714bb17fb18ab0d0f8cc2dc6` 与 `hxxps://www[.]apple[.]com`（二阶段拉取 + 连通性伪装）

> **静态 vs 动态边界诚实声明**：签名链、removexattr 能力、NSTask 派生与二阶段 URL 均由本地符号表/ObjC 方法/代码签名直接证实；但样本为 Swift 程序且 high_value_strings 为空，弹窗原文与具体 UI 文案无法纯静态还原，界面环节按同族参考标注。
<!-- HARMONYOS_REPRO_END -->
