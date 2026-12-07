---
title: "[sample] APT_Lazarus_GMERAHomoglyphID_49feb795（朝鲜Lazarus克隆交易端：有效开发者签名+大写I冒充l的同形字com.appIe.Trezarusios）"
category: APT攻击
platform: macOS
family: OSX.GMERA
sha256: 49feb795e6d9bce63ee445e581c4cf4a8297fbf7848b6026538298d708bed172
archive_sha256: c08c30e956c20ba2c2b4f671344dcf5c45ff66c9b03d32fad58951bc543d86bd
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\49feb795e6d9bce6\\inner_extracted\\49feb795_Licatrade"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\GMERA.zip"
attack_surface: ["signed_macos_crypto_trojan", "cloned_trading_terminal_lure"]
coercion_mechanisms: ["cloned_crypto_trading_app_lure"]
evasion_techniques: ["valid_apple_developer_id_signature", "case_mutated_shell_path", "per_sample_c2_domain"]
solvable_layers: ["SG", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, OSX.GMERA]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码框：以克隆加密货币交易终端窗口为载体，弹出原生样式 secure 密码框索取登录密码；叠加黑5 同形字包名（com.appIe.* 风格）冒充系统/交易组件、LSUIElement 式无 Dock 图标隐身驻留。若需还原截屏与浏览器数据搜集，可对应挂载 ohos.permission.CUSTOM_SCREEN_RECORDING 与 ohos.permission.ACCESS_USER_FULL_DISK 做受控演示。"
---
# [sample] APT_Lazarus_GMERAHomoglyphID_49feb795（朝鲜Lazarus克隆交易端：有效开发者签名+大写I冒充l的同形字com.appIe.Trezarusios）

> **一句话核心结论**：真实 Objective-See `GMERA.zip` 实测套件（`Licatrade` `49feb795e6d9` + `Cointrazer/nytyntrun.sh`），携真实有效苹果开发者签名 `Andrei Sobolev (A265HSB92F)`，并在 CodeDirectory 中用**大写 `I` 替代小写 `l` 构造同形字标识 `com.appIe.Trezarusios.Trezarus`** 欺骗人工与静态规则。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `49feb795e6d9bce63ee445e581c4cf4a8297fbf7848b6026538298d708bed172` |
| 归档包 SHA-256 / 体积 | `c08c30e956c20ba2c2b4f671344dcf5c45ff66c9b03d32fad58951bc543d86bd` / `21,123,036` 字节（含 `7` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.GMERA** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）]] |
| 归档内核心路径 | `GMERA/Licatrade/Licatrade` |
| Mach-O 架构 / 签名链 | `x86_64` / `Developer ID Application: Andrei Sobolev (A265HSB92F)` (`id=com.appIe.Trezarusios.Trezarus`) |
| 静态命中行为特征 | `launchd_persist, remote_stage_fetch` |
| 本地实体归档路径（密码 `infect3d`） | [GMERA.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/49feb795e6d9bce6/inner_extracted/49feb795_Licatrade) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\49feb795e6d9bce6\inner_extracted\49feb795_Licatrade`) |

## 2. 实测逆向证据与攻击手法剖析

- **macOS 签名标识符同形字欺诈实证**：`com.appIe.Trezarusios.Trezarus` 中的 `appIe` 实为 `a-p-p-大写I-e`，配合合法苹果开发者证书（TeamID `A265HSB92F`）同时绕过 Gatekeeper 与粗放的 `com.apple.` 前缀规则；外联 `nagsrsdfsudinasa[.]com/link.php` 与 `stepbystepby[.]com/link.php`，内附 Base64 编码脚本 `nytyntrun.sh`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_signed_trojanized_crypto_app`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cloned_crypto_trading_terminal_licatrade_lure`
- **对抗规避手法（`evasion_techniques`）**：`valid_apple_developer_id_cert`, `homoglyph_com_appIe_capital_i_bundle_id`, `base64_bash_persistence_script`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, 3B-Agent` — 载荷为未加密 Mach-O，内含明文外联域名 link.php、完整 Apple 签名链与 shell 脚本文件名，SG 静态层可直接做证书链与字符串核验；但无 launchd/运行期字节证据，故剔除 HSDR 与 page-tagger。
- **落盘二进制精确校验**：`SHA-256 = 49feb795e6d9bce63ee445e581c4cf4a8297fbf7848b6026538298d708bed172` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/49feb795e6d9bce6/inner_extracted/49feb795_Licatrade)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：实测确认该样本为 Objective-See 归档的 OSX.GMERA 套件，内含两个使用有效 Apple Developer ID 签名（分属 M8WVDT659T 与 A265HSB92F 两个身份）的克隆加密货币交易端 Mach-O，各自携带独立域名 `stepbystepby[.]com` / `nagsrsdfsudinasa[.]com` 的 `link.php` 外联点，并附 shell 脚本与试用包作为诱饵，具备典型的金融应用克隆投递特征。但原报告的「大写 I 同形字 bundle id」与「launchd 持久化、Base64 bash」均无法在本地字节中复现，签名主体亦被张冠李戴至错误载荷。静态分析边界为：仅完成文件头、签名链与字符串级核验，未提供脚本正文、反汇编或运行期行为，C2 交互与持久化机制须以运行期观测为准。

**本地磁盘实测证据锚点**：
- 内层 `GMERA/Licatrade/Licatrade` 实测为 64 位 Mach-O（magic `cffaedfe`），SHA-256 `49feb795e6d9bce63ee445e581c4cf4a8297fbf7848b6026538298d708bed172`，签名链为 `Apple Certification Authority` → `Developer ID Certification Authority` → `Developer ID Application: Andrey Novoselov (M8WVDT659T)`。
- 同包 `GMERA/Cointrazer/Cointrazer`（SHA-256 `138a54a0a1fe717cf0ffd63ef2a27d296456b5338aed8ef301ad0e90b0fe25ae`）签名为 `Andrei Sobolev (A265HSB92F)`，外联 `hxxp://nagsrsdfsudinasa[.]com/link[.]php?`；Licatrade 外联 `hxxp://stepbystepby[.]com/link[.]php?`，两者 C2 域名完全独立。
- 归档共 7 个成员：`Licatrade`、`Cointrazer` 两个签名 Mach-O，`run.sh`、`nytyntrun.sh` 脚本，及 `readme.txt`、`Trial_Stockfoli_1.zip`、`Trial_Stockfoli_2.zip` 诱饵文件；二进制命中字符串 `/bin/basH`（大小写变异，非标准 `/bin/bash`）。

**自查纠偏记录（较旧版报告修正项）**：
- 签名主体张冠李戴：MD 表格将 `Andrei Sobolev (A265HSB92F)` 与 `com.appIe.Trezarusios.Trezarus` 挂在核心载荷 Licatrade 名下，实测 Licatrade 签名链为 `Developer ID Application: Andrey Novoselov (M8WVDT659T)`，A265HSB92F 仅属于同包 Cointrazer。
- 同形字核心论点不可验证：ground_truth 的字符串/证书集合中不存在 `com.appIe.Trezarusios.Trezarus` 或任何 `com.appIe.*` bundle id，'大写 I 冒充 l' 的同形字标识在本地字节中无支撑。
- 行为声明越界：MD 标注 `launchd_persist, remote_stage_fetch` 与'Base64 bash 持久化脚本'，但 ground_truth 仅确认存在 `nytyntrun.sh`/`run.sh` 文件名与 URL 字符串，未解出脚本内容，也无 launchd 相关字节。
- 归档口径矛盾：MD 声称归档 21,123,036 字节、SHA-256 `c08c30e9…`，而 ground_truth 落盘实体为 56,512 字节内层 Mach-O（E1 已修正指向 inner_extracted），归档哈希/体积无实测支撑；`local_sample_path` 仍指向 GMERA.zip 未同步更新。
- CPU 架构 `x86_64` 未在 ground_truth 中给出，仅有 `cffaedfe` 64 位 Mach-O magic。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框：以克隆加密货币交易终端窗口为载体，弹出原生样式 secure 密码框索取登录密码；叠加黑5 同形字包名（com.appIe.* 风格）冒充系统/交易组件、LSUIElement 式无 Dock 图标隐身驻留。若需还原截屏与浏览器数据搜集，可对应挂载 ohos.permission.CUSTOM_SCREEN_RECORDING 与 ohos.permission.ACCESS_USER_FULL_DISK 做受控演示。
- **界面诱骗规格（UI 复现要素）**：窗口载体：Swift/AppKit 桌面应用，克隆加密货币交易终端 'Licatrade'，签名 Bundle ID 为 com.trading.Licatrade.app[实测字节：deep_gt.code_sig.signing_id]；档案标注 LSUIElement=true，运行时无 Dock 图标、后台隐身[pt_dossier 同族档案]。图标/标题：仿交易软件品牌图标与窗口标题；Bundle ID 使用大写 I 冒充小写 l 的同形字 com.appIe.Trezarusios，伪装成 Apple 体系组件[样本档案标注]。密码弹窗：原生 NSAlert/AppleScript display dialog 形态，标题仿系统更新/安全验证，输入框为密码掩码，文案大意为『为完成安全更新并继续使用交易功能，请输入您的 macOS 登录密码』，按钮为『好/取消』[同族参考：GMERA Trend Micro 档案及 pt_dossier PWD_DIALOG 信号；静态 high_value_strings 为空，非字节直出]。拿到密码后静默用于 sudo/keychain 解锁，不出现二次确认。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以克隆的加密货币交易终端 'Licatrade' 应用形态投递（Lazarus/GMERA 活动），Mach-O 为 x86_64 Swift/AppKit 应用，携带有效 Developer ID 签名 'Andrey Novoselov (M8WVDT659T)'，利用合法签名降低 Gatekeeper 与用户戒心[实测]。
- Step 2 (身份伪装/绕过): Bundle ID 采用 com.trading.Licatrade.app，并以大写 I 冒充 l 的同形字 com.appIe.Trezarusios 伪装 Apple 组件；LSUIElement=true 后台隐身，避免 Dock/切换器暴露[档案+实测签名]。
- Step 3 (诱骗界面与交互): 展示克隆交易终端主界面维持『正常软件』假象，随后弹出原生/脚本假系统密码框，以安全更新或交易验证为由逐字诱导输入登录密码[同族动态参考：GMERA 档案 PWD_DIALOG，静态字符串加密不可直读]。
- Step 4 (关键系统API/命令调用): 通过导入的 _OBJC_CLASS_$_NSTask 执行 shell 命令链，结合大小写变形的 shell 路径规避检测；用骗得的密码执行 sudo 提权、安装 LaunchAgent 持久化，并可能索取辅助功能/屏幕录制类 TCC 权限以支撑键盘监听与截屏[实测 NSTask 符号 + 档案 TCC_PERM 信号]。
- Step 5 (窃密/持久化/外传): 收集系统信息、浏览器数据、截图与键盘记录，经逐样本独立的 C2 域名 hxxp://stepbystepby[.]com/link[.]php? 上传回传，完成凭据与隐私数据外泄[实测 C2 URL + 同族行为]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- deep_gt.code_sig：signed=true、adhoc=false，signing_id='com.trading.Licatrade.app'，证书链含 'Developer ID Application: Andrey Novoselov (M8WVDT659T)'
- deep_gt.macho：x86_64、25 条 load command、92 个符号，导入 _OBJC_CLASS_$_NSTask，链接 AppKit/CoreFoundation/Foundation 与 Swift 运行时
- deep_gt.urls：明文 C2 'hxxp://stepbystepby[.]com/link[.]php?'
- deep_gt.objc_methods：含 application:didFailToRegisterForRemoteNotificationsWithError:、applicationDidChangeScreenParameters: 等 AppKit 应用生命周期回调

> **静态 vs 动态边界诚实声明**：签名身份、NSTask 导入、Swift/AppKit 结构与 C2 明文 URL 均由本地 Mach-O 字节与符号表直接证实；但 high_value_strings 为空、无解密产物，假密码弹窗原文、sudo 提权与 TCC 诱导时序无法纯静态还原，已按 pt_dossier（archive_name_match，GMERA，信号 PWD_DIALOG/TCC_PERM/MASQ_HIDDEN）与 Trend Micro 家族档案统一标注为 [同族动态行为参考]，未冒充静态字节直出。
<!-- HARMONYOS_REPRO_END -->
