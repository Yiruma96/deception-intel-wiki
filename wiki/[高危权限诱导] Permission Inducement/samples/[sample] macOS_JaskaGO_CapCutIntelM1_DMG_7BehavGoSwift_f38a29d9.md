---
title: "[sample] macOS_JaskaGO_CapCutIntelM1_DMG_7BehavGoSwift_f38a29d9（JaskaGO假CapCut双架构DMG安装器：Go+Swift混合窃密+全中osascript/Keychain/钱包/Launchd/去隔离/提权7大行为）"
category: 高危权限诱导
platform: macOS
family: JaskaGO
sha256: f38a29d96eee9655b537fee8663d78b0c410521e1b88885650a695aad89dbe3f
archive_sha256: ba72cdf849fbcf7cbf2c1e37c946922e8c285c62732ff4caddda7470a88e52f1
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f38a29d96eee9655\\Capcut_Installer_Intel_M1.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\JaskaGO.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["fake_capcut_installer_distribution", "macos_keychain_wallet_harvesting", "unsigned_go_macho_payload"]
coercion_mechanisms: ["fake_capcut_video_editor_install_lure"]
evasion_techniques: ["unsigned_dmg_no_notarization", "brand_name_masquerade"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_a11y_domino_antirevoke
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为4·设备控制级联自授权/防撤权"
harmony_demo_mapping: "黑4：模拟安装后写入 LaunchAgents/LaunchDaemons 守护常驻（防撤权）+ 管理员提权弹窗；鸿蒙 PC 侧用自启动/系统服务常驻 + 诱导授权等价复现，辅以品牌冒充安装器（CapCut）与 Keychain 类敏感凭据读取"
---
# [sample] macOS_JaskaGO_CapCutIntelM1_DMG_7BehavGoSwift_f38a29d9（JaskaGO假CapCut双架构DMG安装器：Go+Swift混合窃密+全中osascript/Keychain/钱包/Launchd/去隔离/提权7大行为）

> **一句话画像**：典型跨平台 Go+Swift 窃密实样 **`JaskaGO`**（12.0 MB 磁盘映像 `Capcut_Installer_Intel_M1.dmg`）：精准蹭热门剪辑软件 **CapCut（剪映国际版）** 热度并冠以 `Intel_M1` 双架构名义诱导搜索下载，静态单文件**一次性命中全部 7 项高危 macOS 窃密行为**（`osascript` 假弹窗、`keychain`、`wallet`、`launchd` `RunAtLoad`、`quarantine_strip`、`browser_notes` 与 `admin_privesc`），镜像内清晰暴露 Go JSON 外传结构 `Keychain json:"keychain" BasePath Profiles`。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `f38a29d96eee9655b537fee8663d78b0c410521e1b88885650a695aad89dbe3f` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `JaskaGO` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `JaskaGO/Capcut_Installer_Intel_M1.dmg` / `DMG` / `12,031,776` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `golang, swift` / `osascript, keychain, wallet, launchd, quarantine_strip, browser_notes, admin_privesc` |
| 本地解包实体路径 | [Capcut_Installer_Intel_M1.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f38a29d96eee9655/Capcut_Installer_Intel_M1.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f38a29d96eee9655\Capcut_Installer_Intel_M1.dmg`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [JaskaGO.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/JaskaGO.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\JaskaGO.zip`) |
| 挂载主事件档案 | [[[事件] JaskaGO跨平台Go窃密木马伪装Mac常用软件附带绕过Gatekeeper操作指引并调sudo窃取钥匙串与钱包案]] |

## 2. 实际攻击手法与静态逆向实证

- **7/7 全行为命中实证**：在未挂载执行的前提下，静态直接检出 `Keychain json:"keychain"`、`BasePath`、`Profiles`、`KeychainsRunAtLoad` 等完整 Go 结构体符号与 `osascript`、隔离属性剥离、提权等全链条原语。
- **高频视频剪辑工具搜索投毒场景**：以 `Capcut_Installer_Intel_M1.dmg` 诱导普通创作者与办公人员绕过 Gatekeeper 右键打开，代表 2024–2026 年 macOS 假软件 DMG 窃密最典型的社会工程入口。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_software_dmg_installer, macos_osascript_pwd_and_sudo_privesc`
  - 诱导/胁迫机制：`fake_capcut_intel_m1_installer_gatekeeper_bypass_lure`
  - 规避与对抗特征：`golang_plus_swift_hybrid_12mb_dmg, quarantine_xattr_strip_and_launchagents_runatload`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：针对未由字节跳动官方签名的 `Capcut_Installer*.dmg` 且内含 Go 结构体 `Keychain/Profiles` + `osascript` + `RunAtLoad` 静态秒级定性。
  - **HSDR（高敏行为识别）**：阻断挂载 DMG 内无签名安装器执行 `xattr` 剥离、`sudo` 提权弹窗及批量读取 Keychain 与浏览器配置文件。
  - **page-tagger / 3B-Agent**：识别假冒 CapCut 安装引导页的“右键打开/终端运行”绕过话术及随后弹出的伪系统密码框。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — payload 内存在明文钱包/钥匙串符号（GetWallets、processWallet、grinch Wallet、json:"keychain"）以及假 CapCut 的 plist 标识，SG 静态层可据此命中。
- **落盘二进制精确校验**：`SHA-256 = f38a29d96eee9655b537fee8663d78b0c410521e1b88885650a695aad89dbe3f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f38a29d96eee9655/Capcut_Installer_Intel_M1.dmg)

**实证复核摘要**：DMG 解包成功（解压体积 12,023,296 字节），内含单个无签名 Mach-O，plist 标识为 `com.Capcut Studio`/`Capcut Studio` 1.0.0；字符串层同时出现 Go 工具链痕迹（`ZgotmplZ`、x/net/html 实体表、protobuf Go 文档链接）与钱包/钥匙串符号（`GetWallets`、`processWallet`、`*grinch[.]Wallet`、`json:"keychain"`、hxxps://www[.]web3api[.]com），支持“假 CapCut 安装器 + JaskaGO Go 窃密”的定位。但 MD 所称 Swift 混合、Intel/M1 双架构以及 quarantine_strip、admin_privesc、browser_notes 三项行为在 ground_truth 中没有对应字符串，所谓 7 项行为“全中”属于证据外推。应保留 Go 窃密与假安装器结论，删去未验证行为，并交由动态分析补充证据。

**本地磁盘实测证据锚点**：
- DMG 解包状态 ok：解压体积 12,023,296 字节，内含 `macho_count=1` 与 plist（CFBundleIdentifier `com.Capcut Studio`、CFBundleName `Capcut Studio`、版本 1.0.0、最低系统 10.13.0），certs 为空。
- 字符串层含 Go 工具链指纹：`ZgotmplZ`、x/net/html 实体表（`DDotrahd;`、`DotEqual;`、`Integral;` 等）及 hxxps://protobuf[.]dev/reference/go/faq 链接。
- 窃密符号命中：`GetWallets`、`getWalletData`、`processWallet`、`*grinch[.]Wallet`、`json:"wallets"`、`json:"keychain"`、`Keychain`，以及 hxxps://www[.]web3api[.]com 与 `osascript` 字符串。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称 `Go+Swift 混合`，ground_truth 只显示 Go 工具链特征（`ZgotmplZ`、x/net/html 实体表、Go protobuf FAQ 链接），未提取到 Swift 符号或 Swift 运行时字符串。
- MD 称 7 项行为“全中”，但 ground_truth 只支撑 `keychain`、`wallet`、`osascript` 字符串以及含 `RunAtLoad` 字样的拼接串；`quarantine_strip`、`admin_privesc`、`browser_notes` 在 bin_beh 中没有对应项。
- MD 标题称 `Intel/M1` 双架构，ground_truth 只记录 `macho_count=1`，未给出架构切片数；plist 版本为 1.0.0、标识 `com.Capcut Studio`，与官方 CapCut 命名差异明显，但双架构无法证实。
- MD 将 page-tagger 列为可解层，ground_truth 未见任何网页/HTML 产物，该层适用性缺少依据；此外，`osascript` 字符串的用途（假密码框或提权）在拼接串中无法判定。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为4·设备控制级联自授权/防撤权`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_a11y_domino_antirevoke`）
- **对应鸿蒙 PC 模拟目标**：黑4：模拟安装后写入 LaunchAgents/LaunchDaemons 守护常驻（防撤权）+ 管理员提权弹窗；鸿蒙 PC 侧用自启动/系统服务常驻 + 诱导授权等价复现，辅以品牌冒充安装器（CapCut）与 Keychain 类敏感凭据读取
- **界面诱骗规格（UI 复现要素）**：载体：假 CapCut（剪映）安装 DMG（bundle_name='Capcut Studio'、bundle_id='com.Capcut Studio'、has_bg_image=true、未签名）。[实测字节] 应用名/包名/可执行名冒充 CapCut；[同族参考] 运行后以 osascript 请求管理员密码（提权安装守护进程），逐字文案无法从静态 Go 字符串还原

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 用户从广告/下载站获得 'Capcut_Installer_Intel_M1.dmg'（[实测字节] DMG 背景图 + 'Capcut Studio' app），双击挂载运行
- Step 2 (身份伪装/绕过): 完全未签名未公证（code_sig.signed=false），依靠品牌名冒充（bundle id 'com.Capcut Studio'），诱导用户右键『仍要打开』绕过 Gatekeeper
- Step 3 (诱骗界面与交互): 仿 CapCut 安装器界面（DMG 背景图），[同族参考] 运行后 osascript 弹窗要求管理员密码/更新以继续安装
- Step 4 (关键系统API/命令调用): [实测字节] dmg_strings 含 'osascript'、'launchctl'、'Library/LaunchAgents/'、'Library/LaunchDaemons/'；Go 二进制（sym_count=19398，grpc/balancer 运行时字符串）执行 shell 注册持久化守护
- Step 5 (窃密/持久化/外传): [实测字节] 'login[.]keychain-db' 字符串指向 Keychain 访问；[同族参考] 窃取 Keychain、浏览器 cookie、加密钱包并回传，LaunchAgents/Daemons 防撤权持久化

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- DMG Info.plist：bundle_id='com.Capcut Studio'、bundle_name='Capcut Studio'、executable='Capcut Studio'、LSUIElement=false、has_bg_image=true
- dmg_strings：'osascript'、'launchctl'、'Library/LaunchAgents/'、'Library/LaunchDaemons/'、'login[.]keychain-db'
- inner Mach-O：x86_64、sym_count=19398（Go runtime/grpc 字符串）、frameworks=[CoreFoundation, Security]、code_sig.signed=false
- pt_dossier（archive_name_match，OS-073）：mapped_behaviors='行为4·设备控制级联/防撤权'

> **静态 vs 动态边界诚实声明**：DMG 结构、plist 品牌冒充、未签名状态与 launchd/osascript/keychain 基础字符串均为 deep_gt 静态实证；Go 二进制模块化编译导致弹窗逐字文案与具体窃取/外传端点无法静态直出，密码提示与钱包/浏览器窃取细节按 JaskaGO 同族档案（archive_name_match）补充为[同族参考]
<!-- HARMONYOS_REPRO_END -->
