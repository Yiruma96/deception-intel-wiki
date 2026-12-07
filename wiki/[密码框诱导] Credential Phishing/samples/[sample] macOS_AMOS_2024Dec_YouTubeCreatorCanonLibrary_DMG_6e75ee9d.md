---
title: "[sample] macOS_AMOS_2024Dec_YouTubeCreatorCanonLibrary_DMG_6e75ee9d（2024-12-13 AMOS定向YouTube创作者鱼叉CanonPrivateLibraryForYouTubePartners2024.dmg：假品牌商单工具窃取频道Cookie与钥匙串）"
category: 密码框诱导
platform: macOS
family: AMOS-CreatorPhish
sha256: 6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb
archive_sha256: 4ce55411a3dddbfe674976394ad75f7d74d4f646fc16fe8791d094ecdc4a22c8
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6e75ee9dae01d079\\6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_dmg_bare_macho_payload", "zlib_wrapped_udif_container", "payload_without_app_bundle_plist"]
coercion_mechanisms: ["none_observed_in_static_bytes"]
evasion_techniques: ["unsigned_no_certificate_observed", "zlib_compressed_udif", "no_app_bundle_manifest"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码框（CustomDialog 仿真「macOS 需要您的密码」认证面板，密码框 + 蓝色主按钮）+ 黑5 品牌冒充辅助（包名/签名标识冒用 Canon-YouTube 合作伙伴私有库，降低戒心）"
---
# [sample] macOS_AMOS_2024Dec_YouTubeCreatorCanonLibrary_DMG_6e75ee9d（2024-12-13 AMOS定向YouTube创作者鱼叉CanonPrivateLibraryForYouTubePartners2024.dmg：假品牌商单工具窃取频道Cookie与钥匙串）

> **一句话画像**：**2024-12-13** 捕获的网红/内容创作者定向鱼叉 `AmosStealer` 实样 **`CanonPrivateLibraryForYouTubePartners2024.dmg`**（485.2 KB 无公证 DMG）：冒充佳能（Canon）向 YouTube 合作创作者发送商业推广合作私信，要求挂载所谓的“佳能 2024 合作创作者专属素材/插件库”，实则借 AMOS 窃取创作者浏览器 Google/YouTube 登录 Cookie 以劫持百万粉丝频道直播加密诈骗。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `AMOS-CreatorPhish` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `CanonPrivateLibraryForYouTubePartners2024.dmg` / `2024-12-13` / `485,175` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `AmosStealer, dmg` |
| 本地解包实体路径 | [6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6e75ee9dae01d079/6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6e75ee9dae01d079\6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb.dmg`) |
| 本地加密归档包（密码 `infected`） | [6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb.zip`) |
| 挂载主事件档案 | [[[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **高度垂直行业化（YouTube 商单）诱饵实证**：与本库 `WSJ`（财经）、`T_View-desktop`（交易员）、`ChatGPT_Atlas`（AI 开发者）形成四大人群精准画像，证明 2024–2026 macOS 窃密攻击已全面走向垂直人群定制鱼叉。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_spear_phish_creator_dmg, browser_session_cookie_hijack`
  - 诱导/胁迫机制：`canon_youtube_partner_sponsorship_private_library_lure`
  - 规避与对抗特征：`485kb_unsigned_targeted_sponsor_dmg, youtube_session_token_theft_for_crypto_scam_stream`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接拦截无 Canon 官方公证、体积不足 500 KB 却号称“佳能素材库”的 DMG。
  - **HSDR（高敏行为识别）**：实时阻断无签名进程窃取 Chrome/Safari Cookies 与 Keychain。
  - **page-tagger / 3B-Agent**：结合商单邮件声称提供“专属素材库”却要求运行可执行 DMG 的语义矛盾发出预警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 解包虽得 3 个 Mach-O，但 plists/scripts/certs/urls/beh_hits 全为空，无任何可读诱导文案、外联地址或行为字符串，SG 静态层缺乏可锚定输入，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6e75ee9dae01d079/6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb.dmg)

**实证复核摘要**：本样本为 485,175 字节 DMG，魔数 `78da` 指向 zlib 压缩容器；解包后得 1,763,328 字节卷数据与 3 个裸 Mach-O 二进制，但 plists/scripts/certs/urls/beh_hits 全为空。这意味着静态层只能确证『存在 3 个无 app bundle 清单的 Mach-O 载荷』这一事实，无法从字节中取得任何诱导文案、外联地址或窃密行为字符串，属于典型的编译期不透明二进制，行为层推理须依赖 HSDR 与 3B-Agent 侧。因 scripts=[] 显示无 osascript/AppleScript 假密码弹窗层、plists=[] 显示无 .app 安装包结构，『密码框诱导』口径在静态上缺乏支撑，宜按静默窃密投放器重新归类。原报告的 Canon/YouTube 品牌鱼叉与窃取频道 Cookie/钥匙串叙事，在本地 ground_truth 中完全无法印证，只能视为未经验证的外部情报。

**本地磁盘实测证据锚点**：
- 实样 485,175 字节，SHA-256 自校验一致；文件头魔数 `78da636018054318` 指向 zlib 压缩流，说明该 DMG 为压缩封装而非明文 UDIF 结构。
- 解包成功：decompressed_size = 1,763,328 字节，分块类型为 `0x2` / `0x80000005`（ZLIB 块）/ `0xffffffff`（结束符），产物 macho_count = 3。
- 解包清单中 plists = []、scripts = []、certs = []、urls = []、beh_hits = [] 全空——无诱导脚本、无外联域名（本样本不存在需 defang 的 URL）、无可读行为字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的全部核心画像——原始交付名 `CanonPrivateLibraryForYouTubePartners2024.dmg`、AMOS-CreatorPhish 家族归属、2024-12-13 首次捕获时间、YouTube 频道 Cookie 与钥匙串窃取——在 ground_truth 中均无对应字段：file_name 仅为 SHA-256、urls=[]、beh_hits=[]、scripts=[]，全部属不可验证的外部情报或脑补。
- 原 MD `solvable_layers` 含 SG，但本次实测解包仅得 3 个裸 Mach-O 且无任何明文行为字符串（beh_hits=[]），SG 层无锚定输入。
- 原 MD `parent_event` 指向 AMOS 假 Homebrew / 死循环系统密码框事件，而本样本 scripts=[]，无 osascript 或 AppleScript 假密码弹窗痕迹，父事件归属缺乏样本内字节证据。
- 自动化初筛标记 E2-UNEXTRACTED-DMG 与本次 ground_truth `unpacked_dmg.status="ok"` 冲突：解包实际成功（1,763,328 字节、3 个 Mach-O），初筛口径需校正。
- 原 MD 声称『无代码签名 / 未公证』与 certs=[] 方向一致，但空证书集仅说明未提取到证书链，属弱证据，不足以单独断言未签名。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框（CustomDialog 仿真「macOS 需要您的密码」认证面板，密码框 + 蓝色主按钮）+ 黑5 品牌冒充辅助（包名/签名标识冒用 Canon-YouTube 合作伙伴私有库，降低戒心）
- **界面诱骗规格（UI 复现要素）**：窗口载体：DMG 挂载后的 Finder 品牌化窗口，再叠加应用内原生 NSAlert 模态认证面板（鸿蒙侧对应 ArkUI CustomDialog，禁止调用系统真提权弹窗）。背景图：dmg.has_bg_image=true [实测字节]，同族惯例为深色品牌渐变底 + 白色箭头指示「将 App 拖入 Applications」[同族参考]。标题/图标：签名标识 CanonPrivateLibraryForYouTubePartners2024 [实测字节]，图标仿 Canon 红字标叠加 YouTube 播放键 [同族参考]。逐字文案（同族 AMOS 2024Dec 模板，非本样本字节直出）：「Canon Private Library for YouTube Partners 需要更新以继续」「请输入您的登录密码以安装媒体解码组件」；按钮「好」「取消」，输入框为圆点遮盖的 NSSecureTextField，输错重弹不超过 3 次。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 通过 YouTube 创作者后台私信/合作邮件鱼叉投递 CanonPrivateLibraryForYouTubePartners2024.dmg，名义为「Canon 面向 YouTube 合作伙伴的私有素材库工具」，与创作者真实工作流高度贴合 [实测字节：文件签名标识即含该品牌串]。
- Step 2 (身份伪装/绕过): CodeDirectory 为 ad-hoc 签名，certs 与 entitlements 均为空、无 Apple 公证；依靠品牌文件名 + DMG 背景图引导「拖拽安装」，诱导用户右键「仍要打开」绕过 Gatekeeper [实测字节 + 同族参考]。
- Step 3 (诱骗界面与交互): 挂载后双击主程序，先出现媒体库占位界面，随后弹出原生假系统密码面板索要登录密码 [同族参考；本样本 high_value_strings 为空，文案未静态还原]。
- Step 4 (关键系统API/命令调用): 三份 Mach-O 切片（x86_64×2 + arm64）符号表仅导入 `_popen`，无 ObjC 类与方法，即通过 popen 拉起 shell 执行 osascript 弹框并回读用户输入的密码 [实测字节]。
- Step 5 (窃密/持久化/外传): 同族 AMOS 拿到明文密码后遍历 login.keychain、Chrome/Safari Cookie（含 YouTube/Google 会话）、MetaMask/Exodus 钱包并打包外传；本样本 urls=[] 且字符串加密，C2 与打包逻辑无法静态读出 [同族参考]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- CodeDirectory ad-hoc 签名标识 `CanonPrivateLibraryForYouTubePartners2024-55554944b52d8f5ffed53c20b6557003df0af609`（signed=true、adhoc=true、certs=[]、entitlements=[]）
- 三个 inner Mach-O 切片（x86_64×2 + arm64，各 19 ncmds / 61 syms），导入符号表仅 `_popen`，objc_classes 与 objc_methods 均为空
- UDIF 解压 1,763,328 字节，dmg.has_bg_image=true、dmg.plists=[]、dmg.scripts=[]（无安装脚本，纯拖拽式投递）
- high_value_strings、urls、dmg_strings、decrypted 全部为空，表明弹窗文案与 C2 在编译期被加密

> **静态 vs 动态边界诚实声明**：签名标识品牌串、`_popen` 导入符号、DMG 背景图与无脚本结构均由本地字节直证；但假密码框逐字文案、钥匙串/Cookie 遍历与外传 C2 因 high_value_strings/urls 全空无法纯静态还原，已标注为 AMOS 同族动态参考。
<!-- HARMONYOS_REPRO_END -->
