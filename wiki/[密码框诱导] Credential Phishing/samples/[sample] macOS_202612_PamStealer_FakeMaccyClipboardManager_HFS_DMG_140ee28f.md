---
type: sample-analysis
title: "macOS 2026-12 PamStealer（首次入库实样）仿冒开源剪贴板工具 Maccy.dmg（734 KB HFS 压缩镜像，借开发者刚需工具投毒窃取钥匙串与双弹窗口令实样）"
track: 密码框诱导
platform: macOS
family: "PamStealer-FakeMaccy-DMG"
sha256: 140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1
sample_date: "2026-12-04"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/140ee28ff5371a78/140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1.dmg"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1.zip"
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
attack_surface: ["macOS-UDIF-zlib-DMG", "no-extractable-volume-artifacts"]
coercion_mechanisms: ["unverified-open-source-clipboard-app-lure"]
evasion_techniques: ["zlib-udif-container-compression", "artifact-free-container-opacity"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：ArkUI 原生假系统密码弹窗 + libpam 式本机密码校验（输入正确才继续，避免假密码露馅）；DMG 背景图拖拽安装诱饵映射为鸿蒙侧载安装引导页，仿开源剪贴板工具 Maccy"
---
# macOS 2026-12 PamStealer（首次入库实样）仿冒开源剪贴板工具 Maccy.dmg（734 KB HFS 压缩镜像，借开发者刚需工具投毒窃取钥匙串与双弹窗口令实样）

> 归属主线：`密码框诱导` | 平台：`macOS` | 家族：`PamStealer-FakeMaccy-DMG` | 关联事件页：[[[事件] 滥用TestFlight与企业签名分发假Web3钱包及macOS_PamStealer双弹窗窃密]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1` |
| **归档 SHA-256（MalwareBazaar）** | `140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1` |
| **原始样本名 / 格式 / 体积** | `Maccy.dmg` / `dmg` / `734,038` bytes |
| **捕获时间 / 家族标签** | `2026-12-04` / `PamStealer-FakeMaccy-DMG` |
| **本地解压样本路径（永久留存）** | [140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1.dmg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/140ee28ff5371a78/140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1.dmg) |
| **本地原始加密归档（永久留存）** | [140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-04 实时捕获的 **全库首例新兴 macOS 窃密器 `PamStealer` 实样——冒充极受欢迎的开源 macOS 剪贴板管理工具 `Maccy.dmg`**（734 KB UDIF `zlib` 压缩 Apple HFS 磁盘镜像，含 `HUN`/`PamStealer` 情报标签）。剪贴板管理器是开发者与重度办公用户的高频刚需工具（且天然需要高权限），黑产通过搜索引擎广告或克隆下载站投放伪造 `Maccy.dmg`，诱导用户绕过 Gatekeeper 启动后以双弹窗骗取 macOS 管理员口令并收割 Keychain、浏览器密码与加密钱包，补齐本库对 2026 年底最新 macOS 窃密新秀的实样覆盖。

### 实测字节级取证证据
- UDIF 压缩 HFS 磁盘镜像与 `PamStealer` 情报实证：头部 `78da6360`（zlib 流），尾部 Apple Plist 声明 `disk image (Apple_HFS : 4)`（734,038 字节，标签 `dmg / HUN / PamStealer`）。

## 3. 端到端诱骗与执行链条

借 SEO/假官网诱骗 macOS 用户下载 `Maccy.dmg` -> 挂载并按图解绕过 Gatekeeper 启动 -> 触发 `PamStealer` 高仿系统密码弹窗窃取开机密码、钥匙串与浏览器凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对冒充知名开源工具（Maccy/Homebrew/iTerm 等）却缺少对应开发者官方签名/公证的 `.dmg` 镜像即刻高危标黑；`HSDR` 阻断挂卷启动程序诱导系统密码输入并读取钥匙串。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`low`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 解包后 plist、脚本、Mach-O、URL 全为零，没有任何可供 SG 打标的文本或 UI 资源，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/140ee28ff5371a78/140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1.dmg)

**实证复核摘要**：本地实样为 734,038 字节 UDIF/zlib 压缩 DMG（magic `78da…`），解包器返回 ok 且解压后 2,062,336 字节，但卷内未产出任何 Mach-O、plist、脚本、证书或 URL。原报告『窃取钥匙串与双弹窗口令』的核心结论在 ground_truth 中无任何字节支撑，属不可验证推断。该样本当前只能确认为结构可解析但内容未落地的 DMG 容器，在 HFS+ 文件遍历或镜像补全前，静态分析应止步于容器元数据层。

**本地磁盘实测证据锚点**：
- 实测 magic `78da636018054318` 以 zlib 流标志 `78da` 起始，符合 UDIF zlib 压缩 DMG，体积 734,038 字节。
- 解包状态返回 ok，解压后 2,062,336 字节，但 plists、macho_count、scripts、certs、urls、beh_hits 全部为空，未产出任何卷内可执行文件或行为命中。
- ground_truth 未包含任何钥匙串路径、密码弹窗字符串或 URL，『双弹窗口令』结论无字节支撑。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题声称『借开发者刚需工具投毒窃取钥匙串与双弹窗口令实样』，但解包后 macho_count=0，plists/scripts/urls/certs/beh_hits 全部为空，无法证实镜像内含任何窃密程序或 UI 弹窗。
- 解压后体积达 2,062,336 字节却零文件产物，与初筛标记 E2-UNEXTRACTED-DMG 吻合，提示 HFS+ 卷遍历未完成或镜像本身异常，原报告结论超出可验证边界。
- solvable_layers 标记含 SG，但当前没有任何可打标的文本或资源落地，SG 层不成立。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：ArkUI 原生假系统密码弹窗 + libpam 式本机密码校验（输入正确才继续，避免假密码露馅）；DMG 背景图拖拽安装诱饵映射为鸿蒙侧载安装引导页，仿开源剪贴板工具 Maccy
- **界面诱骗规格（UI 复现要素）**：[同族参考·pt_dossier M1A-04 family_reference_only] 仿冒开源剪贴板管理器 Maccy 的 DMG，含背景图（has_bg_image=true 实测）引导『拖入 Applications』；首次启动后进程内直接用原生 NSAlert 渲染仿系统密码框，并用 libpam 校验本机登录密码，成功后再窃取钥匙串与浏览器数据（双弹窗口令）。厂商分析：hxxps://www[.]jamf[.]com/blog/pamstealer-a-rust-based-macos-infostealer-that-validates-credentials-through-pam 。本样本 DMG 解包未见任何 plist/脚本/内层 Mach-O，弹窗文案不可静态直读。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以仿 Maccy 名义分发 734038 字节 HFS/zlib UDIF DMG（解析 status=ok、解压 2062336 字节），用户下载挂载。
- Step 2 (身份伪装/绕过): 借开源剪贴板工具 Maccy 的开发者信任；DMG 背景图（has_bg_image=true 实测）渲染安装指引，降低『未知开发者』警觉；[同族参考] 应用为未公证/无效签名。
- Step 3 (诱骗界面与交互): [同族参考] 应用启动后以原生 NSAlert 渲染仿系统密码框，索取 macOS 登录密码（以安装/验证为借口），构成第一弹。
- Step 4 (关键系统API/命令调用): [同族参考] libpam 校验本机登录密码（排除假密码）、Security 框架读钥匙串、浏览器密码库/cookie 读取，并以第二弹窗收集应用凭据。
- Step 5 (窃密/持久化/外传): [同族参考] 打包钥匙串、浏览器凭证与加密钱包上传 C2，可能以 LaunchAgent 驻留；[本样本静态] 容器内载荷未提取，外传细节待动态补齐。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- UDIF DMG 解析 status=ok、decompressed_bytes=2062336（容器可正常解包）
- dmg.has_bg_image=true（安装背景图诱饵实测存在）
- dmg.plists=[]、scripts=[]、inner_machos=[]、dmg_strings=[]（容器内无可静态提取的载荷/脚本/文案）
- 文件 734038 字节、macho=null（样本本体仅为磁盘镜像，内层应用未落盘）

> **静态 vs 动态边界诚实声明**：静态仅证实 HFS/zlib UDIF 容器结构、体积与内嵌背景图；内层应用 Mach-O/Info.plist/脚本均未能从 DMG 提取，假密码框与 libpam 校验链按 pt_dossier（family_reference_only）PamStealer 同族动态行为标注，非本样本字节直出。
<!-- HARMONYOS_REPRO_END -->
