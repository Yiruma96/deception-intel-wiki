---
title: "[sample] macOS_AMCleaner_SignedUnPackDropper_98d64c6b（AMCleaner有效签名隐藏下载器UnPackNw.app：LSUIElement静默拉取捆绑流氓软件）"
category: 高危权限诱导
platform: macOS
family: AMCleaner
sha256: 98d64c6b98364f8cd408510a2217e920b5c10417d513db561b91f55f71591593
archive_sha256: 71b4ffe3e14818cd78c83f8262c8f18a23bd2c95a5dcf3d26388a33309da402d
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\98d64c6b98364f8c\\UnPackNw"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\AMCleaner.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["signed_macos_pup_installer", "affiliate_tracking_webview"]
coercion_mechanisms: ["bundleware_offer_lure"]
evasion_techniques: ["apple_developer_id_signed", "webview_js_bridge_telemetry"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_AMCleaner_SignedUnPackDropper_98d64c6b（AMCleaner有效签名隐藏下载器UnPackNw.app：LSUIElement静默拉取捆绑流氓软件）

> **一句话画像**：持有有效企业开发者签名 **`Developer ID Application: Techyutils Software Private Limited (VS9Q8BRRRJ)`** 的流氓安装器 `AMCleaner / UnPackNw.app`（102 KB）：以 `LSUIElement=True` 后台隐身静默上报 `trk[.]entiretrack[.]com` 推广像素并解包植入清理类流氓软件。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `98d64c6b98364f8cd408510a2217e920b5c10417d513db561b91f55f71591593` |
| 归档包 SHA-256 | `71b4ffe3e14818cd78c83f8262c8f18a23bd2c95a5dcf3d26388a33309da402d` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `AMCleaner` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `AMCleaner/UnPackNw.app/Contents/MacOS/UnPackNw` / `102,464` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Developer ID Application: Techyutils Software Private Limited (VS9Q8BRRRJ)` (`id=com.techyutils.UnPack`) |
| Bundle ID / 名称 / 隐身标记 | `com.techyutils.UnPack` / `UnPackNw` / `LSUIElement=True` |
| 静态高敏行为命中 | `app_data_harvest, browser_or_wallet_theft, installer_or_dmg_wrapper` |
| 本地解包实体路径 | [UnPackNw](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/98d64c6b98364f8c/UnPackNw) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\98d64c6b98364f8c\UnPackNw`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [AMCleaner.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/AMCleaner.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\AMCleaner.zip`) |
| 挂载主事件档案 | [[[事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案]] |

## 2. 实际攻击手法与静态逆向实证

- **灰产签名投放链实证**：`Info.plist` 为 `com.techyutils.UnPack` 且 `LSUIElement=True`，二进制内含多个 `trackOffersAccepted` 广告联盟计费 URL，印证灰产签名 PUP 与恶意窃密件共享相同的隐身投放模式。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_signed_pup_dropper, macos_stealth_background_installer`
  - 诱导/胁迫机制：`fake_mac_cleaner_and_bundle_offer_lure`
  - 规避与对抗特征：`valid_apple_developer_id_techyutils, lsuielement_true_hidden_unpacker`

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
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 样本为未加密的 Mach-O x86_64，明文含完整 Apple 证书链（Apple CA→Developer ID CA→Techyutils VS9Q8BRRRJ）与推广上报 URL、WebView 桥接字符串，SG 静态层可直接基于签名主体与字符串命中判定。
- **落盘二进制精确校验**：`SHA-256 = 98d64c6b98364f8cd408510a2217e920b5c10417d513db561b91f55f71591593` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/98d64c6b98364f8c/UnPackNw)

**实证复核摘要**：样本是经 Apple Developer ID（Techyutils Software Private Limited, VS9Q8BRRRJ）签名的 102,464 字节 Mach-O x86_64，明文行为字符串仅显示对 hxxp://trk[.]entiretrack[.]com 的推广转化像素上报（含 SRC 系列 pxl 与 utm_source=srchofr 归因参数）及 WebView JS 桥接，未见下载器 URL、凭据窃取或钱包相关字节。结合其 Objective-See 恶意样本库来源与推广归因形态，较合理的定性是“有效签名的 PUP/捆绑推广组件”，而非原报告所称的窃密器；LSUIElement 隐身与静默解包捆绑软件亦缺乏本样本字节证据。该样本静态层完全可解（未加密、签名与字符串可直接核验），但恶意程度应克制表述为签名 PUP 推广组件，原 MD 须按实测证据降级重写。

**本地磁盘实测证据锚点**：
- UnPackNw 为 102,464 字节的 Mach-O x86_64（magic cffaedfe07000001），SHA-256 与落盘一致。
- 嵌入证书链为 Apple Certification Authority→Developer ID Certification Authority→Developer ID Application: Techyutils Software Private Limited (VS9Q8BRRRJ)。
- 明文字符串含 hxxp://trk[.]entiretrack[.]com/trackerwcfsrv/tracker[.]svc/trackOffersAccepted/ 推广转化像素（pxl=SRC…、utm_source=srchofr）及 webView:windowScriptObjectAvailable: JS 桥接。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称静态命中 app_data_harvest、browser_or_wallet_theft、installer_or_dmg_wrapper，但 ground_truth 的 bin_beh 仅含 hxxp://trk[.]entiretrack[.]com 推广像素上报、webView:windowScriptObjectAvailable: 与 plist/Apple OCSP 字符串，无任何凭据窃取或钱包盗取的字节证据。
- 原 MD 将 LSUIElement=True 后台隐身与“静默解包植入捆绑流氓软件”作为已证实行为，但 ground_truth 未提供 Info.plist 该键值，也未见下载/安装器 URL 或解包脚本，均属未证实推断。
- 初筛标记 E8-MISSING-TAXONOMY-FIELDS 提示分类字段缺漏；且将有效性签名与 browser_or_wallet_theft 并列陈述，易造成“签名+窃密”的过度归因。
<!-- CLAUDE_AUDIT_END -->
