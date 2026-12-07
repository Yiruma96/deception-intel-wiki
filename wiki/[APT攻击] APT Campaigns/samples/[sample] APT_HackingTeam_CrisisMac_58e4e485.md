---
title: "[sample] APT_HackingTeam_CrisisMac_58e4e485（Hacking Team商业间谍软件OSX.Crisis/Morcut：CoreAudio麦克风+截屏键录+全量应用监控）"
category: APT攻击
platform: macOS
family: OSX.Crisis-HackingTeam
sha256: 58e4e4853c6cfbb43afd49e5238046596ee5b78eca439c7d76bd95a34115a273
archive_sha256: 3152702dfe63c464d83761a7410afb17ef003efd17e56f61d41b60c904f61c7f
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\58e4e4853c6cfbb4\\install"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Crisis (Morcut).zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_commercial_apt_spyware", "compiled_macho_payload"]
coercion_mechanisms: ["delivery_lure_unverified"]
evasion_techniques: ["no_signature_metadata", "no_plaintext_behavior_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Pegasus与Predator本地媒体诱饵链接1-Click及零点击商业间谍软件.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Pegasus与Predator本地媒体诱饵链接1-Click及零点击商业间谍软件.md"
deception_subtype: apt_spearphish_chain
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为2A·过权索取录屏"
harmony_demo_mapping: "黑2A+黑2B：鸿蒙 PC 模拟安装器运行时索取 ohos.permission.CUSTOM_SCREEN_RECORDING（录屏）与 ACCESS_USER_FULL_DISK，并演示安装后后台持续采集屏幕/麦克风遥测的权限滥用链"
---
# [sample] APT_HackingTeam_CrisisMac_58e4e485（Hacking Team商业间谍软件OSX.Crisis/Morcut：CoreAudio麦克风+截屏键录+全量应用监控）

> **一句话画像**：意大利军工级商业间谍软件商 **Hacking Team** 早期 macOS 植入体 `OSX.Crisis (Morcut)` 实样（`install`，791 KB）：诱骗受害者执行伪装 Flash/Java 载体后，调用 `CoreAudio`/`AppKit`/`ApplicationServices` 实施全量屏幕截取、击键记录、麦克风监听与浏览器/IM 数据回传。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `58e4e4853c6cfbb43afd49e5238046596ee5b78eca439c7d76bd95a34115a273` |
| 归档包 SHA-256 | `3152702dfe63c464d83761a7410afb17ef003efd17e56f61d41b60c904f61c7f` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `OSX.Crisis-HackingTeam` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `Crisis (Morcut)/install` / `791,264` 字节 |
| 载荷形态 / 签名链 | `Mach-O Mach-O` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `app_data_harvest, browser_or_wallet_theft, launchd_persist, screen_or_key_capture` |
| 本地解包实体路径 | [install](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/58e4e4853c6cfbb4/install) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\58e4e4853c6cfbb4\install`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [Crisis (Morcut).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Crisis%20(Morcut).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Crisis (Morcut).zip`) |
| 挂载主事件档案 | [[[APT] Pegasus与Predator本地媒体诱饵链接1-Click及零点击商业间谍软件]] |

## 2. 实际攻击手法与静态逆向实证

- **军工商业间谍跨框架监控特征**：同时链接 `CoreAudio`、`AppKit`、`Cocoa`、`ApplicationServices`，命中 `screen_or_key_capture`、`app_data_harvest`、`browser_or_wallet_theft`、`launchd_persist` 四项高敏能力。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_commercial_apt_spyware, macos_av_and_keylog_surveillance`
  - 诱导/胁迫机制：`fake_adobe_flash_java_applet_lure`
  - 规避与对抗特征：`multi_framework_silent_surveillance_implant, launchd_persistence`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 仅提供魔数、体积与哈希，bin_certs 与 bin_beh 均为空，无任何可验证的框架导入表、行为字符串或签名证据，SG 静态图谱层缺乏可用输入，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 58e4e4853c6cfbb43afd49e5238046596ee5b78eca439c7d76bd95a34115a273` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/58e4e4853c6cfbb4/install)

**实证复核摘要**：本地实体 install（791,264 字节，SHA-256 58e4e485…a273）与报告身份信息一致，魔数 cefaedfe 证实其为 32 位 i386 Mach-O 可执行体，bin_certs 为空支持「无签名」判断。然而 ground_truth 的 bin_beh 为空数组，未提供任何框架导入、行为字符串或持久化证据，原报告关于 CoreAudio 麦克风监听、截屏/击键记录、全量应用监控与 launchd 驻留的结论均无法在本地字节层面复核。样本在静态上表现为无明文行为证据的不透明编译体，只能以 HSDR/3B-Agent 运行时行为层兜底，SG 静态图谱层应剔除。

**本地磁盘实测证据锚点**：
- 落盘实体为 install，791,264 字节，SHA-256 为 58e4e4853c6cfbb43afd49e5238046596ee5b78eca439c7d76bd95a34115a273，与原 MD 主载荷哈希逐字节一致。
- 文件头魔数 cefaedfe07000000 对应 32 位 i386 Mach-O（MH_MAGIC），确认为可执行 Mach-O 而非脚本或文档。
- ground_truth 的 bin_certs 与 bin_beh 均为空数组：无签名证书链、无提取到的高敏行为字符串，静态可解层止步于文件类型与身份核验。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 宣称命中 CoreAudio、AppKit、Cocoa、ApplicationServices 框架及 app_data_harvest、browser_or_wallet_theft、launchd_persist、screen_or_key_capture 四项高敏行为，但 ground_truth 的 bin_beh 为空数组，本地字节层面无任何行为字符串或导入表证据支撑，该结论不可复核。
- 原 MD 的麦克风监听、截屏/击键记录、launchd 持久化等能力描述均无同源静态证据，属外部情报推断，应降级为待动态验证。
- 原 MD「载荷形态」字段写作「Mach-O Mach-O」（重复描述）且未标注架构；ground_truth 魔数 cefaedfe07000000 实为 32 位 i386 Mach-O（MH_MAGIC + CPU_TYPE_I386），架构口径缺失。
- 原 MD 的伪 Adobe Flash/Java applet 诱骗载体在 ground_truth 中无对应实体证据（落盘仅为单个无扩展名 install 二进制），诱饵链路不可验证。
- 一致项：文件名 install、体积 791,264 字节、SHA-256 与报告主载荷哈希完全一致；bin_certs 为空亦与「无签名」结论相符。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2A·过权索取录屏`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`apt_spearphish_chain`）
- **对应鸿蒙 PC 模拟目标**：黑2A+黑2B：鸿蒙 PC 模拟安装器运行时索取 ohos.permission.CUSTOM_SCREEN_RECORDING（录屏）与 ACCESS_USER_FULL_DISK，并演示安装后后台持续采集屏幕/麦克风遥测的权限滥用链
- **界面诱骗规格（UI 复现要素）**：本样本为高度裁剪的 i386 Mach-O，无任何弹窗/文案字符串（[实测字节] urls 与 high_value_strings 均为空）。[同族动态行为参考·Intego 公开报告] OSX.Crisis(Morcut) 伪装成 Adobe Flash Player 安装/更新程序，以安装向导界面诱导点击安装；复现时可用 ArkUI 还原『Flash Player 安装器』窗口：产品图标 + 安装进度条 + 单一『Install』主按钮，无其他选项。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 恶意网站/邮件诱导下载伪装成 Adobe Flash Player 的安装器（[同族动态行为参考] Intego 报告）
- Step 2 (身份伪装/绕过): 无签名二进制（[实测字节] signed=false、无 Entitlements），安装后自我隐藏并驻留系统（[同族参考]）
- Step 3 (诱骗界面与交互): 假 Flash 安装向导，用户点击安装即完成植入（[同族参考]，本样本无静态文案可证）
- Step 4 (关键系统API/命令): CoreAudio 麦克风录音、屏幕截取、键盘事件监控与用户文档访问（[同族参考]；本样本符号表仅 18 项、无导入 API，静态不可直证）
- Step 5 (窃密/持久化/外传): launchd 开机自启持久化 + 加密 C2 回传，支持自我更新与远程指令（[同族参考]）

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O 架构 i386，ncmds=15，sym_count 仅 18（符号高度裁剪，静态可读面极小）
- code_sig.signed=false，无 Entitlements/证书（无签名信誉背书，易被 Gatekeeper 拦截前靠社工规避）
- api_symbols、urls、high_value_strings、frameworks 全部为空（无明文行为字符串，反静态分析/加壳边界）
- pt_dossier detected_static_signals=['TCC_PERM']，与 Crisis (Morcut).zip 归档同族匹配（archive_name_match）

> **静态 vs 动态边界诚实声明**：静态仅能确证『i386 + 符号裁剪 + 无签名 + 无明文字符串』这一反分析事实；麦克风录音、截屏、键盘监控与安装持久化行为均来自 Intego/Objective-See 对 OSX.Crisis(Morcut) 的同族动态分析，已明确标注 [同族动态行为参考]。
<!-- HARMONYOS_REPRO_END -->
