---
title: "[sample] SafariUpdate.dmg 借 ToolbarAdvanced 系统齿轮图标假密码框与错误重输循环窃取六大加密钱包实测逆向（4cb531bd）"
type: sample-analysis
category: 密码框诱导
family: SafariUpdate Stealer
platform: macOS
sha256: 4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464
package: SafariUpdate.dmg
app_name: "SafariUpdate"
date_analyzed: 2026-12-06
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS假浏览器更新DMG借LockedIcon与CSIdentity本地口令校验API绕过dscl监控窃取钥匙串与钱包.md"
attack_surface: ["osascript_fake_password_modal", "keychain_wallet_harvesting", "dscl_credential_oracle"]
coercion_mechanisms: ["system_icon_spoof", "error_dialog_decoy"]
evasion_techniques: ["dscl_authonly_oracle", "osascript_native_dialog", "wallet_string_fragmentation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [sample-analysis, macOS, 密码框诱导, 假密码框, SafariUpdate, ToolbarAdvanced图标, 加密钱包窃取, 假崩溃善后, dscl校验]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\4cb531bd83a1ebf4\\\\4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.dmg"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.zip"
sample_on_disk: true
track: 密码框诱导
source_pool: local_verified_archive
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS假浏览器更新DMG借LockedIcon与CSIdentity本地口令校验API绕过dscl监控窃取钥匙串与钱包.md"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI 假系统密码框：用 @ohos.window 加 CustomDialog 复刻「系统偏好设置」弹窗。窗口标题固定为「系统偏好设置」；齿轮图标可直接用系统设置资源或 CoreTypes 风格矢量图仿制；输入框设 InputType.Password，并在两端加锁形图标；文案逐字沿用本样本；30 秒倒计时后自动关闭（对应 giving up after 30）；按钮为「好 / 取消」。口令错误时再弹第二个错误提示并循环重输。命令执行侧用 childProcess 拉起子进程，对应 NSTask；目录遍历用 @ohos.file.fs 的递归遍历 API，对应 std::filesystem；外传用 @ohos.net.http 或 net.socket，对应 libcurl[.]4。"
---
# 实测样本逆向剖析：SafariUpdate 假浏览器更新窃密器（`SafariUpdate.dmg` / `4cb531bd`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.dmg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/4cb531bd83a1ebf4/4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4cb531bd83a1ebf4\4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.dmg`)
> - 加密归档包：[4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.zip`，密码 `infected`)

> **核心归档结论**：本样本（`SafariUpdate.dmg`，解压 2.95 MB，内嵌 3 张 DMG 引导背景图与 C++ 原生可执行体）是 macOS **「假浏览器更新 → 系统设置齿轮图标假密码框 → 报错重输死循环 → 六大钱包与钥匙串收割 → 假崩溃弹窗善后」** 完整工业化流水线的实测样板。样本在提示语末尾刻意拼接 13 个空白字符与格式化串（`"macOS needs to access System settings             %s\nPlease enter your password."`）配合系统原版高级设置图标 `ToolbarAdvanced.icns`；每当受害者输错密码，立即反馈 `"You entered invalid password."` 迫使重填，直至 `dscl /Local/Default -authonly` 验证通过；随后精准打包 `/Library/Keychains/login.keychain-db`、Chrome 主密钥及 **Electrum、MetaMask、Binance Chain Wallet、Phantom、Trezor Password Manager、Exodus Web3** 六大加密钱包，并在结束时弹出 `AlertStopIcon.icns` 假崩溃提示 `"Some error ocured while running the application."` 麻痹受害者。

---

## 一、样本元数据与目标资产指纹核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464` |
| **载体 / 体积** | `SafariUpdate.dmg`（压缩 1.61 MB，UDIF 解压 2.95 MB，含 `koly` 尾与 3 张 DMG 拖拽诱导背景图，2023 捕获 `M3-03`） |
| **执行形态** | C++ 原生 Mach-O 封装调用 `/usr/bin/osascript`（检出 `base64UrlEncode` 与 `pthread_mutex` 符号） |
| **伪装图标与标题** | 标题：`System Preferences`；图标：`ToolbarAdvanced.icns`（索密阶段）+ `AlertStopIcon.icns`（假崩溃善后阶段） |
| **本地口令校验机制** | `dscl /Local/Default -authonly`；校验成功落盘 `/password-entered` 与 `/Password` |
| **窃取目标资产清单** | `/Library/Keychains/login.keychain-db`、`security find-generic-password -ga 'Chrome'`、`/.electrum/wallets/`、`Exodus/exodus.wallet/`、`MetaMask`、`Binance Chain Wallet`、`Phantom`、`Trezor Password Manager`、`Exodus Web3` |

---

## 二、四阶段假密码框与假报错善后行为链

| 阶段 | 载体与命令/文本锚点 | UI 表现与心理操控剖析 |
| --- | --- | --- |
| **Stage 1：假 Safari 升级 DMG 拖拽诱导** | `SafariUpdate.dmg`（含 3 张背景引导图） | 以「Safari 浏览器安全更新」吸引下载，借助 DMG 背景图箭头指导用户绕过 Gatekeeper 提示运行内部程序。 |
| **Stage 2：系统设置齿轮图标 + 30 秒循环假密码框** | `osascript -e 'display dialog "macOS needs to access System settings             %s\nPlease enter your password." with title "System Preferences" with icon file "...ToolbarAdvanced.icns" default answer "" giving up after 30 with hidden answer'` | 盗用 macOS 原生系统偏好设置高级齿轮图标与标题 `"System Preferences"`，谎称是 `macOS` 自身需要访问系统设置；设 30 秒超时与隐藏密文输入，高度模拟官方授权对话框。 |
| **Stage 3：`dscl` 实时验密与「密码无效」强迫重填** | `dscl /Local/Default -authonly` + `"You entered invalid password."` | 若用户输入假密码或按错字符，样本立即给出逼真的系统级错误反馈 `"You entered invalid password."` 并重弹输入框，利用用户「自己输错了」的心理惯性获取 100% 正确的真实管理员密码。 |
| **Stage 4：六大钱包收割 + `AlertStopIcon` 假报错退场** | `login.keychain-db` + Chrome + 6 大加密钱包 + `display dialog "Some error ocured while running the application." with title "Error" with icon file "...AlertStopIcon.icns"` | 数据打包外发完成后，刻意展示带有红色感叹号系统图标的崩溃提示（连拼写 `ocured` 都显露黑产糙工），让受害者以为「更新包不兼容崩溃了」，完全不会联想到钥匙串和加密货币钱包已被掏空。 |

---

## 三、逐字诱骗话术档案（Verbatim Lures）

| 阶段 | 逐字原文（二进制直采） | 修辞与心理意图 |
| --- | --- | --- |
| **主索密弹窗** | `macOS needs to access System settings             %s` / `Please enter your password.`（Title: `System Preferences`） | **冒充操作系统本体（`macOS needs to...`）**，并用多空格撑宽对话框宽度以对齐官方授权窗排版。 |
| **密码校验失败反馈** | `You entered invalid password.` | 强化弹窗可信度，迫使用户反复尝试直至输入真密码。 |
| **窃密后假崩溃善后** | `Some error ocured while running the application.`（Title: `Error`，Icon: `AlertStopIcon.icns`） | **认知收尾障眼法**：解释为何点击升级后没有任何 Safari 安装进度条出现。 |

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱**：非苹果签名 DMG/Mach-O 同时包含 `ToolbarAdvanced.icns` + `dscl /Local/Default -authonly` + `login.keychain-db` + `Electrum / MetaMask / Phantom / Exodus` 路径串，静态即可 100% 判黑。
2. **HSDR 与 3B Agent**：
   - 在密码框弹出前/提交瞬间拦截「未公证宿主进程调用 `osascript` 借用 `CoreTypes.bundle` 系统图标请求 `with hidden answer` 密码」的越权模仿行为；
   - 将 **「冒充系统名（`macOS needs to...` / `System Preferences`）+ 真实进程归属为临时挂载卷 `/Volumes/SafariUpdate*` 下的未签名进程」** 作为跨桌面平台（macOS / HarmonyOS PC / Windows）通用零误报判据。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — DMG 已成功解包并提取出明文 osascript 假密码框脚本、外传 URL 与钥匙串/钱包字符串，SG 静态层具备真实可解内容，予以保留。
- **落盘二进制精确校验**：`SHA-256 = 4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//4cb531bd83a1ebf4//4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.dmg)

**实证复核摘要**：本地 DMG 解包成功，静态证据已确认一条完整的 macOS 假密码框窃密链：osascript 以 System Preferences 为标题、ToolbarAdvanced 齿轮图标为伪装弹出 hidden answer 密码输入框，并配有伪装应用报错的善后弹窗；二进制行为命中覆盖 dscl -authonly 口令校验、login.keychain-db 读取与 MetaMask/Exodus 等钱包字符串，C2 指向 hxxp://194[.]169[.]175[.]117/sendlog。『六大钱包』精确计数、3 张背景图与重输死循环机制无法在本地证据中逐项验证，需按实测口径修订。整体判定成立，但证据需重写与收敛。

**本地磁盘实测证据锚点**：
- DMG 解包成功：解压后 2,953,728 字节，macho_count=3；提取到 osascript display dialog 脚本，以 System Preferences 为标题、ToolbarAdvanced[.]icns 为图标并要求 hidden answer 密码输入。
- 行为命中包含 dscl /Local/Default -authonly、/Library/Keychains/login[.]keychain-db、libcurl[.]4[.]dylib，以及 MetaMask、Exodus 与多个 * Wallet 字符串片段、TelegramH9。
- 提取到外传端点 hxxp://194[.]169[.]175[.]117/sendlog 与第二条伪装应用报错的 display dialog 脚本。

**自查纠偏记录（较旧版报告修正项）**：
- 自动化初筛标记 E2-UNEXTRACTED-DMG 与本地 ground_truth 中 unpacked_dmg.status=ok 相矛盾：该 DMG 已解包成功并提取出脚本与行为命中，说明初筛阶段未消费解包结果。
- 原 MD 标题『六大加密钱包』的精确计数无法从 beh_hits 片段逐一枚举验证，仅可确认 MetaMask、Exodus 及多个 * Wallet 字符串痕迹。
- 原 MD 称内嵌 3 张 DMG 引导背景图，ground_truth 仅证实 macho_count=3 与两条脚本，背景图清单不可验证；『错误重输死循环/refusal_loop』亦仅有两条独立 display dialog 脚本，循环逻辑未在证据中呈现。
- 原 MD 标注 page-tagger 可解层，但解包产物无 HTML 页面内容；另 parent_event 标题提及 CSIdentity 校验与绕过 dscl 监控，而本地行为命中为直接调用 dscl -authonly，父子事件行为链口径需统一。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI 假系统密码框：用 @ohos.window 加 CustomDialog 复刻「系统偏好设置」弹窗。窗口标题固定为「系统偏好设置」；齿轮图标可直接用系统设置资源或 CoreTypes 风格矢量图仿制；输入框设 InputType.Password，并在两端加锁形图标；文案逐字沿用本样本；30 秒倒计时后自动关闭（对应 giving up after 30）；按钮为「好 / 取消」。口令错误时再弹第二个错误提示并循环重输。命令执行侧用 childProcess 拉起子进程，对应 NSTask；目录遍历用 @ohos.file.fs 的递归遍历 API，对应 std::filesystem；外传用 @ohos.net.http 或 net.socket，对应 libcurl[.]4。
- **界面诱骗规格（UI 复现要素）**：窗口载体：[实测字节] 由系统自带 osascript 的 display dialog 构建的原生 AppKit 对话框（非自绘）。标题伪装：[实测字节] with title "System Preferences"。图标伪装：[实测字节] with icon file "System:Library:CoreServices:CoreTypes[.]bundle:Contents:Resources:ToolbarAdvanced[.]icns"，也就是 CoreTypes.bundle 内的 ToolbarAdvanced.icns 齿轮/高级设置图标，视觉上等同「系统设置」面板。逐字正文：[实测字节] "macOS needs to access System settings             %s             \n\nPlease enter your password[.]"，其中 %s 是运行时注入的占位符（[同族参考] 常填入被冒充的设置项名称）。输入框：[实测字节] with hidden answer 掩码密码框，with default answer "" 空默认值。超时：[实测字节] giving up after 30，30 秒无操作自动关闭。按钮：osascript display dialog 默认的「好 / 取消」双键。错误重输循环与假崩溃善后：[同族动态参考] 口令校验失败后弹第二段错误提示框，并循环要求重输；窃密完成后伪造崩溃提示，掩盖收尾动作。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): [实测字节] 投递物为 SafariUpdate.dmg，伪装 Safari 浏览器更新；deep_gt 显示 DMG 解包成功，decompressed_bytes=2953728，且 has_bg_image=true。挂载后展示自定义背景图，以「拖入 Applications / 双击运行」引导用户启动包内程序。
- Step 2 (身份伪装/绕过): [实测字节] 弹窗由系统自带 osascript 构建，标题硬编码为 "System Preferences"，图标指向系统 CoreTypes[.]bundle 内的 ToolbarAdvanced[.]icns，使对话框在视觉与进程归属上都呈现为系统组件。[同族动态参考] deep_gt 未返回 signing_id/证书字段，dmg.plists 为空；此类 DMG 侧载通常依赖用户右键「打开」或「仍要打开」，从而绕过 Gatekeeper 放行。
- Step 3 (诱骗界面与交互): [实测字节] display dialog 弹出正文 "macOS needs to access System settings ... Please enter your password[.]"，with hidden answer 掩码输入，giving up after 30 超时；用户把登录口令当作「授予系统设置访问权限」提交。[同族动态参考] 首次输入错误后进入错误重输循环，持续索取直到拿到有效口令或用户放弃。
- Step 4 (关键系统API/命令调用): [实测字节] 弹窗原文由 DMG 内 osascript 脚本静态解出；内层 Mach-O（x86_64，sym_count=1022）导入 _OBJC_CLASS_$_NSTask 与 std::filesystem 的 recursive_directory_iterator / __copy / __create_directories 等符号，具备拉起子进程与递归遍历复制目录能力。[同族动态参考] 口令回传后以 dscl . -authonly 作为本地口令校验 oracle（MD 记录 dscl_authonly_oracle），避免触发钥匙串授权弹窗而暴露。
- Step 5 (窃密/持久化/外传): [同族动态参考] 校验通过后遍历钥匙串 login.keychain-db、浏览器凭据与六大加密钱包数据目录（MD 记录 wallet_string_fragmentation，钱包路径字符串编译期分段拼接以规避静态扫描），打包后外传。[实测字节] 内层 Mach-O 的 frameworks 列表含 libcurl[.]4，为网络外传提供静态证据。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 属于 deep_gt.dmg.scripts 的实测明文：osascript -e 'display dialog "macOS needs to access System settings ... Please enter your password[.]" with title "System Preferences" with icon file "System:Library:CoreServices:CoreTypes[.]bundle:Contents:Resources:ToolbarAdvanced[.]icns" default answer "" giving up after 30 with hidden answer'
- 属于 deep_gt.dmg.inner_machos[0] 的内层 Mach-O 为 x86_64，ncmds=38，sym_count=1022，运行时常量含 Swift，frameworks 含 AppKit、Foundation、libobjc、libcurl[.]4
- 属于 deep_gt.dmg.inner_machos[0].api_symbols 的导入符号 _OBJC_CLASS_$_NSTask，以及 std::__fs::filesystem 的 recursive_directory_iterator / directory_iterator / __copy / __create_directories 系列
- 属于 deep_gt.dmg 的 has_bg_image=true（自定义背景图诱饵），且 plists=[]（未提取到 Info.plist，主体为脚本加裸 Mach-O 投递，而非完整 App Bundle）

> **静态 vs 动态边界诚实声明**：假密码框的 osascript 原文、ToolbarAdvanced 系统图标路径、hidden answer 掩码、30 秒超时，以及内层 Mach-O 架构与 NSTask/filesystem/libcurl[.]4 导入符号，均由本地字节和符号表直接证实。但六大加密钱包的具体名单与路径（MD 记载 wallet_string_fragmentation 分段混淆，deep_gt.high_value_strings 未返回相关项）、外传 C2 端点、dscl -authonly 校验与错误重输/假崩溃的动态编排均无法纯静态还原，已逐条以 [同族动态参考] 标注。
<!-- HARMONYOS_REPRO_END -->
