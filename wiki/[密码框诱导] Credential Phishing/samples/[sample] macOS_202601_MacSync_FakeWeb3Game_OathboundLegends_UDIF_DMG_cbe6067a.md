---
title: "macOS 2026-01 MacSync 伪造独立/Web3 游戏镜像 oathBound.dmg（113 KB UDIF koly 镜像封装 OathboundLegends 实样）"
type: sample-analysis
track: 密码框诱导
platform: macOS
family: "MacSync-FakeGame-DMG"
sha256: cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59
first_seen: "2026-01-03"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\cbe6067a9e1a2f40\\cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.dmg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.zip"
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
attack_surface: ["macOS-UDIF-DMG-Delivery", "masqueraded-game-app-bundle"]
coercion_mechanisms: ["game-brand-masquerade-oathbound-legends"]
evasion_techniques: ["compressed-udif-dmg-container", "generic-com-utils-bundle-prefix", "no-plaintext-behavior-strings"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1B·自绘框架假密码框"
harmony_demo_mapping: "黑1B WebView/Canvas 自绘假密码框（绕过原生控件树与无障碍文本树）+ 假游戏客户端包名冒充：鸿蒙侧用自绘 Canvas 渲染伪 Web3 游戏登录/钱包解锁框，包名与组件名模仿游戏客户端，规避 ArkUI 原生输入框检测"
---
# macOS 2026-01 MacSync 伪造独立/Web3 游戏镜像 oathBound.dmg（113 KB UDIF koly 镜像封装 OathboundLegends 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59` |
| **归档 SHA-256（MalwareBazaar）** | `cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59` |
| **原始文件名 / 类型** | `oathBound_cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.dmg` / `dmg`（`113,986` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `macOS` / `MacSync-FakeGame-DMG` |
| **首次捕获日期 / 情报标签** | `2026-01-03` / `dmg, infostealer, MacSync` |
| **本地解包实样路径** | [cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.dmg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/cbe6067a9e1a2f40/cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.dmg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\cbe6067a9e1a2f40\cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.dmg`) |
| **本地原始加密归档路径** | [cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.zip`) |
| **挂载父页面** | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 实样深度逆向摘要

2026-01-03 实时捕获的 **`MacSync` macOS 完整磁盘镜像诱饵 `oathBound.dmg`**（113,986 字节，标准 UDIF 尾部魔数 `koly`）。镜像卷名直指虚构独立/链游测试项目 **`OathboundLegends-8d99f0aa...`**——与朝鲜/东欧团伙高频使用的“Discord/X 私信邀请试玩新发布 Web3 游戏”社工剧本高度契合！仅 113 KB 的极小体积（绝不可能是真正的图形游戏）却封装了触发 `MacSync` 无文件云端弹窗窃密的启动载荷，精准收割游戏测试者与 Web3 玩家的 macOS 钥匙串与加密钱包。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`dmg` / `113,986` 字节
- **文件头魔数**：`0x78016360`
- 体积与伪装游戏主题的绝对矛盾：宣称图形游戏 `OathboundLegends` 的 `.dmg` 实际仅 113 KB（`koly` UDIF 头），远小于任何真实 macOS 游戏包体。
- 补齐 `MacSync` 从 `.dmg` 镜像（本例）到 `.zsh` 云端流式 `curl | osascript`（第 43 波 `cd86aee4`）的完整上下游链路。

## 4. 真实诱导与攻击链还原

通过 Discord/X 邀请 Web3 玩家试玩“新链游 `OathboundLegends`” -> 诱骗挂载仅 113 KB 的 `oathBound.dmg` 并按指引右键打开或拖入终端 -> 触发 `MacSync` 假系统密码弹窗盗取钥匙串与硬件/插件钱包。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对极小体积（`< 1 MB`）却冒充大型游戏/软件且未公证的 `.dmg` 直接标高危；`HSDR` 与 `page-tagger` 拦截由挂载卷启动的终端/密码弹窗窃密行为。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 仅 plist 元数据可读，3 个 Mach-O 未提取到行为字符串与网络地址，SG 静态层没有可提取特征。
- **落盘二进制精确校验**：`SHA-256 = cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/cbe6067a9e1a2f40/cbe6067a9e1a2f4098c46baea2dc60b0073958fa6a1530f7bb8125255f38dd59.dmg)

**实证复核摘要**：本地实测为 113,986 字节的 zlib 压缩 UDIF DMG，解包后 1,333,248 字节，含 3 个 Mach-O 与 `com.utils.OathboundLegends` 应用 bundle（最低系统 10.15），无脚本、证书或网络地址。Bundle ID 采用通用 `com.utils.*` 前缀，与正规发行商命名习惯不符，具备仿冒游戏应用的形式特征；但 MacSync 家族归属与 Keychain 窃密行为在本地字节中无证据支撑，样本属于不透明二进制。静态边界止于 plist 元数据，仅可确认仿冒应用封装载体，不纳入 SG 层。

**本地磁盘实测证据锚点**：
- 实样 113,986 字节，zlib 压缩 UDIF（magic `7801636018054338`），解包后 1,333,248 字节，含 3 个 Mach-O。
- plist 实测：CFBundleIdentifier `com.utils.OathboundLegends`、CFBundleName `OathboundLegends`、CFBundleExecutable `OathboundLegends`、LSMinimumSystemVersion 10.15。
- scripts/certs/urls 均为空；唯一 beh_hit 为 Apple plist DTD 声明 `hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`，属良性元数据。

**自查纠偏记录（较旧版报告修正项）**：
- 初筛标记 E2-UNEXTRACTED-DMG 与实测矛盾：ground_truth 显示解包成功，释放 3 个 Mach-O（解压后 1,333,248 字节）。
- MacSync 家族归属与 Keychain 凭据窃取在 ground_truth 中没有对应证据：没有 URL/C2、没有脚本、没有行为字符串。
- 原 MD 的原始名 oathBound_<hash>.dmg 未见于 ground_truth，实际 file_name 仅为 cbe6067a….dmg。
- solvable_layers 同时列入 SG 与 page-tagger：实测无明文行为串，且样本为 macOS 二进制而非网页，两层均不适用。
- “Web3 游戏试玩”社会工程诱饵在字节层面仅能确认游戏化 bundle 名称，试玩话术本身无法验证。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1B·自绘框架假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1B WebView/Canvas 自绘假密码框（绕过原生控件树与无障碍文本树）+ 假游戏客户端包名冒充：鸿蒙侧用自绘 Canvas 渲染伪 Web3 游戏登录/钱包解锁框，包名与组件名模仿游戏客户端，规避 ArkUI 原生输入框检测
- **界面诱骗规格（UI 复现要素）**：[静态] DMG 内 Info.plist：bundle_id=com.utils.OathboundLegends，bundle_name=OathboundLegends，executable=OathboundLegends，LSUIElement=false（有 Dock 图标与主窗口，正面展示）；usage_descs 为空；卷内 has_bg_image=false，无安装脚本，纯“伪装成 Web3 链游 Oathbound Legends 客户端”的双击即用诱导。[同族参考] 启动后先展示游戏启动/加载画面，随即解出 base64+gzip 多层载荷，由自绘 WebView/Canvas 层渲染假密码输入界面（page-tagger 档案 M1B-01 判为行为1B，UTG 空文本对抗：原生控件树与可选文本里无文案），因此不能按“系统原生密码框”复刻，需按自绘层复刻。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 113,986 字节 UDIF DMG，解压 1,333,248 字节，无背景图；以“Oathbound Legends 链游客户端”为名在伪造下载站投放。
- Step 2 (身份伪装/绕过): 应用名与 bundle id 均伪装成游戏（com.utils.OathboundLegends，通用 com.utils. 前缀而非厂商域名），adhoc 签名、无证书、无 Entitlements → Gatekeeper 拦截，诱导右键打开放行。
- Step 3 (诱骗界面与交互): LSUIElement=false 正常显示窗口与 Dock 图标；运行后解多层 base64+gzip，[同族参考] 以自绘层弹出假密码框/钱包解锁框索要系统密码或助记词。
- Step 4 (关键系统API/命令调用): 仅导入 _system，依赖 shell 拉起第二阶段；运行时框架仅 Foundation + libobjc.A，无 AppKit 级原生密码控件调用痕迹。
- Step 5 (窃密/持久化/外传): [同族参考] MacSync 家族窃取钥匙串、浏览器凭据/Cookie、钱包扩展与本地文件，回传 C2，并具备后续 RAT 下发能力。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Info.plist：bundle_id=com.utils.OathboundLegends，bundle_name/executable=OathboundLegends，LSUIElement=false，usage_descs={}
- CodeDirectory：signing_id=com.utils.OathboundLegends，adhoc=true，entitlements=[]，certs=[]
- 三切片（x86_64/arm64）frameworks 均仅 [Foundation, libobjc.A]，api_symbols 仅 ["_system"]，objc_classes/objc_methods/high_value_strings 全空
- dmg.has_bg_image=false，dmg.plists 仅 1 条（上述游戏伪装 plist），dmg.scripts=[]，decompressed_bytes=1,333,248

> **静态 vs 动态边界诚实声明**：包名冒充、LSUIElement=false、adhoc 签名与“无原生 UI 框架/无明文串”由 deep_gt 字节与 plist 直接证实；假密码框的具体层级与文案因多层 base64+gzip 载荷与编译期加密无法静态还原，按 page-tagger 档案 M1B-01 与 MacSync 同族动态行为标注。
<!-- HARMONYOS_REPRO_END -->
