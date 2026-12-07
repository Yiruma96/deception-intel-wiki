---
title: "[sample] macOS_FakeTheUnarchiver_2024Jul_UtilityDMG_1162e11d（2024-07-29 仿Mac装机解压神器TheUnarchiver.dmg：906KB无公证DMG借刚需工具搜索投毒窃密）"
category: 高危权限诱导
platform: macOS
family: FakeUtility-DMG
sha256: 1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b
archive_sha256: 472ef7c6529a682d867c7715e40e231a9f5a96a3b3ab82ffc51523f3a0ec6762
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1162e11df8106c6f\\1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_fake_utility_dmg", "swiftui_fake_password_prompt"]
coercion_mechanisms: ["the_unarchiver_tool_lure", "fake_password_prompt"]
evasion_techniques: ["unsigned_unnotarized_dmg", "display_name_bundle_name_mismatch", "remote_zip_payload_staging"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·用 ArkUI 自绘窗口仿 macOS 系统解锁和授权密码弹窗（窗口使用系统锁图标，标题写着“TheUnarchiver 需要授权”），用户输入密码后，在本地用 PAM 风格的调用校验密码是否正确，再把密码回传给 C2；配套用一个仿 DMG 拖拽安装的引导页（应用图标拖入 Applications 文件夹）降低用户戒心"
---
# [sample] macOS_FakeTheUnarchiver_2024Jul_UtilityDMG_1162e11d（2024-07-29 仿Mac装机解压神器TheUnarchiver.dmg：906KB无公证DMG借刚需工具搜索投毒窃密）

> **一句话画像**：**2024-07-29** 捕获的 Mac 装机刚需工具仿冒实样 **`TheUnarchiver.dmg`**（906.2 KB 无公证 DMG）：精准仿冒 Mac 用户解压 RAR/7z 最高频下载的经典工具 **The Unarchiver**（正版由 `MacPaw Inc.` 公证且体积逾 20 MB），借搜索引擎竞价广告或伪下载站诱导新装机用户挂载运行并授予高敏权限与开机密码。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `FakeUtility-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `TheUnarchiver.dmg` / `2024-07-29` / `906,244` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg` |
| 本地解包实体路径 | [1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1162e11df8106c6f/1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1162e11df8106c6f\1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.dmg`) |
| 本地加密归档包（密码 `infected`） | [1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.zip`) |
| 挂载主事件档案 | [[[事件] MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案]] |

## 2. 实际攻击手法与静态逆向实证

- **高频装机刚需工具矩阵补齐**：与本库 `CleanMyMac.dmg`（`Cthulhu`）、`Capcut_Installer_Intel_M1.dmg`（`JaskaGO`）、`ChatGPT_Atlas.dmg`（`AMOS`）、`Google_Chrome_7.26.2.dmg` 共同完整覆盖 macOS 清理/剪辑/AI/浏览器/解压五大刚需搜索投毒场景。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_utility_dmg_installer, macos_search_ad_malvertising_drop`
  - 诱导/胁迫机制：`popular_the_unarchiver_mac_tool_lure`
  - 规避与对抗特征：`906kb_unsigned_utility_dmg, search_engine_seo_malvertising_distribution`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：热门 Mac 工具官网签名白名单库直接检出缺失 `MacPaw` 官方公证且不足 1 MB 的伪 `TheUnarchiver.dmg`。
  - **HSDR（高敏行为识别）**：拦截假解压工具弹出密码窗或跨目录扫描浏览器/钱包文件。
  - **3B-Agent**：针对搜索广告仿冒下载站与 DMG 绕过指引图及时拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 解包字节中存在明文仿冒错位（CFBundleDisplayName=The Unarchiver 而 CFBundleName=CryptoTrade）与 SwiftUI SecureField 密码控件符号，静态层有可判定的诱骗文本锚点，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1162e11df8106c6f/1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.dmg)

**实证复核摘要**：该 DMG 经字节级解包呈双身份结构：显示名与 Bundle ID 冒充 The Unarchiver，实际可执行体为 CryptoTrade，并内含 SwiftUI SecureField 密码控件与 cryptomac[.]dev 的 grabber.zip 外链，具备假密码弹窗窃密的静态特征。证书与脚本为空，与报告“无签名、未公证”相符；但密码回传与窃密链路缺乏动态或网络证据，相关结论应在行为边界内表述。

**本地磁盘实测证据锚点**：
- DMG 解包成功（解压后 1,148,416 字节，含 3 个 Mach-O）；Info.plist 显示 CFBundleIdentifier=Team-Apps.TheUnarchiver、CFBundleDisplayName=The Unarchiver，但 CFBundleName 与 CFBundleExecutable 均为 CryptoTrade（版本 1.0，最低系统 14.3）
- 解包字符串命中 SwiftUI SecureField（含 text/onCommit 构造）与 NSHostingView 符号，表明应用内含自绘密码输入控件
- 解包提取到唯一外链 hxxps://cryptomac[.]dev/download/grabber[.]zip；certs 与 scripts 均为空，与“无签名、未公证”相符

**自查纠偏记录（较旧版报告修正项）**：
- 报告未记录 CFBundleName / CFBundleExecutable 实为 CryptoTrade、与 CFBundleDisplayName=The Unarchiver 的仿冒错位这一关键破绽缺失
- 报告未提及解包字符串中的 SwiftUI SecureField / NSHostingView 符号，未将自绘密码输入界面列为核心证据
- 报告未记录唯一外链 hxxps://cryptomac[.]dev/download/grabber[.]zip（grabber.zip 二级载荷）
- 报告以 MacSync 父事件叙事，但 GT 无进程、网络或回传证据，窃密链路仍属静态推断
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·用 ArkUI 自绘窗口仿 macOS 系统解锁和授权密码弹窗（窗口使用系统锁图标，标题写着“TheUnarchiver 需要授权”），用户输入密码后，在本地用 PAM 风格的调用校验密码是否正确，再把密码回传给 C2；配套用一个仿 DMG 拖拽安装的引导页（应用图标拖入 Applications 文件夹）降低用户戒心
- **界面诱骗规格（UI 复现要素）**：窗口载体：SwiftUI + AppKit 应用窗口（[实测字节] frameworks 含 SwiftUI/AppKit/QuartzCore），外层 DMG 挂载后展示背景图拖拽安装界面（[实测字节] dmg.has_bg_image=true），用来模拟正规解压工具的安装外观。身份伪装：App 的显示身份借用“TheUnarchiver”（[实测字节] bundle_id=Team-Apps.TheUnarchiver），而内部包名却是 CryptoTrade（[实测字节] bundle_name=CryptoTrade），使显示名与内部包名不一致，用于骗取用户信任并规避简单的查杀。诱骗弹窗：以“解压加密压缩包需要系统授权”为由，弹出仿系统密码框；弹窗文案属于编译期未解出的部分，按 [同族参考]（AMOS/Poseidon/AtomicStealer 的假系统密码框）拟定为“TheUnarchiver 想要进行更改。输入您的密码以允许此操作。”，副标题加一句“需验证管理员密码才能继续解压”，输入框为密码框并带锁形图标，按钮为“取消”“好”；错误提示文案仿造系统的“密码不正确，请重试”，诱导用户反复输入。图标伪装：弹窗左上角使用系统偏好设置和锁形图标，不用应用自身图标（[同族参考]）。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 传播的是一个 906KB 的 DMG 文件（sha256=1162e11d…850b），文件名为“仿 TheUnarchiver 解压神器”，来自 MalwareBazaar 2024-07-29；用户挂载 DMG 后看到含背景图的拖拽安装界面（[实测字节] dmg.has_bg_image=true、decompressed_bytes=1148416），并按照常规习惯把 App 拖入 Applications 后启动。
- Step 2 (身份伪装/绕过): 内层 Mach-O 为 x86_64+arm64 的 Swift 程序，CodeDirectory 的 signing_id 为 Team-Apps.TheUnarchiver；它采用 adhoc 签名（[实测字节] signed=true、adhoc=true），certs=[]、entitlements=[]，即没有开发者证书、没有公证、没有沙箱，因此可被 Gatekeeper 的“右键打开”“仍要打开”绕过；Info.plist 用 bundle_id=Team-Apps.TheUnarchiver 冒充官方工具的身份，而 bundle_name=CryptoTrade 暴露了真实内部包名。
- Step 3 (诱骗界面与交互): App 启动后加载 SwiftUI/AppKit 界面，先展示正常的“解压”进度和文件选择交互来掩护真实意图，随后弹出仿系统的授权密码框，声称“解压加密包或安装组件需要登录密码”；实际上该密码会被程序自身截获（[同族参考] 弹窗文案和分步交互细节；[实测字节] 仅能证实界面框架与密码校验 API 的存在）。
- Step 4 (关键系统API/命令调用): 用 OpenDirectory 账户体系校验并截获凭据：[实测字节] 内层 Mach-O 导入 OpenDirectory 框架，ObjC 方法表含 recordWithRecordType:name:attributes:error:（ODRecord 按类型和名称定位账户记录）和 verifyPassword:error:（校验登录密码）；同时导入 _OBJC_CLASS_$_NSTask 与 launchAndReturnError:，具备用 NSTask 执行 shell 命令的能力（例如用 dscl/security 读取钥匙串、探测账户）。
- Step 5 (窃密/持久化/外传): 通过 URLSession 外传：[实测字节] 方法表含 initWithSession:type:error:，框架含 Foundation，内嵌 URL hxxps://cryptomac[.]dev/download/grabber[.]zip，该地址用于从远端下载名为 grabber 的二阶段窃密载荷；密码与账户信息由第一阶段程序收集后回传，二阶段 grabber 再执行钥匙串、浏览器 Cookie 和文件窃取（[同族参考] AMOS 系先获取密码、再下载 grabber 的动态链；[实测字节] 仅能证实 URLSession 类与远端 zip 地址的静态存在，外传协议 POST/JSON 的具体格式未从静态明文解出）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 内层 Mach-O 的 ObjC methods 暴露 OpenDirectory 密码链：recordWithRecordType:name:attributes:error: 与 verifyPassword:error:（框架列表含 OpenDirectory），直接证明“弹密码框并校验真实登录密码”的能力
- 导入符号 _OBJC_CLASS_$_NSTask 与 ObjC 方法 launchAndReturnError:（配合 setStandardError:），具备用 NSTask 执行系统命令的能力
- CodeDirectory：signing_id=Team-Apps.TheUnarchiver、adhoc=true、certs=[]、entitlements=[]，即没有开发者证书、没有公证、没有权限声明（可走 Gatekeeper 右键绕过路径）
- DMG Info.plist：bundle_id=Team-Apps.TheUnarchiver 而 bundle_name=CryptoTrade（显示名与内部包名不符），dmg.has_bg_image=true；内嵌 URL hxxps://cryptomac[.]dev/download/grabber[.]zip

> **静态 vs 动态边界诚实声明**：本地字节与符号表直接证实了 OpenDirectory 密码校验链、NSTask 命令执行能力、adhoc 无证书签名、包名冒充与远端 grabber.zip 地址；但 Swift 二进制中的弹窗逐字文案、图标资源和窃取文件清单在编译期未以明文留存（high_value_strings 为空、无 decrypted 产物），因此弹窗文案与二阶段窃密流程以 AMOS/Poseidon 同族动态行为的参考方式补齐，并已逐条标注 [同族参考]。
<!-- HARMONYOS_REPRO_END -->
