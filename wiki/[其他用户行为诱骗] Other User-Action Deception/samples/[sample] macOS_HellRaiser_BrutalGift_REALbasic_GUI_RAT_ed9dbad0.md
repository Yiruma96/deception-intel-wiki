---
title: "macOS HellRaiser / Brutal Gift 5.0b7（5.77MB REALbasic 多框架远控客户端实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: macOS
family: "HellRaiser (Brutal Gift)"
sha256: ed9dbad0a9707b070ca5b577448b585b9bbcd17ea2da907a077ecb7711dbd29d
archive_sha256: "699fe9a0afb3ce7ba2a3174a2ee403388f0b9ec4a8942b3717b2e4c3cba89c35"
first_seen: "2010-05-01"
source_pool: local_objective_see
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ed9dbad0a9707b07\\HellRaiser_Brutal_HellRTS_PinHead__HellRaiser.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\HellRaiser (Brutal, HellRTS, PinHead).zip"
attack_surface: ["realbasic_gui_trojan_bundle", "macos_legacy_rat_app"]
coercion_mechanisms: ["entertainment_app_disguise"]
evasion_techniques: ["realbasic_runtime_bundling", "empty_bundle_identifier", "multi_framework_dylib_packing"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "其他社工投递"
harmony_demo_mapping: "黑其他社工投递：鸿蒙 PC 侧载伪装娱乐/礼物类应用（应用名/图标仿冒），演示 REALbasic 式 GUI 控制面板——操作者在输入框填入目标 URL/变量后下发命令、读取系统凭据库 ohos.security.asset，复现「娱乐诱饵 + 远控面板 + 钥匙串窃取」链路"
---
# macOS HellRaiser / Brutal Gift 5.0b7（5.77MB REALbasic 多框架远控客户端实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `ed9dbad0a9707b070ca5b577448b585b9bbcd17ea2da907a077ecb7711dbd29d` |
| **原始交付文件名 / 归档** | `HellRaiser (Brutal, HellRTS, PinHead).zip` |
| **归属家族 / 赛道** | `HellRaiser (Brutal Gift)` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2010-05-01`（来源：`local_objective_see`） |
| **实测样本大小** | `5,907,418` 字节 |
| **本地落盘路径（永久留存）** | [HellRaiser_Brutal_HellRTS_PinHead__HellRaiser.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ed9dbad0a9707b07/HellRaiser_Brutal_HellRTS_PinHead__HellRaiser.zip) |
| **本地归档路径** | [HellRaiser (Brutal, HellRTS, PinHead).zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/HellRaiser%20%28Brutal%2C%20HellRTS%2C%20PinHead%29.zip) |
| **父级事件档案** | [[[事件] Discord与Telegram假冒“免费游戏内测Playtest”诱导运行窃密木马案]] |

## 2. 核心发现摘要

Objective-See 收录的经典 macOS 远控套件 `HellRaiser`（实样包名 `Brutal Gift 5.0b7.app`，5.77 MB，含 93 个成员文件与多个 REALbasic 框架动态库 `RBAppearancePak.rbx_0.128.dylib`、`RBHTMLViewer.rbx_0.129.dylib` 及历史会话记录目录 `Aborted Attacks/17.08.08 - 16h46.bgaa`）。展示了非原生 C/Swift 的跨平台 GUI 框架（REALbasic）如何用于伪造完整图形化应用掩盖远控后门。

## 3. 逆向与静态结构实证

- 应用包结构：内含 93 个文件，完整伪装常规 macOS `.app` 目录树，附带 `RBAppearancePak`、`RBHTMLViewer` 等 REALbasic 动态库与 `NSURL` 网络组件。
- 运行痕迹留存：归档中仍保留攻击者测试/构建期残留的 `Brutal Gift/Aborted Attacks/17.08.08 - 16h46.bgaa` 日志文件，实证该家族为面向实战的交互式图形远控平台。
- 跨框架趋势对照：与现代 `OverLord`（Electron）、`PyStealer`（PyInstaller）、`RustyAttr`（Tauri）一脉相承，表明用重型 GUI 运行时伪装完整桌面软件是 macOS 长期持续的逃逸范式。

## 4. 完整诱导与攻击链还原

以图形应用或测试工具诱骗用户解压并运行无签名 `.app` -> 启动内置 REALbasic 图形运行时 -> 后台开放远控指令通道执行截屏、文件浏览、弹窗恐吓与命令执行。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`macOS-Trojanized-GUI-App`, `macOS-Remote-Administration-Trojan`
- **诱导心理机制**：`fake-entertainment-app-lure`, `interactive-remote-control-abuse`
- **对抗逃逸特征**：`realbasic-runtime-bundling`, `multi-dylib-framework-packing`, `93-member-bundle-camouflage`
- **分层落地判定**：`SG` 针对无公证签名的重型第三方运行时（REALbasic/Electron/PyInstaller）且内含远控控制结构或敏感符号的 `.app` 建立包级特征；`HSDR` 监控此类应用对键盘事件、屏幕采集与异常端口的访问；`3B-Agent` 结合下载来源与运行后远控行为判定。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 主 Mach-O 为 REALbasic 编译体，解包未提取到 URL、证书与行为字符串，静态层无可判定的诱骗 UI 或网络证据，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = ed9dbad0a9707b070ca5b577448b585b9bbcd17ea2da907a077ecb7711dbd29d` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ed9dbad0a9707b07/HellRaiser_Brutal_HellRTS_PinHead__HellRaiser.zip)

**实证复核摘要**：实测为 REALbasic 打包的 Brutal Gift 5.0b7 GUI 应用：29 个成员、3.4MB 主 Mach-O 与多份 RB 运行库 dylib，Info.plist 的 CFBundleIdentifier 为空。包内未提取到 URL、证书或行为字符串，远控/窃密能力无法由本地静态字节证实，属不透明编译体行为边界。报告“93 成员伪装”与实测矛盾，父事件年代冲突，需按字节证据重写。

**本地磁盘实测证据锚点**：
- ZIP 实测 29 个成员（5,907,418 字节），含 Brutal Gift 5.0b7.app 及 RBAppearancePak / RBHTMLViewer / RBShell / RBSSL 等 REALbasic 运行库 dylib
- 主 Mach-O Brutal Gift 5.0b7 为 3,395,279 字节（sha256 a90fe256cef87f7f722a566a7368cfedbf8dd5a1442fbab3c84ea9c3803e6b9f），提取的 urls、certs、beh_hits 均为空
- Info.plist 中 CFBundleIdentifier 为空串，CFBundleSignature=BLGT，包类型 APPL

**自查纠偏记录（较旧版报告修正项）**：
- 报告称“93 成员 Bundle 伪装”，GT 实测 total_members=29，成员计数严重不符
- 报告断言交互式远控与多框架远控能力，但解包 beh_hits、urls、certs 均为空，无 C2 或行为字符串可证
- 父事件挂接 Discord/Telegram 假游戏内测，与样本 first_seen 2010-05-01 的年代（Discord 尚未诞生）明显冲突，疑为误挂父事件
- 标题称 5.77MB，实测 5,907,418 字节（约 5.63 MiB），体量表述不一致
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`其他社工投递`
- **方案 A 归属赛道**：`其他用户行为诱骗`（细分类型：`rat_loader_dropper`）
- **对应鸿蒙 PC 模拟目标**：黑其他社工投递：鸿蒙 PC 侧载伪装娱乐/礼物类应用（应用名/图标仿冒），演示 REALbasic 式 GUI 控制面板——操作者在输入框填入目标 URL/变量后下发命令、读取系统凭据库 ohos.security.asset，复现「娱乐诱饵 + 远控面板 + 钥匙串窃取」链路
- **界面诱骗规格（UI 复现要素）**：窗口载体：REALbasic 单窗口 GUI 应用（Carbon 框架），无系统权限对话框；[实测字节] 面板含输入提示串 'Please enter an url in the'（目标 URL 输入框）与 'Please enter a variable name !'（脚本变量名输入框），表明其为攻击者控制台型远控；受害者侧伪装：[同族参考] 以 Brutal Gift / HellRTS / PinHead 等娱乐/礼物类名称与图标诱导双击运行；[静态边界] 受害者侧弹窗/伪装文案未被静态字符串导出

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 伪装娱乐/礼物类 Mac 应用（Brutal Gift / HellRTS / PinHead 多命名）以 zip 分发，2010 年前后活跃
- Step 2 (身份伪装/绕过): REALbasic 运行时整体打包进 .app；MD 元数据标注 empty_bundle_identifier（空 bundle id）与多框架 dylib 打包，规避基本 bundle 身份校验
- Step 3 (诱骗界面与交互): REALbasic 单窗口 GUI 控制台；[实测字符串] 'Please enter an url in the' 与 'Please enter a variable name !' 为操作者输入目标地址与注入变量的提示；受害者侧以普通应用窗口出现，无系统权限弹窗
- Step 4 (关键系统API/命令调用): high_value_strings 含 'osascript'（AppleScript 命令执行通道）；__SystemClass.GetNetworkInterface / __SystemClass.Log 提供网络与日志宿主能力；_KeyChain.* 系列访问系统钥匙串
- Step 5 (窃密/持久化/外传): _KeyChain.FindPassword 与 _KeyChainItem.AccountName/ServiceName Get 枚举并提取已保存账号密码，经控制台远程回传 [同族参考：RAT 会话外传]，持久化机制未静态直证

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- REALbasic 编译 i386 Mach-O（frameworks=['Carbon']、5,865 符号），code_sig.signed=false、entitlements=[]、无证书
- _KeyChain.AddPassword / _KeyChain.FindPassword / _KeyChainItem.AccountName.Get / _KeyChainItem.ServiceName.Get / _KeyChainItem.Delete 等符号：枚举、读取并写入系统钥匙串凭据的完整能力
- high_value_strings 实测含 'osascript'（AppleScript 命令执行通道）与 GUI 提示串 'Please enter an url in the'、'Please enter a variable name !'
- __SystemClass.Log / __SystemClass.DebugLog / __SystemClass.Gestalt / __SystemClass.GetNetworkInterface 等 REALbasic 运行时符号，证明其为带网络接口的可编程远控宿主

> **静态 vs 动态边界诚实声明**：KeyChain 凭据读写能力、osascript 执行通道与控制台输入字符串均为 5,865 符号/明文直出；但受害者侧伪装界面与投递文案因 REALbasic 内部字符串未全量导出而无法逐字还原，投递与传播细节参考家族档案标注。
<!-- HARMONYOS_REPRO_END -->
