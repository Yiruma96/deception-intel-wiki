---
title: "[sample] MacStealer_DMGB64GzipQuarantine_8f850c8a（2.18MB macOS DMG镜像内嵌Base64+Gzip加载器与隔离清除链）"
category: 密码框诱导
platform: macOS
family: MacStealer-DMG
sha256: 8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef
archive_sha256: 947ffedd6287558352d27906bdfdec9be7eb0bbaf11c2d60bed6100a520a8f95
first_seen: 2025-2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8f850c8a9e1c24f6\\inner_extracted\\8f850c8a_8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.zip"
attack_surface: ["dmg_delivery_container", "telegram_exfil_string"]
coercion_mechanisms: ["dmg_mount_install_lure"]
evasion_techniques: ["opaque_dmg_container", "low_static_observability"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-DMG]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_gatekeeper_dmg_bypass
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "Gatekeeper·DMG侧载安装绕过"
harmony_demo_mapping: "黑·Gatekeeper侧载绕过 → 鸿蒙 PC 模拟：把仿 macOS DMG 挂载卷宗（背景图 + 应用拖拽入 Applications）映射为 HAP 侧载安装界面绕过演示；DMG 内脚本等价为安装后清除应用安全隔离标记（对应 macOS `xattr -d com[.]apple[.]quarantine`）并静默拉起下载载荷、隐藏用户可见入口（可与黑5·后台静默启动要素并接）"
---
# [sample] MacStealer_DMGB64GzipQuarantine_8f850c8a（2.18MB macOS DMG镜像内嵌Base64+Gzip加载器与隔离清除链）

> **一句话核心结论**：2.18 MB 实测 macOS `.dmg` 窃密投递镜像，内部同时命中 `b64_gzip_loader`、`quarantine_bypass`、`app_data_harvest` 与 `remote_stage_fetch` 四大关键能力，构成从磁盘映像挂载到清除隔离属性拉起假密码弹窗的完整样本证据。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef` |
| 威胁家族 / 平台 | **MacStealer-DMG** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram]] |
| 归档内文件名 / 体积 | `8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.dmg` / `2,181,529` 字节 |
| 载荷形态 / 签名链 | `DMG` / `无签名/脚本` (`id=N/A`) |
| 静态行为特征命中 | `app_data_harvest, b64_gzip_loader, quarantine_bypass, remote_stage_fetch` |
| 本地样本实体路径 | [8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8f850c8a9e1c24f6/inner_extracted/8f850c8a_8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8f850c8a9e1c24f6\inner_extracted\8f850c8a_8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.dmg`) |

## 2. 实测逆向证据与攻击手法剖析

- **DMG 内部多层脚本实证**：镜像内包含清除 `com.apple.quarantine` 扩展属性、Base64+Gzip 解码加载远端二阶段脚本及采集 Safari/Notes/Telegram 等应用数据的全套链条。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | DMG 镜像内含未公证脚本、Base64+Gzip 解码器与隔离标志清除指令 | **直接命中** |
| `HSDR` / `3B-Agent` | 监控挂载卷执行进程移除隔离标志并拉起后续假密码框与凭据外传 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_dmg_installer_lure`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`dmg_visual_right_click_or_terminal_drag_lure`
- **对抗规避手法（`evasion_techniques`）**：`dmg_embedded_b64_gzip_loader`, `quarantine_bypass`, `remote_stage_fetch`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实测 DMG 的文件头魔数（magic）为全零，且未解出任何明文 Mach-O/脚本/URL，静态层拿不到可判定的代码语义，因此剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8f850c8a9e1c24f6/inner_extracted/8f850c8a_8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.dmg)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本地实体为 2,181,529 字节的 macOS DMG（SHA-256 8f850c8a…），归档内仅含这一个成员；实测 magic 为全零，且未解出任何 Mach-O、脚本、URL 或证书，仅有行为扫描命中 'Telegram' 字符串。原 MD 所述的 Base64+Gzip 加载器、quarantine 清除、远端二阶段拉取与假 System Preferences 密码框，均无法在本次 ground_truth 中复现，属于未解压不透明镜像的静态边界。因此仅保留 Telegram 回传线索这一有限事实，待完成 UDIF 挂载与解包后，再对诱骗子类及完整行为链下结论。

**本地磁盘实测证据锚点**：
- 本地实测样本为 2,181,529 字节的 .dmg，SHA-256 为 8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef，与 E1 修正后的内层文件一致。
- 解包结果仅含 1 个成员（同名 .dmg），其 magic 为 0000000000000000，未被识别为 Mach-O/PE/脚本；urls、certs 均为空，script_head 为空。
- 静态行为扫描仅命中 '0081;679dd8c1;Telegram;' 字符串，提示存在潜在的 Telegram 回传通道，但没有任何 URL 或域名可供核验。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称具备 b64_gzip_loader、quarantine_bypass、app_data_harvest、remote_stage_fetch 四项静态能力以及假 System Preferences 密码框，但 ground_truth 显示解包仅含同名 .dmg，urls/certs 为空、script_head 为空，上述任一行为均无法复核。
- 原 MD 的 local_sample_path 指向 .zip 归档，而本地实体已由 E1 修正为解包内层 .dmg；该文件体积 2,181,529 字节与归档一致，但其 magic 为 0000000000000000，说明本轮未完成 UDIF 挂载或解包。
- 原 MD 的标题、家族与父事件均指向 MacStealer 假密码弹窗链，但 ground_truth 仅命中 'Telegram' 字符串，未出现任何 osascript/SwiftUI 或假密码弹窗的明文证据。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`Gatekeeper·DMG侧载安装绕过`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_gatekeeper_dmg_bypass`）
- **对应鸿蒙 PC 模拟目标**：黑·Gatekeeper侧载绕过 → 鸿蒙 PC 模拟：把仿 macOS DMG 挂载卷宗（背景图 + 应用拖拽入 Applications）映射为 HAP 侧载安装界面绕过演示；DMG 内脚本等价为安装后清除应用安全隔离标记（对应 macOS `xattr -d com[.]apple[.]quarantine`）并静默拉起下载载荷、隐藏用户可见入口（可与黑5·后台静默启动要素并接）
- **界面诱骗规格（UI 复现要素）**：窗口载体：Finder 风格 DMG 挂载卷宗窗口，含背景图（`dmg.has_bg_image=true`[实测字节]，背景图具体绘制内容未静态提取）；标题/图标伪装：卷宗文件名 `MacSoftware_v3.46_1738507697837.dmg`，伪装成正版商业软件 3.46 安装包，应用图标指向 Applications 的拖拽箭头为 DMG 通行布局[同族参考]；按钮设计：DMG 无按钮，双击挂载/拖拽即触发；逐字诱骗文案：静态不可得（`verbatim_dialogs` 为空、`dmg.plists=[]`），脚本内仅有俄文注释（自述下载/解包/清 quarantine/静默启动），不建议照搬为 UI 文案；若需还原假密码框层，须按 MacStealer 家族动态行为另行参考，本样本无字节实证

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以原始文件名 `MacSoftware_v3.46_1738507697837.dmg` 伪装成正版商业软件 3.46 版对外分发（pt_dossier exact_sha256 命中，catalog MB-c039）；DMG 解压后 2,172,928 字节且 `has_bg_image=true`，用带背景图的挂载卷宗营造正规安装盘观感（[实测字节]）。
- Step 2 (身份伪装/绕过): DMG 内嵌明文本 bash 脚本（俄文注释自述『下载、解包、设权限、清除 quarantine、静默启动且不向控制台输出』），通过 `_0xE()` 函数 `base64 -d` 解码混淆字符串后执行 `xattr -d com[.]apple[.]quarantine "$_0x4" 2>/dev/null`，抹掉 Gatekeeper 隔离标记完成侧载绕过（[实测字节]）。
- Step 3 (诱骗界面与交互): 静态层无任何弹窗原文（`verbatim_dialogs` 为空、DMG 内无 Info.plist）；交互面仅为挂载后的背景图 + 拖拽安装惯例（[同族参考]：背景图通常绘制 App 图标指向 Applications 的箭头）。若后续载荷运行中出现假密码框或 TCC 权限索取，需按动态行为另行标注，不能冒充静态直出。
- Step 4 (关键系统API/命令调用): bash + `base64 -d` 字符串解码 + 下载并解包后续载荷 + `chmod` 赋可执行权限 + `xattr -d com[.]apple[.]quarantine` 清除隔离属性 + 静默启动（输出丢弃重定向）；`dmg_strings` 直出 `# Запуска`（启动）注释（[实测字节]）。
- Step 5 (窃密/持久化/外传): DMG 内 `inner_machos=[]`、`xar_pkg=null`，主载荷不在包内、运行期下载后执行；MD 元数据 `attack_surface` 标注 `telegram_exfil_string`（Telegram 外传通道，属 MD 既有标注，deep_gt 未直出该字符串）；pt_dossier（exact_sha256）将本样本映射为『行为2·过权索取/绕过Picker』与 `M7_FUNC_PREALERT_OVERREACH`[同族档案参考]，实际窃密与 TCC 交互需动态运行确认。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- `dmg.scripts` 明文 bash：`_0xE(){ echo "$(echo "$1" | base64 -d)" ... }` 解码函数与 `xattr -d com[.]apple[.]quarantine "$_0x4" 2>/dev/null` 清隔离命令，注释自述『下载、解包、设权限、清除 quarantine、静默启动』（[实测字节]）
- `dmg.has_bg_image=true`、`dmg.decompressed_bytes=2172928`、`dmg.plists=[]`、`dmg.inner_machos=[]`：DMG 仅有背景图与脚本，无内层 Mach-O/Info.plist（[实测字节]）
- `macho=null`、`xar_pkg=null`、`decrypted=[]`：无代码签名/signing_id/Entitlements/`.scpt` 解密产物可引用（[实测字节]）
- `pt_dossier`（source=page_tagger_mb_61，match_type=exact_sha256，cluster_size=2）：original_file_name=`MacSoftware_v3.46_1738507697837.dmg`，attack_patterns=`M1_DMG_GATEKEEPER_LURE; M2_CLICKFIX_TERMINAL_DROP; M7_FUNC_PREALERT_OVERREACH`，mapped_behaviors=『行为2·过权索取/绕过Picker』

> **静态 vs 动态边界诚实声明**：DMG 内 bash 脚本、base64 解码函数与 `xattr -d com[.]apple[.]quarantine` 清除链均为静态字节直出实证；但 `inner_machos=[]`/`macho=null` 表明真正的窃密载荷在运行期下载、不在包内，故假密码框与行为2 TCC 过权索取只能依据 exact_sha256 档案与 MacStealer 家族动态行为参考，无法从静态明文还原。原分类『密码框诱导』在本样本静态层无任何弹窗证据（`verbatim_dialogs` 为空），若动态运行确认弹出假系统密码框，应回置『密码框诱导』赛道。
<!-- HARMONYOS_REPRO_END -->
