---
title: "[sample] Odyssey_ATTActiveArmorDMG_9a4b14a7（仿冒电信安全套件AT&T ActiveArmor的804KB Odyssey macOS DMG投递载体）"
category: 密码框诱导
platform: macOS
family: Odyssey
sha256: 9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71
first_seen: 2025-10-22
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9a4b14a7ff3cc644\\9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.dmg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.zip"
attack_surface: ["macos_compressed_dmg_carrier", "three_macho_payload_container"]
coercion_mechanisms: ["manual_dmg_mount_and_binary_execution"]
evasion_techniques: ["zlib_compressed_dmg_masking", "payload_split_across_three_macho"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, Odyssey]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI 假系统密码框 + 仿品牌安装载体：用带背景图的安装包界面引导『拖拽安装』，运行后再弹 ArkUI 假 macOS 系统密码框；进程/包名伪装为 AT&T ActiveArmor"
---
# [sample] Odyssey_ATTActiveArmorDMG_9a4b14a7（仿冒电信安全套件AT&T ActiveArmor的804KB Odyssey macOS DMG投递载体）

> **一句话核心结论**：804 KB Odyssey 磁盘映像投递载体 `ATTActiveArmor.dmg`（与 Wave 9 解剖的 `ATTActiveArmor` Mach-O 形成“完整 DMG 外壳 ↔ 内部二进制”配对实证），冒充美国运营商 AT&T 安全防护工具诱导用户挂载并绕过 Gatekeeper 运行窃密与假密码框。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71` |
| 威胁家族 / 平台 | **Odyssey** / macOS |
| 捕获日期（MalwareBazaar） | `2025-10-22` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |
| 原始样本名 / 体积 | `ATTActiveArmor.dmg` / `804,019` 字节 |
| 文件类型 / 签名状态 | `Script/Text` / `adhoc=False`, `id=N/A` |
| 本地样本实体路径 | [9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.dmg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9a4b14a7ff3cc644/9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.dmg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9a4b14a7ff3cc644\9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.dmg`) |
| 本地加密归档包（密码 `infected`） | [9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **安全软件品牌借壳**：伪装知名运营商反诈防护软件 `AT&T ActiveArmor` 降低受害者对“需要输入开机密码完成安全组件安装”的戒心，形成完整 DMG 视觉图文指引 → 内部 `crypt<>` 加密二进制 → 假系统密码弹窗闭环。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 未公证 DMG 镜像冒充运营商安全品牌且挂载卷内含未签名/Ad-Hoc 可执行体 | **直接命中** |
| `HSDR` / `3B-Agent` | 拦截自 `/Volumes/ATTActiveArmor*` 启动的进程触发 `osascript` 假系统密码框与钥匙串读取 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_dmg_installer_lure`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_att_activearmor_security_app_lure`, `dmg_right_click_gatekeeper_bypass`
- **对抗规避手法（`evasion_techniques`）**：`compressed_dmg_container_masking`, `brand_security_tool_masquerade`
- **可解决分层（`solvable_layers`）**：`HSDR`, `3B-Agent`, `SG`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — DMG 虽 `status: ok` 解包成功，但 `scripts`、`urls`、`certs`、`beh_hits` 全为空，仅析出 3 个 Mach-O，容器内无可 grep 的明文诱导文本或 C2，SG 静态层不成立。
- **落盘二进制精确校验**：`SHA-256 = 9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9a4b14a7ff3cc644/9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.dmg)

**实证复核摘要**：该实体为 804 KB 的 zlib 压缩 DMG，解包后仅得到 3 个 Mach-O，未析出任何脚本、plist、URL 或行为字符串，静态可判信息止于容器结构层面。原报告围绕“冒充 AT&T ActiveArmor 安全套件”“右键绕过 Gatekeeper”“SwiftUI 假密码弹窗链”的叙述无法在本样本字节中复现，应降级为跨样本家族推断并明确标注。就本 DMG 而言，其可证角色是承载多 Mach-O 的安装投递载体，行为需下沉至内部二进制方可判定。

**本地磁盘实测证据锚点**：
- 本地实体为 804,019 字节磁盘映像，SHA-256 `9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71`，magic `78da636018054318` 表明为 zlib 压缩体；`unpacked_dmg.status` 为 `ok`，容器类型 `0x2`/`0x80000005`/`0xffffffff`，解压后 1,816,576 字节。
- 解包结果 `plists=[]`、`scripts=[]`、`certs=[]`、`urls=[]`、`beh_hits=[]`，仅 `macho_count=3`——容器内无任何可直接引用的品牌诱骗文案、假密码框脚本或 C2 端点。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 文件类型标为 `Script/Text`，实测 magic 为 `78da6360`（zlib 压缩映像），`unpacked_dmg` 仅给出 `macho_count=3`，容器内无任何脚本。
- 原 MD 的 `attack_surface`（假 AT&T 安全应用、SwiftUI 假密码框链）、`coercion_mechanisms`（右键绕过 Gatekeeper）以及“与 Wave 9 ATTActiveArmor Mach-O 形成完整 DMG 外壳↔内部二进制配对实证”，在 `plists/scripts/urls/beh_hits` 全空的解包结果下均无法自证，属跨样本继承而非本字节实测。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI 假系统密码框 + 仿品牌安装载体：用带背景图的安装包界面引导『拖拽安装』，运行后再弹 ArkUI 假 macOS 系统密码框；进程/包名伪装为 AT&T ActiveArmor
- **界面诱骗规格（UI 复现要素）**：载体分两层：[实测字节] DMG 解包 decompressed_bytes=1,816,576、has_bg_image=true，即挂载后呈现带自定义背景图的 Finder 窗口，视觉引导把 App 拖进 Applications；dmg.plists=[]、dmg.scripts=[]，无安装脚本，纯手动拖拽。伪装层：应用图标/名称仿冒 AT&T ActiveArmor 安全套件，挂载卷与窗口背景图承担品牌背书。[同族参考] 内层载荷运行后以 osascript/SwiftUI 弹假系统密码框，正文按『验证身份/继续安装』语义索取登录密码，输入框隐藏字符，OK/Cancel 双按钮。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 804,019 字节 DMG 经钓鱼链接下发；双击挂载后显示带背景图的窗口（has_bg_image=true），引导用户将内含 App 拖入 /Applications（无安装脚本，纯手动操作）。
- Step 2 (身份伪装/绕过): 内层 3 个 Mach-O 全部签名于同一 ad-hoc 身份 ATTActiveArmor-55554944e65abbc8b09b4ec1a8920b036767a03d，无证书、无公证，首次启动触发 Gatekeeper 拦截，[同族参考] 用『品牌安全软件』话术引导右键→打开 / 仍要打开完成绕过。
- Step 3 (诱骗界面与交互): 运行内层可执行文件，main 通过 system() 调起 osascript，弹出仿系统密码框索取登录密码 [同族参考]；此时前台无可疑窗口标题，符合伪装系统组件的观感。
- Step 4 (关键系统API/命令调用): 三个内层 Mach-O 的 LC_SYMTAB 均只导入 `_system`，即 shell 执行原语；实际命令（osascript display dialog hidden answer 等）被编译期加密，静态不可读 [同族参考]。
- Step 5 (窃密/持久化/外传): 取回密码后收集浏览器凭据与钥匙串条目打包外传；dmg_strings=[]、urls=[]，无明文域名，C2 不可静态直证 [同族参考]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- DMG 解包成功：status=ok、decompressed_bytes=1,816,576、has_bg_image=true（背景图拖拽安装的视觉诱骗载体）
- 内层 3 个 Mach-O（x86_64×2、arm64）全部同一签名 ATTActiveArmor-55554944e65abbc8b09b4ec1a8920b036767a03d，adhoc=true、certs=[]
- 每个内层 Mach-O 的导入符号仅为 `_system`，objc_classes/objc_methods 为空，frameworks 为空
- DMG 内 plists=[]、scripts=[]、dmg_strings=[]，无安装脚本与明文行为字符串，属纯手动拖拽投递

> **静态 vs 动态边界诚实声明**：DMG 背景图、无脚本拖拽安装与三个内层 Mach-O 的同签名 `_system` 入口均由字节/解包结构直接证实；弹窗原文与窃密外传流程因 zlib 压缩 + 编译期加密双重屏蔽无法纯静态读出，以 Odyssey 同族动态行为参考补齐并明确标注。
<!-- HARMONYOS_REPRO_END -->
