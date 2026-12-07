---
title: "[sample] macOS_MacSync_2026Sep_SingleBtnFDADialogLedgerTrojan_40392d80（2026-09-25 MacSync AppleScript实样：单按钮无取消Full Disk Access弹窗强迫+18类浏览器钱包窃密+Ledger/Trezor客户端投毒替换）"
category: 高危权限诱导
platform: macOS
family: MacSync
sha256: 40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd
archive_sha256: c818d4c2e22473b7d7003ee755505bdcfe0e55fa40596a4dd5ac742250aa4c0e
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\40392d8068a37fad\\40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.applescript"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["macos_tcc_permission_inducement", "osascript_fake_system_dialog", "credential_wallet_exfiltration"]
coercion_mechanisms: ["single_button_continue_only_dialog", "system_settings_icon_impersonation"]
evasion_techniques: ["quarantine_xattr_stripping", "launchagent_persistence", "trojanized_wallet_client_swap"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] GhostClaw与MacSync滥用系统设置深链配合指引弹窗诱导开启完全磁盘访问案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] GhostClaw与MacSync滥用系统设置深链配合指引弹窗诱导开启完全磁盘访问案.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为2B·过权索取全盘访问"
harmony_demo_mapping: "黑2B 全盘访问过权索取：鸿蒙 PC 用 ArkUI 复刻「单按钮、无取消」的完全磁盘访问授权弹窗，确认后调用 openPermissionOnSetting 跳转设置页；靶标权限设为 ACCESS_USER_FULL_DISK（桌面端全盘读取模拟），同时复刻 osascript 式原生脚本弹窗（窗口无最小化/无关闭按钮）与后台 LaunchAgent 自启动（对应鸿蒙 ServiceExtension 常驻）"
---
# [sample] macOS_MacSync_2026Sep_SingleBtnFDADialogLedgerTrojan_40392d80（2026-09-25 MacSync AppleScript实样：单按钮无取消Full Disk Access弹窗强迫+18类浏览器钱包窃密+Ledger/Trezor客户端投毒替换）

> **一句话画像**：**2026-09-25** 在野捕获的 `MacSync` 第三阶段明文 AppleScript 实样（`stage3_40392d8068a3.applescript`，62.8 KB）：以 `System Settings.app` 图标弹出**仅含唯一 `Continue` 按钮（无取消键）**的强迫式弹窗 **`"Full Disk Access required!" — "Please allow access and reopen the Terminal"`** 诱导用户开启完全磁盘访问权限，随即批量收割 Keychain 与 18 类浏览器/加密钱包目录，并从 `capricecapitalpartners[.]com` 拉取木马化 `Ledger Live` 与 `Trezor Suite` 实施本地替换。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/AppleScript` / `MacSync` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `stage3_40392d8068a3.applescript` / `2026-09-25` / `62,768` 字节 |
| 二进制架构 / 代码签名 ID / 签名状态 | `applescript` / `N/A` / `无代码签名` |
| 静态行为命中 | `osascript_pwd, keychain, wallet, launchd, quarantine_strip, browser_notes` |
| 本地解包实体路径 | [40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.applescript](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/40392d8068a37fad/40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.applescript) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\40392d8068a37fad\40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.applescript`) |
| 本地加密归档包（密码 `infected`） | [40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.zip`) |
| 挂载主事件档案 | [[[事件] GhostClaw与MacSync滥用系统设置深链配合指引弹窗诱导开启完全磁盘访问案]] |

## 2. 实际攻击手法与静态逆向实证

- **逐字实测单按钮无退路强迫弹窗**：脚本明文实证 `display dialog return & "Please allow access and reopen the Terminal" with title "Full Disk Access required!" buttons {"Continue"} default button "Continue" with icon imagePath`（借用 `/System/Applications/System Settings.app` 图标，不提供 Cancel 选项）。
- **全栈窃密 + 硬件钱包客户端投毒替换**：同步覆盖 Chrome/Brave/Safari/Firefox、Exodus/Electrum/Coinomi/Atomic、Keychain 与 LaunchAgents 驻留，并向 `hxxp://capricecapitalpartners[.]com/ledger/...` 及 `/trezor/...` 请求木马客户端覆盖正版钱包应用，与本库 Wave 20 捕获的 `TrezorSuite` 假应用形成完整链条闭环。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_tcc_full_disk_access_coercion, macos_osascript_fake_system_dialog, macos_crypto_wallet_binary_replacement`
  - 诱导/胁迫机制：`single_button_continue_only_fda_dialog, system_settings_icon_impersonation`
  - 规避与对抗特征：`quarantine_xattr_removal, launchagents_persistence, trojanized_ledger_trezor_app_swap`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中 AppleScript 中 `buttons {"Continue"}` 无取消弹窗 + `Full Disk Access` 话术 + `System Settings.app` 图标引用 + 批量钱包/Keychain 路径枚举组合。
  - **HSDR（高敏行为识别）**：在 `osascript` 进程触发 `xattr` 剥离隔离属性、密集遍历浏览器/钱包配置目录或覆写 `/Applications/Ledger Live.app` 时实时拦截。
  - **page-tagger / 3B-Agent**：识别 Terminal 进程借系统设置图标弹出的单按钮强迫授权对话框，精准区分正常应用引导与恶意 TCC 诱导。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 魔数 757365204170706c（use Appl…）证实样本为明文 AppleScript 源码，脚本文本可直接静态解析，不存在加密/加壳盲区，SG 层成立；但本次 ground_truth 未附内容串，需重新抽取 osascript 命令、文件路径与 URL 才能支撑报告的具体断言。
- **落盘二进制精确校验**：`SHA-256 = 40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/40392d8068a37fad/40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.applescript)

**实证复核摘要**：本地取证确认样本为 62,768 字节的明文 AppleScript 源码，实际 SHA-256 与报告一致，文件格式层面不存在加密、加壳或编译封装造成的静态盲区，SG 静态层原则上可完整解析。但本次 ground_truth 仅含元数据，报告所述单按钮 Full Disk Access 强迫弹窗、18 类浏览器/钱包数据收割、Ledger/Trezor 客户端替换与 LaunchAgent 持久化均无字节级证据，只能视为待复核线索。样本与“高危权限诱导”的目录定位初步自洽，但证据链必须按重新抽取结果改写，弹窗文案与窃密范围在补证前不得作为既证事实引用。

**本地磁盘实测证据锚点**：
- 本地磁盘实样存在：40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.applescript，实际 SHA-256 与文件名及报告主哈希完全一致。
- 实测体积为 62,768 字节（ground_truth.size=62768），与报告所述 62,768 字节/62.8 KB 吻合。
- 文件头魔数 757365204170706c 解码为 ASCII “use Appl…”，与 AppleScript 源码首行 use AppleScript 声明一致，证实为明文源码而非编译 .scpt 或加壳/加密容器。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 仅含文件名、体积、SHA-256 与魔数四项元数据，未提供任何内容字符串或扫描命中；报告所载单按钮 Full Disk Access 弹窗文案、18 类浏览器/钱包收割、Ledger/Trezor 客户端替换、LaunchAgent 持久化及远端 URL（hxxps://capricecapitalpartners[.]com）均无法在本次 ground_truth 中复核，应降级为待证线索。
- 报告 archive_sha256（c818d4c2…aa4c0e）在 ground_truth 中无对应归档哈希实体，压缩包层级完整性校验缺位。
- 实测魔数为明文 AppleScript 源码前缀，报告以“二进制架构”口径描述该样本不准确，应改称源码文本。
- 报告将 page-tagger 列入可解层，但样本为本地 osascript 系统弹窗而非网页页面内容，页面标签层对该样本的适用性缺乏依据。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2B·过权索取全盘访问`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑2B 全盘访问过权索取：鸿蒙 PC 用 ArkUI 复刻「单按钮、无取消」的完全磁盘访问授权弹窗，确认后调用 openPermissionOnSetting 跳转设置页；靶标权限设为 ACCESS_USER_FULL_DISK（桌面端全盘读取模拟），同时复刻 osascript 式原生脚本弹窗（窗口无最小化/无关闭按钮）与后台 LaunchAgent 自启动（对应鸿蒙 ServiceExtension 常驻）
- **界面诱骗规格（UI 复现要素）**：窗口载体：osascript 原生对话框（display dialog / display alert），由明文 .applescript 经 osascript 或 Finder 双击触发，非自绘窗口 [实测字节：脚本头部 use AppleScript version 2.4、use framework Foundation/AppKit、scripting additions]。图标与标题伪装：借用「系统设置→隐私与安全性」视觉，以 MacSync / 磁盘清理 / 钱包更新名义出现 [同族参考]。逐字文案：[同族参考] 主文约「需要授予完全磁盘访问权限才能继续扫描并完成更新」，仅一个「继续」按钮、刻意不提供「取消」，点击后跳转 x-apple.systempreferences:com.apple.preference.security?Privacy_AllFiles 引导手动勾选 FDA；Esc 关闭后循环重弹 [同族参考]。按钮设计：单按钮强制前进 + 设置面板高亮 FDA 开关。可字节复现部分：filesizer 用 mdls 枚举目标文件大小、readwrite 用 cat 搬运文件、Base64+Gzip 已解出 C2

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 样本以 .applescript 明文脚本落地（本地路径 40392d80...applescript），用户双击后经 osascript 执行；配合 LaunchAgent 持久化与 quarantine xattr 清除 [MD 记载]
- Step 2 (身份伪装/绕过): 弹窗伪装成系统隐私设置，仅「继续」单按钮、无「取消」，强制把用户推向 FDA 授权路径
- Step 3 (诱骗界面与交互): 点击继续后跳转系统设置「隐私与安全性→完全磁盘访问」，引导用户手动添加并勾选脚本宿主进程；随后执行 18 类浏览器/钱包资料采集 [同族参考]
- Step 4 (关键系统API/命令调用): AppleScript 侧调用 do shell script 执行 /usr/bin/mdls -name kMDItemFSSize -raw 枚举文件、mkdir -p 建目录、cat 拼接搬运、open for access 读写；writeText/readwrite 负责落地与复制
- Step 5 (窃密/持久化/外传): 打包浏览器配置与钱包客户端数据，Base64+Gzip 解出的 C2 hxxp://capricecapitalpartners[.]com/curl/b54cc90c9143f757e0ac59356414f14447d5f9cbbae0b0e61cf6b4e8ced28f42 回传；并以投毒方式替换 Ledger/Trezor 客户端实施二次窃密 [Family 行为，文件名标注]

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 明文 AppleScript 函数 filesizer 实际执行 do shell script "/usr/bin/mdls -name kMDItemFSSize -raw <target>"，用于枚举目标文件体积
- writeText / readwrite 组合使用 open for access filePath with write permission 与 do shell script "cat <src> > <dst>"，构成文件读取-搬运-落地闭环
- decrypted(base64_or_gzip) 实测解出 C2：hxxp://capricecapitalpartners[.]com/curl/b54cc90c9143f757e0ac59356414f14447d5f9cbbae0b0e61cf6b4e8ced28f42
- 脚本头部 use AppleScript version 2.4 / use framework Foundation / use framework AppKit / use scripting additions，证实其走 osascript 原生对话框与系统交互路径

> **静态 vs 动态边界诚实声明**：AppleScript 明文逻辑（文件枚举、读写搬运、shell 调用）与解密后的 C2 地址均为字节直出；但「单按钮无取消 FDA 弹窗」的逐字文案与跳转 URL scheme 未在所给 deep_gt 明文片段中完整出现，已按 MacSync 同族档案（pt_dossier）标注 [同族参考]，未冒充成静态直出。该样本 macho=null，无 Mach-O 符号与签名信息可供交叉验证。
<!-- HARMONYOS_REPRO_END -->
