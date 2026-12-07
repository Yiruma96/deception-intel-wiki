---
title: "[sample] MacStealer_CloudflarePagesDMG_11110a44（1.07MB macOS DMG载体滥用Cloudflare Pages合法云托管拉取窃密载荷）"
category: 密码框诱导
platform: macOS
family: MacStealer-CFPagesDMG
sha256: 4073d22b2f894a68f4dd3f9cebb367d518e4a24e30f7ce8be849e6a355066a22
archive_sha256: 4073d22b2f894a68f4dd3f9cebb367d518e4a24e30f7ce8be849e6a355066a22
first_seen: Historical/LocalPool
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.zip"
attack_surface: ["macos_dmg_installer_lure", "remote_stage2_payload_fetch"]
coercion_mechanisms: ["no_verified_ui_coercion"]
evasion_techniques: ["cloudflare_pages_legitimate_hosting", "compressed_dmg_container", "curl_stage2_silent_fetch"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-CFPagesDMG]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: local_macos_mb
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI 假系统密码框：弹窗伪装 macOS 系统验证/钥匙串授权界面，索取用户登录密码并回传外传；外层用「DMG 假安装背景图 + 拖拽安装」投递壳复刻 Cloudflare Pages 分发路径，远程阶段二拉取在演示环境用本地 mock 服务替代（对应 ohos：ArkUI 自绘系统弹窗 + 侧载应用安装演示，非权限类）"
---
# [sample] MacStealer_CloudflarePagesDMG_11110a44（1.07MB macOS DMG载体滥用Cloudflare Pages合法云托管拉取窃密载荷）

> **一句话核心结论**：1.07 MB 真实在野 macOS `.dmg` 磁盘映像载体，将二阶段窃密下载端点托管于高信誉合法静态云服务 `*.pages[.]dev`（Cloudflare Pages），规避传统域名黑名单并在挂载运行后触发后续密码框与钥匙串窃取。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `4073d22b2f894a68f4dd3f9cebb367d518e4a24e30f7ce8be849e6a355066a22` |
| 归档包 SHA-256 / 体积 | `4073d22b2f894a68f4dd3f9cebb367d518e4a24e30f7ce8be849e6a355066a22` / `1,072,152` 字节（含 `1` 项） |
| 威胁家族 / 平台 / 来源池 | **MacStealer-CFPagesDMG** / macOS / `MalwareBazaar_LocalMac` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 滥用Azure Blob与AWS S3及Cloudflare Pages合法云存储托管钓鱼登录页]] |
| 归档内核心路径 | `11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.dmg` |

| 静态命中行为特征 | `remote_stage_fetch` |
| 本地实体归档路径（密码 `infected`） | [11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **合法云平台滥用抗封禁**：静态提取出硬编码外联端点 `hxxps://tbgd7je99khvxjp6aciuqe0dewnjy2ldkihnqee6yebgom4t[.]pages[.]dev/4mjYQAKcQPICNJ5qGSWnmoy1WKNQ26N`，利用随机 48 位子域托管于 Cloudflare 官方 `pages.dev` 域名之下，使基于主域信誉的网关策略失效。
- **DMG 视觉诱导载体特征**：以 1.07 MB 紧凑 `.dmg` 镜像封装（典型 macOS 窃密器用于挂载自定义背景指引图、诱导用户将图标拖入 Terminal 或右键打开以绕过 Gatekeeper 拦截的标准形态）。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | DMG 镜像内嵌无合法公证脚本/载荷且指向高熵随机子域 `pages[.]dev` 远程拉取链路 | **直接命中** |
| `HSDR` | 监测挂载 `/Volumes/*` 目录下启动的进程向 `pages[.]dev` 拉取代码并执行假密码弹窗 | **直接命中** |
| `3B-Agent` | 对挂载 DMG 窗口中出现“右键打开/拖入终端”视觉指引与后续假系统密码框进行多模态阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_dmg_installer_lure`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`dmg_drag_or_right_click_gatekeeper_bypass`
- **对抗规避手法（`evasion_techniques`）**：`cloudflare_pages_legitimate_hosting`, `dmg_container_obfuscation`, `remote_stage_fetch`
- **可解决分层（`solvable_layers`）**：`HSDR`, `SG`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 归档内 DMG 首字节为 78 DA（zlib 压缩流），ground_truth 未解包出 APFS/HFS+ 文件系统、Mach-O 或脚本明文，SG 静态层缺少字节级判定条件，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 4073d22b2f894a68f4dd3f9cebb367d518e4a24e30f7ce8be849e6a355066a22` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.zip)

**实证复核摘要**：本地实测确认该样本为 1.07 MB ZIP，内仅含单个 1,110,874 字节 DMG；DMG 首字节为 78 DA，属 zlib 压缩流，未解包出文件系统或 Mach-O，静态可分析面受限。原始字节可稳定提取 Cloudflare Pages 二阶段端点及 nohup curl -s 静默拉取命令，行为边界指向投递器而非可验证的密码框 UI。ground_truth 中不存在 osascript/SwiftUI 假密码弹窗、网页登录框或银行覆盖层证据，故按目录口径重分类为静默窃密投递子类。其二阶段载荷内容与最终窃密行为因容器未解包而无法确认，静态结论仅限行为边界。

**本地磁盘实测证据锚点**：
- 归档 ZIP 实测 1,072,152 字节（SHA-256 4073d22b…），仅含 1 个成员 11110a44….dmg（1,110,874 字节，SHA-256 11110a44…）。
- 该 DMG 文件头为 78 DA（zlib 压缩流），is_macho/is_pe/is_script 均为 false，未解包出文件系统、Mach-O 或脚本。
- DMG 原始字节中提取到硬编码二阶段端点 hxxps://tbgd7je99khvxjp6aciuqe0dewnjy2ldkihnqee6yebgom4t[.]pages[.]dev/4mjYQAKcQPICNJ5qGSWnmoy1WKNQ26NuqUnm53EjQtFHaaBQ8SZEgzOVaiFV4bQasYr4J，并命中 nohup curl -s 同一端点的静默拉取行为串。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将 macos_fake_password_dialog_chain 及「挂载运行后触发密码框与钥匙串窃取」写成已证事实，但 ground_truth 仅提取到 Cloudflare Pages 端点与 nohup curl -s 行为串，无任何假密码弹窗/osascript/SwiftUI/Keychain 明文证据，属未经字节验证的行为外推。
- 原 MD 的 solvable_layers 含 SG，与实测不符：DMG 为 78 DA zlib 压缩流且未解包出文件系统或可执行体，SG 静态层不具备判定条件。
- 原 MD 的「MacStealer」家族名与密钥窃取定性缺乏 ground_truth 中的家族指纹/配置佐证，实测仅能确证为经 Cloudflare Pages 拉取二阶段的 DMG 投递器。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI 假系统密码框：弹窗伪装 macOS 系统验证/钥匙串授权界面，索取用户登录密码并回传外传；外层用「DMG 假安装背景图 + 拖拽安装」投递壳复刻 Cloudflare Pages 分发路径，远程阶段二拉取在演示环境用本地 mock 服务替代（对应 ohos：ArkUI 自绘系统弹窗 + 侧载应用安装演示，非权限类）
- **界面诱骗规格（UI 复现要素）**：【投递壳·实测字节】DMG 解包成功且 has_bg_image=true，解压后约 2.2MB，符合图形化假安装器「背景图 + 拖拽 App 到 Applications」版式（具体图标与挂载窗文字未能从 dmg_strings 解出，因该字段为空）。【假密码弹窗·同族参考·典型范式，非本样本静态直出】载体为系统原生 osascript `display dialog … with hidden answer`（或 NSAlert + 掩码输入框），窗口图标伪装系统锁形/系统设置图标；标题范式「macOS 需要验证」，正文范式「请输入您的登录密码以继续安装/更新」，输入框掩码显示，按钮「好 / 取消」。以上弹窗文案与图标为 MacStealer/AMOS 系家族典型范式，同事 1:1 复刻前需动态沙箱逐字核对后方可作为基准文案。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 攻击者将 1.07MB DMG 托管在 Cloudflare Pages 合法静态页面做下载分发（现有 MD 研判；deep_gt 未解出任何 URL/域名明文，属纯离线载体分析），zip 内唯一成员即以 sha256 命名的 .dmg。
- Step 2 (身份伪装/绕过): DMG 为带背景图的图形化安装器外壳（has_bg_image=true 实测），诱导用户双击挂载并按版式把 App 拖入 /Applications；借 Cloudflare Pages 可信域名与合法 DMG 格式规避静态信誉检测（同族动态参考）。
- Step 3 (诱骗界面与交互): 首次运行后由远程阶段二弹出伪装系统身份的密码框（osascript/NSAlert 掩码输入）[同族动态行为参考]；静态载体内无内层 Mach-O/脚本/plist（inner_machos/scripts/plists 均为空），弹窗字节不存在于本 DMG，需沙箱运行阶段二才能还原弹窗原文。
- Step 4 (关键系统API/命令调用): 阶段二（家族典型）经 curl/osascript 等系统自带工具静默拉取并驱动弹窗；MD 记录的 curl_stage2_silent_fetch 未获 dmg_strings 明文佐证，属待动态验证项 [同族参考]。
- Step 5 (窃密/持久化/外传): 用户输入的登录密码被用于解密钥匙串并窃取浏览器凭据/Cookie/加密货币钱包，打包回传 C2，并择机写 LaunchAgent 持久化 [同族动态行为参考]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- dmg 解包 status=ok，decompressed_bytes=2,205,696，dmg.has_bg_image=true（带背景图的图形化安装壳）
- dmg.inner_machos=[]、dmg.plists=[]、dmg.scripts=[]、dmg.dmg_strings=[] 且 macho=null：静态字节内无内层可执行体/Info.plist/脚本/任何明文串
- zip_members 仅含单文件 11110a44…ab554.dmg；样本 sha256=4073d22b2f894a68f4dd3f9cebb367d518e4a24e30f7ce8be849e6a355066a22，size=1,072,152 B

> **静态 vs 动态边界诚实声明**：静态侧仅字节级证实了 DMG 外壳（含背景图、解压 2.2MB）与「载体内无 Mach-O/脚本/明文」这一事实；假系统密码弹窗、阶段二 curl 拉取与窃密外传均无法从本 DMG 静态直出，系依据 MacStealer/AMOS 家族已知动态行为以 [同族动态行为参考] 补全，需动态沙箱运行阶段二后逐字核实。归位「密码框诱导」依据家族标注与同族已知假密码框行为，而非本地字节实证，特此声明。
<!-- HARMONYOS_REPRO_END -->
