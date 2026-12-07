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
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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
