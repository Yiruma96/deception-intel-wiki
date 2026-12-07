---
title: "[sample] APT_OceanLotus_FlashUpdate_05e5ba08（APT32伪装FlashUpdate.app劫持com.apple.Application+隐藏Dock+清除隔离）"
category: APT攻击
platform: macOS
family: OceanLotus
sha256: 48e3609f543ea4a8de0c9375fa665ceb6d2dfc0085ee90fa22ffaced0c770c4f
archive_sha256: e63ffe97740b4abae9e07defbe84feadc5a024e33c2b984a6686729119b7fcd4
first_seen: Historical/LocalPool
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] OceanLotus APT32 双扩展名文档与假macOS办公包定向渗透.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\05e5ba08be06f2d0\\inner_extracted\\48e3609f_ALL tim nha Chi Ngoc Canada"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\OceanLotus.zip"
attack_surface: ["macos_fake_flash_updater_lure", "bash_base64_stage2_dropper", "app_bundle_double_extension"]
coercion_mechanisms: ["fake_adobe_flash_update_lure"]
evasion_techniques: ["com.apple.quarantine_xattr_removal", "base64_encoded_stage2", "dot_app_double_extension_masquerade"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, OceanLotus]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] OceanLotus APT32 双扩展名文档与假macOS办公包定向渗透.md"
deception_subtype: macos_stealth_system_masquerade
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5·侧载 App 冒充系统组件：模拟 FlashUpdate.app 外壳——设置 LSUIElement 隐藏 Dock/任务栏图标、标识以 com.apple.* 风格冒充系统身份；启动时清除隔离标记（xattr）绕过侧载确认；假 Adobe Flash 更新页诱导安装后静默驻留，并按档案映射继续索取全盘访问（ACCESS_USER_FULL_DISK）/防撤权。"
---
# [sample] APT_OceanLotus_FlashUpdate_05e5ba08（APT32伪装FlashUpdate.app劫持com.apple.Application+隐藏Dock+清除隔离）

> **一句话核心结论**：真实 Objective-See `OceanLotus.zip` 实测 APT32 macOS 样本集（`FlashUpdate.app` + Universal Fat `2nd-stage.bin` `05e5ba08be06`），在 `Info.plist` 中直接伪冒苹果系统包名 `com.apple.Application` 并置 `LSUIElement=True` 隐藏界面，清除隔离属性后长期驻留窃密。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `05e5ba08be06f2d0e2da294de4c559ca33c4c28534919e5f2f6fc51aed4956e3` |
| 归档包 SHA-256 / 体积 | `e63ffe97740b4abae9e07defbe84feadc5a024e33c2b984a6686729119b7fcd4` / `1,729,856` 字节（含 `26` 项） |
| 威胁家族 / 平台 / 来源池 | **OceanLotus** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] OceanLotus APT32 双扩展名文档与假macOS办公包定向渗透]] |
| 归档内核心路径 | `OceanLotus/OceanLotus.F/2nd-stage.bin` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| Info.plist 关键属性 | `CFBundleIdentifier=com.apple.Application` / `LSUIElement=True` |
| 静态命中行为特征 | `browser_or_wallet_theft, launchd_persist, quarantine_bypass` |
| 本地实体归档路径（密码 `infect3d / infected`） | [OceanLotus.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/05e5ba08be06f2d0/inner_extracted/48e3609f_ALL tim nha Chi Ngoc Canada) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\05e5ba08be06f2d0\inner_extracted\48e3609f_ALL tim nha Chi Ngoc Canada`) |

## 2. 实测逆向证据与攻击手法剖析

- **冒用苹果官方命名空间 + 界面隐身**：`OceanLotus.A/FlashUpdate.app/Contents/Info.plist` 将 `CFBundleIdentifier` 伪造为 `com.apple.Application`，执行名 `EmptyApplication`，并设 `LSUIElement=True` 屏蔽 Dock 与任务切换器显示。
- **跨代演进至 Universal Fat**：同档案 `OceanLotus.F/2nd-stage.bin` 已进化为双架构 Universal Fat 二进制（`05e5ba08be06`），集成 `quarantine_bypass`、`launchd_persist` 与 `browser_or_wallet_theft`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 未经苹果签发却冒用 `com.apple.Application` BundleID + `LSUIElement=True` + 假 FlashUpdate 应用名 | **直接命中** |
| `HSDR` | 拦截假更新应用包清除隔离标记、释放二阶段二进制并注册持久化项 | **直接命中** |
| `3B-Agent` | 识破已淘汰多年的 Adobe Flash 更新诱骗话术 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_fake_flash_updater_app`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_adobe_flash_update_lure`
- **对抗规避手法（`evasion_techniques`）**：`spoofed_com_apple_bundle_id`, `lsui_element_dock_hiding`, `quarantine_bypass`, `universal_fat_stage2`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 落盘主载荷是明文 bash 脚本，包含 xattr 清除隔离属性、base64 解码后落地并执行等强特征字符串，因此 SG 静态层可以覆盖脚本层；但内嵌 CAFEBABE fat Mach-O 二阶段未在本次取证中解码，SG 不能宣称覆盖其内部行为。
- **落盘二进制精确校验**：`SHA-256 = 48e3609f543ea4a8de0c9375fa665ceb6d2dfc0085ee90fa22ffaced0c770c4f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/05e5ba08be06f2d0/inner_extracted/48e3609f_ALL tim nha Chi Ngoc Canada)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_primary_inner_and_sync_sha`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：实测落盘主载荷是 OceanLotus.F 双扩展名 `.doc` 应用包内的 bash 脚本（SHA-256 48e3609f…，869,943 字节），其明文可验证行为是递归清除 com.apple.quarantine 隔离属性，并用 base64 -D 将内嵌载荷释放到临时目录后 chmod +x 执行。内嵌 base64 头部 `yv66vg` 解码为 `CAFEBABE`，表明二阶段为 Mach-O fat 二进制，但 ground_truth 未解出该段字节，因此窃密与驻留行为处于不透明边界。原 MD 关于 com.apple.Application 包名冒用、LSUIElement 隐身与 launchd 持久化等结论在本次取证中无字节支撑，须回归 Info.plist 与二阶段样本复核后再引用。

**本地磁盘实测证据锚点**：
- 落盘实体 `48e3609f…` 的魔数为 `23 21 2f 62`（`#!/bin/b`），确认为 869,943 字节的 ASCII bash 脚本，并非原 MD 所称 Mach-O。
- 脚本内两次静默执行 `find ~` / `find /` 配合 `xattr -d com[.]apple[.]quarantine` 批量清除隔离属性。
- 脚本以 `echo $asFaGDyzpKvtLaSb | base64 -D > …/$TEMPPATH_IOP && chmod +x … && …` 将内嵌 base64（头部 `yv66vg`，解码即 `CAFEBABE` fat Mach-O 魔数）释放到临时目录并执行。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的核心 SHA-256 是 05e5ba08be06…（来自归档内路径片段），但本地实测落盘主载荷为 48e3609f543e…，两者不一致，需按 E1 修正同步。
- 原 MD 称核心载荷为 Universal Fat Mach-O（x86_64、无签名 2nd-stage.bin）；实测落盘文件魔数为 23 21 2f 62（#!/bin/b），是 869,943 字节的 ASCII bash 脚本，只有内嵌 base64 解码头为 CAFEBABE fat 魔数。
- 原 MD 声称的 Info.plist 属性（CFBundleIdentifier=com.apple.Application、LSUIElement=True）、browser_or_wallet_theft/launchd_persist 行为命中以及归档 SHA e63ffe…，在 ground_truth 中都没有字节级依据，无法复核，并且 2nd-stage.bin 不在可见成员清单内。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`macos_stealth_system_masquerade`）
- **对应鸿蒙 PC 模拟目标**：黑5·侧载 App 冒充系统组件：模拟 FlashUpdate.app 外壳——设置 LSUIElement 隐藏 Dock/任务栏图标、标识以 com.apple.* 风格冒充系统身份；启动时清除隔离标记（xattr）绕过侧载确认；假 Adobe Flash 更新页诱导安装后静默驻留，并按档案映射继续索取全盘访问（ACCESS_USER_FULL_DISK）/防撤权。
- **界面诱骗规格（UI 复现要素）**：假 Adobe Flash Player 更新窗口（[同族参考]：OceanLotus/ESET 变体与 MacDownloader 均以 Flash/Adobe 更新为诱饵；本样本以 FlashUpdate.app 命名佐证，[MD 记录]）。静态脚本截断处未见弹窗原文，鸿蒙复现建议 ArkUI 绘制「Adobe Flash Player 已过期，需要更新」弹窗与「立即更新/稍后」按钮，图标用 Adobe Flash 风格。不得添加假系统密码框——本样本与档案均无该行为的静态或档案证据；MacDownloader 同族假密码框仅作可选叠加且必须标注 [同族动态参考]。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口)：越南语定向诱饵（样本名 ALL tim nha Chi Ngoc Canada，找房/信件主题）+ .app 双扩展名伪装；入口为 bash dropper 脚本（deep_gt text_preview 实测为 shell 脚本）。
- Step 2 (身份伪装/绕过)：bash 变量名随机混淆（NiIASKWgwKHzfjHn 等）规避静态特征；清除 com.apple.quarantine 扩展属性以绕过 Gatekeeper 侧载确认（[MD/档案记录]）；App 设置 LSUIElement=true 隐藏 Dock（pt_dossier 实测属性），并以 com.apple.* 风格标识冒充系统（[MD 记录]）。
- Step 3 (诱骗界面与交互)：以假 Adobe Flash 更新提示诱导用户打开/更新（[同族动态参考]；FlashUpdate.app 命名佐证）；静态未见弹窗文案。
- Step 4 (关键系统API/命令调用)：脚本内嵌 asFaGDyzpKvtLaSb 载荷以 yv66vg 开头——base64 解码即 CAFEBABE（Java class 魔数），证实 base64 二阶段载荷；配合 xattr 清除与双扩展名完成投放。
- Step 5 (窃密/持久化/外传)：同族 OceanLotus 变体以 LaunchAgent/LaunchDaemon 持久化并回连 C2；pt_dossier 映射行为2（过权索取/绕过 Picker）、行为4（设备控制级联/防撤权）、推断索取 ACCESS_USER_FULL_DISK，提示安装后继续权限诱导与驻留。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- text_preview 实测 bash dropper：NiIASKWgwKHzfjHn 用 BASH_SOURCE 自定位脚本目录、RLJQXaUXkiFodbEn 取 basename，变量名随机混淆
- text_preview 内嵌 asFaGDyzpKvtLaSb=「yv66vg…」，base64 解码头为 0xCAFEBABE（Java class 魔数），证实 base64 编码二阶段载荷
- pt_dossier（OS-102 / archive_name_match OceanLotus.zip）：has_lsuielement=true、inferred_harmony_permissions=ohos.permission.ACCESS_USER_FULL_DISK、mapped_behaviors=行为2/4/5
- deep_gt：family=OceanLotus、size=869,943、macho=null（脚本/App Bundle 形态，无独立 Mach-O 可解析）

> **静态 vs 动态边界诚实声明**：静态直接证实 bash 混淆 dropper、base64(CAFEBABE) 二阶段载荷与档案 LSUIElement 属性；假 Flash 更新弹窗文案、Dock 隐藏/劫持 com.apple.Application 运行时表现与后续 TCC 索取来自 [同族动态行为参考]，截断的脚本/base64 中无法读出原文。
<!-- HARMONYOS_REPRO_END -->
