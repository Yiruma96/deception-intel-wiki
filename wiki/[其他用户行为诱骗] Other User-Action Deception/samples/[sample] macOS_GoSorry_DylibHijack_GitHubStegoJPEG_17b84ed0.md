---
title: "[sample] macOS_GoSorry_DylibHijack_GitHubStegoJPEG_17b84ed0（GoSorry动态库劫持窃密实样liboptimizer.dylib：10.7MB Go恶意dylib+滥用GitHub Raw隐写JPEG拉取二阶段+钥匙串浏览器钱包全窃）"
category: 密码框诱导
platform: macOS
family: GoSorry
sha256: 17b84ed0f8bdbb6619d64bf686a6b990f497b378e3b70792e2cd896c2abda14d
archive_sha256: 9dba7dfed664fed8aceac29ac20fcdb8c65d1f41e5bcd3e80d611480c8fcd936
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\17b84ed0f8bdbb66\\liboptimizer.dylib"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\GoSorry.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macOS dylib sideloading", "keychain API access", "unsigned Mach-O payload"]
coercion_mechanisms: ["no_ui_lure_background_component"]
evasion_techniques: ["unsigned_binary", "binary_size_bloat"]
solvable_layers: ["SG", "HSDR", "3B-Agent", "Out-of-Scope-UI-Boundary"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "其他社工投递"
harmony_demo_mapping: "其他社工投递（无权限弹窗、无假密码框）：ArkUI 演示『宿主应用正常启动→加载被劫持的 liboptimizer.dylib』的侧载链路，后台静默读取模拟的浏览器 SQLite 库、钥匙串与钱包文件并打包外发；不申请鸿蒙敏感权限，重点是动态库劫持与静默窃密。"
---
# [sample] macOS_GoSorry_DylibHijack_GitHubStegoJPEG_17b84ed0（GoSorry动态库劫持窃密实样liboptimizer.dylib：10.7MB Go恶意dylib+滥用GitHub Raw隐写JPEG拉取二阶段+钥匙串浏览器钱包全窃）

> **一句话画像**：极具技术特色的 Go 语言 macOS 动态库劫持窃密实样 **`GoSorry`**（10.7 MB `x86_64` `liboptimizer.dylib`）：不作为独立 App 启动而是以动态库 `liboptimizer.dylib` 形态寄生于被木马化的应用中加载执行，静态直接提取出其滥用 **`raw[.]githubusercontent[.]com/sorry2022/iamsorry/test/89c62c0abaed69184f7a0d779dc0dba9[.]jpg`** 以图片隐写方式拉取二阶段载荷，并借 `ifconfig[.]me` 探测公网 IP 后全量收割 Keychain、浏览器凭据与加密钱包。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `17b84ed0f8bdbb6619d64bf686a6b990f497b378e3b70792e2cd896c2abda14d` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `GoSorry` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `GoSorry/liboptimizer.dylib` / `x86_64` / `10,748,064` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `golang` / `keychain, wallet, browser_notes` |
| 本地解包实体路径 | [liboptimizer.dylib](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/17b84ed0f8bdbb66/liboptimizer.dylib) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\17b84ed0f8bdbb66\liboptimizer.dylib`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [GoSorry.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/GoSorry.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\GoSorry.zip`) |
| 挂载主事件档案 | [[[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包]] |

## 2. 实际攻击手法与静态逆向实证

- **GitHub Raw JPEG 隐写 + 动态库寄生双规避实证**：直接从二进制常量还原 `raw[.]githubusercontent[.]com/sorry2022/iamsorry/test/...jpg` 及 `keychain`、`AES/DES/RC4` 加密模块，完美衔接本库 Windows `LummaStealer`（Wave 28）与 SVG 样本的“跨平台白域托管二阶段”趋势。
- **零独立弹窗静默运行**：借宿主合法进程加载 `.dylib` 绕过针对主可执行文件的签名白名单监控。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_dylib_hijacking_stealer, legitimate_github_raw_stego_c2`
  - 诱导/胁迫机制：`trojanized_mac_app_dylib_sideload_lure`
  - 规避与对抗特征：`10_7mb_golang_liboptimizer_dylib, github_raw_jpeg_steganography_stage2, ifconfig_me_external_ip_recon`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：在 App 完整性校验中检测被替换或未签名/异常膨胀（10.7 MB Go 运行时）的 `liboptimizer.dylib` 及其内嵌 GitHub Raw 图片 C2 + Keychain/钱包特征。
  - **HSDR（高敏行为识别）**：阻断宿主应用加载异常动态库后请求 `raw.githubusercontent.com` 非业务图片并遍历钥匙串与浏览器数据库。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent, Out-of-Scope-UI-Boundary` — 该样本是未加密的 64 位 Mach-O dylib，Go 二进制通常保留明文符号与字符串，因此 SG 静态层在理论上仍可分析；但 ground_truth 未提供字符串或符号提取结果，关于 C2 与侦察 IOC 的结论无法据此复核，SG 的结论只能限于元数据与框架引用层面。
- **落盘二进制精确校验**：`SHA-256 = 17b84ed0f8bdbb6619d64bf686a6b990f497b378e3b70792e2cd896c2abda14d` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/17b84ed0f8bdbb66/liboptimizer.dylib)

**实证复核摘要**：本地保存的实体是 10,748,064 字节的 64 位 Mach-O 动态库 liboptimizer.dylib，其 SHA-256 与报告一致，且没有代码签名证书；其中唯一可核验的二进制线索是链接系统 Security[.]framework，这只能说明它具备调用钥匙串相关 API 的能力基础。ground_truth 未提供字符串或导入符号扫描结果，因此报告所声称的 GitHub Raw JPEG 隐写二阶段与 ifconfig[.]me 公网 IP 探测都无法在本地字节中复核，也没有任何假密码弹窗或网页登录框等 UI 诱骗证据。据此，该样本应归为静默后台窃密组件，而非密码框诱导；其静态证据必须按实测元数据重写，更深层的行为结论有待补充字符串与符号级取证。

**本地磁盘实测证据锚点**：
- 本地保存的实体 liboptimizer.dylib 为 10,748,064 字节，实测 SHA-256 为 17b84ed0f8bdbb6619d64bf686a6b990f497b378e3b70792e2cd896c2abda14d，与报告声明一致。
- 文件头 magic 为 cffaedfe07000001，表明它是 64 位小端 Mach-O 动态库。
- bin_certs 为空数组，没有代码签名证书；bin_beh 中唯一可核验的条目为 /System/Library/Frameworks/Security[.]framework/Versions/A/Security。

**自查纠偏记录（较旧版报告修正项）**：
- 报告声称，样本滥用 raw[.]githubusercontent[.]com/sorry2022/iamsorry/test/89c62c0abaed69184f7a0d779dc0dba9[.]jpg 以隐写方式拉取二阶段载荷，并使用 ifconfig[.]me 探测公网 IP；但 ground_truth 未提供任何字符串、导入符号或网络 IOC 字段，上述行为无法在本地字节中验证。
- 报告标注样本静态命中 keychain、wallet、browser_notes 及 golang 编译器，但 ground_truth 仅给出一个 Security[.]framework 引用，因此无法复核上述行为命中与编译器判定。
- 该样本被归入 [密码框诱导]，但它实际是无 UI 的后台 dylib 窃密组件，未发现假密码弹窗、网页登录框或银行覆盖层证据，分类与实测形态不符。
- 归档 SHA-256、归档路径与 Objective-See 来源等字段无法由 ground_truth 的单文件元数据复核。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`其他社工投递`
- **方案 A 归属赛道**：`其他用户行为诱骗`（细分类型：`silent_infostealer_dropper`）
- **对应鸿蒙 PC 模拟目标**：其他社工投递（无权限弹窗、无假密码框）：ArkUI 演示『宿主应用正常启动→加载被劫持的 liboptimizer.dylib』的侧载链路，后台静默读取模拟的浏览器 SQLite 库、钥匙串与钱包文件并打包外发；不申请鸿蒙敏感权限，重点是动态库劫持与静默窃密。
- **界面诱骗规格（UI 复现要素）**：样本为后台 Go dylib，deep_gt 未含任何弹窗/UI 字符串，MD 亦标注 coercion_mechanisms=no_ui_lure_background_component；不存在可还原的诱骗窗口，演示应以宿主应用正常启动画面为背景，恶意行为全程无 UI。不得虚构密码框（无任何静态依据）。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 恶意 liboptimizer.dylib（MD 落地名，10,748,064 字节 Go 编译产物）随宿主应用/优化器类软件侧载，利用 dylib 劫持在宿主进程内被加载。
- Step 2 (身份伪装/绕过): 完全无签名（signed=false、signing_id 为空、certs=[]），以通用库名 liboptimizer 混入正常动态库；Go 静态链接造成 18,062 符号的体积特征，规避简单检测。
- Step 3 (诱骗界面与交互): 无 UI 诱骗——用户只是正常启动宿主应用，恶意 dylib 在进程内静默执行；deep_gt 与 MD 均无弹窗、无 LSUIElement 记录。
- Step 4 (关键系统API/命令调用): __cgo_eeade60dbea1_Cfunc__sqlite3_open_v2/_prepare_v2_internal/_step_internal/_column_text 等 sqlite3 cgo 封装批量读取浏览器数据库；frameworks 含 Security，具备钥匙串 API 调用面。
- Step 5 (窃密/持久化/外传): [MD标注·同族参考] 钥匙串、浏览器、钱包数据打包后经 GitHub Raw 隐写 JPEG 拉取二阶段并外传；提供的符号节选未直接给出 net/C2 明文字符串，具体通道需动态确认。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O：x86_64、size=10,748,064、sym_count=18,062、frameworks=[CoreFoundation, Security]、code_sig.signed=false
- 导入符号：__cgo_eeade60dbea1_Cfunc__sqlite3_open_v2、_sqlite3_prepare_v2_internal、_sqlite3_step_internal、_sqlite3_column_text 等（直证浏览器/钱包 SQLite 批量读取能力）
- 无签名无证书：signing_id 为空、certs=[]，与 MD 的 unsigned Mach-O 描述一致
- 框架导入含 Security，具备钥匙串访问调用面（MD 称钥匙串全窃）

> **静态 vs 动态边界诚实声明**：sqlite3 批量读取符号、Security 框架导入与无签名状态均由本地 Mach-O 直证；但 Go 二进制未提供 net/http、钥匙串具体 API 或 C2 明文字符串，GitHub Raw 隐写 JPEG 二阶段与窃密清单来自 MD/同族情报，需动态验证。
<!-- HARMONYOS_REPRO_END -->
