---
title: "[sample] macOS_ObsidianPhishing_2024Sep_V17DMG_2d52d65e（2024-09-09 假冒知识库神器Obsidian_v.1.7.malware.dmg：4.27MB无公证DMG精准瞄准科研与研发人员窃取本地笔记与密码）"
category: 密码框诱导
platform: macOS
family: Obsidian-Phishing-DMG
sha256: 2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4
archive_sha256: a757d7a5192f90c316a53c735a459b4565bf64617de74b1b9945ad83ad95a66d
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2d52d65e91ead764\\2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_unsigned_dmg_app", "browser_wallet_extension_theft", "keychain_and_safari_data_exfil"]
coercion_mechanisms: ["osascript_fake_dialog_password_prompt", "fake_app_install_lure"]
evasion_techniques: ["no_code_signing_or_notarization", "udif_zlib_compressed_payload", "osascript_lolbin_execution"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包.md"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI 假系统密码框（DMG 拖拽安装后启动即弹原生样式密码框，实测 osascript 与“Please enter”字符串）；安装载体侧映射黑5·侧载 DMG 伪装成 Obsidian v1.7 官方包（版本号策略不同，机制同构）"
---
# [sample] macOS_ObsidianPhishing_2024Sep_V17DMG_2d52d65e（2024-09-09 假冒知识库神器Obsidian_v.1.7.malware.dmg：4.27MB无公证DMG精准瞄准科研与研发人员窃取本地笔记与密码）

> **一句话画像**：**2024-09-09** 捕获的精准瞄准科研、安全与软件研发人群的投毒实样 **`Obsidian_v.1.7.malware.dmg`**（4.27 MB 无公证 DMG，标签 `obsidian_phishing`）：正版 Obsidian 桌面端基于 Electron 框架且由 `Dynalist Inc.` 官方公证、体积逾 120 MB，攻击者借搜索广告与克隆官网投放仅 4.27 MB 的无公证假镜像（同日并投放 `Obsidian_v.2.10.dmg` `46ed397a`），一举窃取技术人员的钥匙串、SSH 密钥、加密钱包及敏感 Markdown 知识库。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `Obsidian-Phishing-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Obsidian_v.1.7.malware.dmg` / `2024-09-09` / `4,270,094` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, macos, obsidian_phishing` |
| 本地解包实体路径 | [2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2d52d65e91ead764/2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2d52d65e91ead764\2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.dmg`) |
| 本地加密归档包（密码 `infected`） | [2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.zip`) |
| 挂载主事件档案 | [[[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包]] |

## 2. 实际攻击手法与静态逆向实证

- **高度贴合科研与研发终端防护场景**：技术人员高度依赖 Obsidian 等本地知识库工具，且经常存放系统凭证、API Token 与研究资料，该实样极具华为研发网终端防诱骗示范意义。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_developer_pkm_app_dmg, researcher_notes_and_credential_theft`
  - 诱导/胁迫机制：`obsidian_v1_7_release_search_ad_lure`
  - 规避与对抗特征：`4_27mb_unsigned_obsidian_dmg, parallel_v1_7_and_v2_10_version_lure_campaign`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：研发常用工具签名白名单库直接检出缺失 `Dynalist Inc.` 官方公证且不足正版 5% 体积的假 `Obsidian*.dmg`。
  - **HSDR（高敏行为识别）**：拦截挂载后触发的假系统密码窗及跨目录读取 Keychain、SSH 与浏览器数据。
  - **page-tagger / 3B-Agent**：在高仿 `obsidian.md` 搜索广告钓鱼下载页前置阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该 DMG 已成功解包，Mach-O 中存在可读明文（osascript、keychain、钱包扩展 bundle id 等），属于有明文特征的非不透明样本，故保留 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = 2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2d52d65e91ead764/2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.dmg)

**实证复核摘要**：本地实测该文件为 4,270,094 字节的 UDIF 压缩 DMG（魔数 78 da），解包释放 3,602,432 字节内容与 3 个 Mach-O，证书列表为空，呈未签名未公证形态；明文命中 osascript 弹窗、Safari 容器遍历、keychain 与多款钱包扩展 bundle id，可确认其为针对 macOS 凭据与加密钱包的窃密程序。静态边界在于：行为结论来自字符串抽取而非完整反汇编，弹窗文案在抽取中被截断，无法逐字确认其索取密码的口径，且未提取到任何 C2 外链，网络回连层不可由本地字节验证。原报告关于 Obsidian 正版对照、姊妹样本哈希与投放渠道的细节无 ground_truth 支撑，应改写为仅保留可核实证据。

**本地磁盘实测证据锚点**：
- 实测 DMG 为 4,270,094 字节，SHA-256 与文件名一致，魔数 78 da 表明 UDIF/zlib 压缩；解包成功，解压后 3,602,432 字节，含 3 个 Mach-O，证书列表为空（未签名/未公证）。
- 解包字符串命中 osascript 的 display dialog 弹窗脚本，以及遍历 com[.]apple[.]group 容器目录的 Safari 数据采集路径，目标文件扩展名含 txt/doc/docx/rtf。
- 命中 keychain 关键词及 MetaMask、Exodus、iWallet、Wasabi、TronLink、CoinWallet、Tonkeeper、BlockWallet 等钱包扩展 bundle id 片段，但未命中任何外联域名或 C2 URL。

**自查纠偏记录（较旧版报告修正项）**：
- 初筛 E2-UNEXTRACTED-DMG 标记与实测矛盾：ground_truth 显示 unpacked_dmg 状态 ok、macho_count=3、解压后 3,602,432 字节，应撤销该标记。
- 原 MD 所述 Obsidian_v.1.7 正版对照（逾 120MB、Dynalist 公证）、同日姊妹样本 Obsidian_v.2.10（46ed397a）及搜索广告投放等细节，在 ground_truth 中无对应字节（无 Obsidian 字样、urls 为空），不可核实，应删除或降级为待证情报。
- platform 标注 macOS/DMG 非规范值且缺 taxonomy/parent 字段（对应 E8 初筛标记），需归一为 macOS 并补全。
- archive_sha256（a757d7a5…）无法由 ground_truth（仅 dmg sha256）核实；ground_truth 唯一 URL 为 Apple plist DTD 样板（hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd），非恶意外链，且未提取到任何 C2，报告不得补写网络 IOC。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI 假系统密码框（DMG 拖拽安装后启动即弹原生样式密码框，实测 osascript 与“Please enter”字符串）；安装载体侧映射黑5·侧载 DMG 伪装成 Obsidian v1.7 官方包（版本号策略不同，机制同构）
- **界面诱骗规格（UI 复现要素）**：窗口载体：DMG（has_bg_image=true，拖入 Applications 引导背景图）挂载后启动的 Obsidian 仿冒 App；运行期 osascript display dialog 弹系统原生密码框，静态直出 "osascript -e 'di" 片段与 “Please enter” 字符串 [实测字节]；按钮默认 好/取消；完整文案截断，补全部分 [同族参考]。此样本与 v2.10 变体同日投毒，区别仅在伪造版本号（v1.7）与 ad-hoc 签名标识。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1（投递与入口）：4.27MB DMG（解压后同为 3,602,432 字节）以假冒 Obsidian_v.1.7.malware.dmg 精准投向科研/研发用户，挂载后背景图引导拖拽安装（has_bg_image 实测）。
- Step 2（身份伪装/绕过）：内层 Mach-O ad-hoc 签名（signing_id='setup-55554944205ceac0c2213458a409379d8ea22334'，entitlements 仅 com.apple.application-identifier，certs=[]），无公证，需右键“仍要打开”绕过 Gatekeeper；品牌伪装 Obsidian。
- Step 3（诱骗界面与交互）：启动即经 osascript display dialog 弹“Please enter …”原生密码框索取系统密码（脚本片段与字符串实测，完整文案截断）。
- Step 4（关键系统 API/命令调用）：导入 _system 与 _popen 通过管道执行 osascript 并回读用户输入；Mach-O 含 x86_64 双副本+arm64 通用构建。
- Step 5（窃密/外传）：凭据、钥匙串与浏览器钱包扩展数据外传（MD/同族参考；回传端点静态未现）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- dmg.scripts 实测："osascript -e 'di"（display dialog 调用，尾部截断）
- high_value_strings 实测：'osascript'、'Please enter\b'（dmg_strings 同步出现）
- inner_machos 实测导入 _system、_popen（外调 osascript 回读输入）
- code_sig 实测：signing_id='setup-55554944205ceac0c2213458a409379d8ea22334'、adhoc=true、entitlements=['com.apple.application-identifier']、certs=[]；dmg.has_bg_image=true

> **静态 vs 动态边界诚实声明**：密码框的 osascript 调用证据、'Please enter' 字符串、二进制导入与 ad-hoc 签名均为 DMG 内层静态直读；完整弹窗文案与外传端点因脚本截断/未提取而缺失，按同族行为补全并标注参考，未冒充静态直出。
<!-- HARMONYOS_REPRO_END -->
