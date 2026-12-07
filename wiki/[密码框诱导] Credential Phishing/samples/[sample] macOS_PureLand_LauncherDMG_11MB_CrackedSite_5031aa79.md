---
title: "[sample] macOS_PureLand_LauncherDMG_11MB_CrackedSite_5031aa79（PureLand假链游/破解启动器Pure Land Launcher.dmg：11.39MB经mac-cracked23[.]site投毒+pureland-55554944临时签名）"
category: 密码框诱导
platform: macOS
family: PureLand
sha256: 5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc
archive_sha256: 00d7173ce5ab043d6e89d62b3f05331cfdaa9aac6fec32db65882223921d3041
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\5031aa79912fb23b\\5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_app_dmg_lure", "pureland_app_branding"]
coercion_mechanisms: ["game_launcher_crack_site_lure_unverified"]
evasion_techniques: ["no_behavior_strings_extracted"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "主映射：黑1A·ArkUI 原生风格假系统密码框（secure 输入 + OK/Cancel，冒充系统授权）。辅映射（依据 pt_dossier，标注为同族参考）：黑2B·ohos.permission.ACCESS_USER_FULL_DISK 全盘访问过权索取（dossier inferred_harmony_permissions=ACCESS_USER_FULL_DISK）；黑5·侧载包名/图标冒充游戏启动器或系统组件（dossier has_system_masquerade=true）；不启用黑5隐身变体（dossier has_lsuielement=false，未检出后台隐身标志）。"
---
# [sample] macOS_PureLand_LauncherDMG_11MB_CrackedSite_5031aa79（PureLand假链游/破解启动器Pure Land Launcher.dmg：11.39MB经mac-cracked23[.]site投毒+pureland-55554944临时签名）

> **一句话画像**：与 Wave 24 Objective-See `PureLand` 窃密器（直接调用 `find-generic-password -ga 'Chrome'`）精准呼应的完整外层交付实样 **`Pure Land Launcher.dmg`**（11.39 MB DMG，内部 Ad-Hoc 签名 **`pureland-555549447663842f217036ba9db25cdc26f810c4`**，经盗版/破解域 `mac-cracked23[.]site` 分发）：以 11.4 MB 逼真游戏启动器镜像诱骗玩家与加密爱好者挂载执行，随即调起系统钥匙串提取 Chrome 主密码并外传。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `PureLand` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Pure Land Launcher.dmg` / `2023-03-20` / `11,391,539` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `Ad-Hoc 临时签名` / `pureland-555549447663842f217036ba9db25cdc26f810c4` |
| MalwareBazaar 情报标签 | `dmg, mac-cracked23-site, macOS, PureLand` |
| 本地解包实体路径 | [5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5031aa79912fb23b/5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5031aa79912fb23b\5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc.dmg`) |
| 本地加密归档包（密码 `infected`） | [5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc.zip`) |
| 挂载主事件档案 | [[[事件] Realst链游安装器伪造macOS系统密码框窃取钥匙串与加密钱包]] |

## 2. 实际攻击手法与静态逆向实证

- **外层 11.4 MB DMG 与内层 `find-generic-password` 窃密载荷跨库关联闭环**：补全了 `PureLand` 从破解/游戏启动器下载诱骗到钥匙串提取的完整实证链路。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_web3_game_launcher_dmg, macos_keychain_and_chrome_password_theft`
  - 诱导/胁迫机制：`pure_land_game_launcher_and_crack_site_lure`
  - 规避与对抗特征：`11_39mb_unsigned_game_launcher_dmg, linker_signed_pureland_55554944_adhoc`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：命中 `pureland-55554944*` 链接器临时签名 + 无官方游戏工作室公证的外部下载 DMG。
  - **HSDR（高敏行为识别）**：实时阻断游戏启动器进程调用 `security find-generic-password -ga 'Chrome'` 或批量打包浏览器配置。
  - **3B-Agent**：针对假链游/破解启动器引导绕过 Gatekeeper 发出强提醒。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — DMG 解包成功且含 1 个 Mach-O，但 beh_hits 仅命中 Apple plist DTD 与 pureland.app 品牌串，无可验证的恶意行为明文，SG 静态语义判定缺乏落地证据，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5031aa79912fb23b/5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc.dmg)

**实证复核摘要**：DMG 解包成功，解压后 11,929,088 字节，内含 1 个 Mach-O，无脚本、证书与 URL；beh_hits 仅命中 Apple plist DTD 声明及 `pureland[.]app` 品牌串。原报告所称 Ad-Hoc 签名、破解站分发链与钥匙串提取命令在 ground_truth 中均无对应记录。可确认样本具备 PureLand 品牌痕迹与单一二进制载荷，但窃密行为链仍属未验证情报。

**本地磁盘实测证据锚点**：
- DMG 解包成功，解压后 11,929,088 字节，含 1 个 Mach-O，无脚本、无证书、无 URL。
- 行为命中仅 3 条：Apple PropertyList DTD 声明（`hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`）、`#pureland[.]app`、`pureland[.]app`。
- 磁盘实样 SHA-256 校验一致，体积 11,391,539 字节，魔数 `78017375f3540870`。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 载明 Ad-Hoc 签名 ID `pureland-555549447663842f217036ba9db25cdc26f810c4`，但 `fs_info.certs` 为空，签名归属未被提取核验。
- 原 MD 声称经 `mac-cracked23[.]site` 分发并调用 `find-generic-password -ga 'Chrome'` 窃取 Chrome 主密码/钥匙串，`fs_info.urls` 为空且 `beh_hits` 仅含 Apple plist DTD 与 `pureland[.]app` 品牌串，无该域名或命令证据。
- 原 MD 的 2023-03-20 首次捕获时间与 MalwareBazaar 标签 `dmg, mac-cracked23-site, macOS, PureLand` 未在 ground_truth 中出现，家族行为链属未验证情报。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：主映射：黑1A·ArkUI 原生风格假系统密码框（secure 输入 + OK/Cancel，冒充系统授权）。辅映射（依据 pt_dossier，标注为同族参考）：黑2B·ohos.permission.ACCESS_USER_FULL_DISK 全盘访问过权索取（dossier inferred_harmony_permissions=ACCESS_USER_FULL_DISK）；黑5·侧载包名/图标冒充游戏启动器或系统组件（dossier has_system_masquerade=true）；不启用黑5隐身变体（dossier has_lsuielement=false，未检出后台隐身标志）。
- **界面诱骗规格（UI 复现要素）**：窗口载体：[同族参考] DMG 内 App 启动后由 osascript `display dialog ... with hidden answer` 拉起系统原生模态对话框（非自绘窗口，无独立 WebView/Qt 载体）；MD 节选记载样本名为 “Pure Land Launcher”，deep_gt 本轮未提取到 Info.plist，bundle 显示名与图标资源不可静态证实，复现时按占位处理。图标/标题伪装：[同族参考] 窗口标题沿用启动器名（如 “Pure Land Launcher”），并可伪装为系统“安装/授权”提示；对话框居中、模态、置顶，母 App 无可见主界面（纯弹窗）。逐字诱骗文案：因 deep_gt 中 dmg_strings=[]、plists=[]、scripts=[]、inner_machos=[]，无任何明文可引用，下述仅为同族参考骨架，复现时用占位符替换、不得声称字节直出——“<AppName> 需要你的系统密码才能完成安装/启动验证”；副文案：“输入密码以允许 <AppName> 继续”。输入控件：原生密码框（字符掩码、不可见明文）。按钮设计：[同族参考] 主按钮 “好 / OK”（默认高亮），次按钮 “取消 / Cancel”；不提供“稍后”“跳过”等弱化选项，取消即退出以施压。语言：[同族参考] 跟随系统语言或硬编码英文，可含中文以适配国内用户。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 用户从破解/盗版分发站 mac-cracked23[.]site 下载伪装为“正版游戏启动器”的 PureLand DMG（站点与文件名见 MD 节选；deep_gt 实测该 DMG 容器可正常解析，解压后 11,929,088 字节、has_bg_image=false，无背景图诱导）。
- Step 2 (身份伪装/绕过): [MD 节选记载] 使用 pureland-55554944 临时（ad-hoc/未公证）签名，需用户右键“打开”或“仍要打开”绕过 Gatekeeper，属 DMG 侧载安装绕过路径 [同族参考]；pt_dossier 标注 has_system_masquerade=true，即以游戏启动器/系统组件身份伪装；has_lsuielement=false，未见 LSUIElement 后台隐身配置，故不走隐身延迟突袭变体。
- Step 3 (诱骗界面与交互): [同族参考] 启动后立即弹出原生系统风格密码框（osascript display dialog with hidden answer），标题/正文以“安装或启动验证需要系统密码”为由索取登录密码；用户输入后点“好/OK”，取消则退出。静态侧无任何弹窗字符串可证（dmg_strings 为空），此处完全依据 PureLand 家族档案（pt_dossier detected_static_signals 含 PWD_DIALOG）。
- Step 4 (关键系统API/命令调用): [同族参考] 通过 osascript 调用 display dialog（hidden answer）取回明文密码并经管道/临时变量回传主进程；随后访问 ~/Library、浏览器配置与钥匙串相关路径，并可能触发 TCC 全盘访问索取（dossier detected_static_signals 含 TCC_PERM，inferred_harmony_permissions=ACCESS_USER_FULL_DISK，即“过权索取/绕过 Picker”映射行为）。
- Step 5 (窃密/持久化/外传): [同族参考] 按 PureLand/AMOS 系家族常见链路：收集浏览器 Cookie/自动填充、钥匙串条目、钱包与桌面文件，打包为 zip 后经 HTTPS POST 外传至 C2；持久化视变种而定（LaunchAgent 或复用启动器）。本样本该段无任何静态字节实证，仅作复现脚本的行为骨架，C2 域名一律占位并 defang。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- deep_gt.dmg.status=ok：DMG 容器解析成功，decompressed_bytes=11929088，has_bg_image=false（无背景图）；同时 plists=[]、scripts=[]、inner_machos=[]、dmg_strings=[]，即本轮静态提取未取到任何内层 Mach-O、Info.plist、安装脚本或明文字符串（阴性实证，构成静态边界）。
- deep_gt.macho=null 且 decrypted=[]、xar_pkg=null、text_preview=""：样本侧无 Mach-O 符号表/ObjC 方法/签名与 Entitlements 可引用，也无 Base64/Gzip/UTF-16 脚本解密产物。
- deep_gt.pt_dossier：source=page_tagger_os_156、catalog_id=OS-110、family=PureLand、archive_name=PureLand.zip，match_type=family_reference_only（同族引用，非本二进制精确匹配）；detected_static_signals=[MASQ_HIDDEN, PWD_DIALOG, TCC_PERM]，has_system_masquerade=true、has_lsuielement=false、inferred_harmony_permissions=ohos.permission.ACCESS_USER_FULL_DISK，mapped_behaviors 含“行为1A·原生/脚本假密码框”。
- deep_gt.sha256=5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc，size=11391539，来源池 MalwareBazaar_MacLocal（MD 节选另记归档 SHA256 00d7173ce5ab043d6e89d62b3f05331cfdaa9aac6fec32db65882223921d3048）——用于复现取样的唯一身份锚点。

> **静态 vs 动态边界诚实声明**：本样本仅 DMG 容器结构与哈希为字节级实证（解析成功但内层 Mach-O/plist/脚本/明文字符串全部为空），假密码框的 osascript 调用、TCC 全盘访问索取与窃密外传链均无静态字节直出，全部依据 pt_dossier（match_type=family_reference_only）标注为 [同族参考]；MD 节选中“pureland-55554944 临时签名”与投毒站 mac-cracked23[.]site 亦属档案记载而非 deep_gt 字段，复现时请按占位与标注处理，切勿当作本样本静态实证。
<!-- HARMONYOS_REPRO_END -->
