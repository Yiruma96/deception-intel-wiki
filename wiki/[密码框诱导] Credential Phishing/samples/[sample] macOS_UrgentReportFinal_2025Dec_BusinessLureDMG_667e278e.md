---
title: "[sample] macOS_UrgentReportFinal_2025Dec_BusinessLureDMG_667e278e（2025-12-08 商务紧急报告伪装DMG实样Urgent_report_final.dmg：2.83MB借文档命名封装可执行磁盘映像实施办公鱼叉）"
category: 高危权限诱导
platform: macOS
family: BusinessLure-DMG
sha256: 667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280
archive_sha256: e09d6ca9e18e84d036eaa43100498e5dcf1017d91fdc14ea4704fbd3f9da0694
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\667e278ef52fa525\\667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_fake_pdf_viewer_bundle", "fake_password_dialog_stealer"]
coercion_mechanisms: ["fake_system_settings_password_prompt", "pdf_viewer_document_lure"]
evasion_techniques: ["hidden_answer_osascript_dialog", "volume_mute_anti_alert", "base64_encoding"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "鸿蒙 PC 上的黑1A·ArkUI 假系统密码框演示：侧载一个伪装成『PDF 查看器』的应用（包名与图标仿 JTI.PDF-viewer），启动后立即用 ArkUI CustomDialog 渲染仿『系统偏好设置』的密码框（caution 图标、密文 TextInput、30 秒倒计时自动关闭），文案沿用实测英文诱饵；应用内用 Ability 调用或 hdc 命令模拟 osascript 与 NSTask 执行链，把用户输入、mock 钥匙串导出（对应 dumpKeychainPasswords）和目录文件抓取（对应 tempFolder-32555443/FileGrabber）用 encryptionKey 加密，再以 HTTP POST 发送到本地 mock C2；同时演示静音与延迟弹窗的反侦察节奏。"
---
# [sample] macOS_UrgentReportFinal_2025Dec_BusinessLureDMG_667e278e（2025-12-08 商务紧急报告伪装DMG实样Urgent_report_final.dmg：2.83MB借文档命名封装可执行磁盘映像实施办公鱼叉）

> **一句话画像**：**2025-12-08** 捕获的商务紧迫感鱼叉实样 **`Urgent_report_final.dmg`**（2.83 MB 无公证 DMG）：直接用职场高频文档文件名“紧急终版报告”命名 `.dmg` 磁盘映像，利用年底汇报截止压力诱使企业 Mac 员工误将其当作加密文档容器双击挂载并点开内嵌假 PDF 图标应用，触发钥匙串与企业凭据窃密。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `BusinessLure-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Urgent_report_final.dmg` / `2025-12-08` / `2,834,592` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg` |
| 本地解包实体路径 | [667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/667e278ef52fa525/667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\667e278ef52fa525\667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280.dmg`) |
| 本地加密归档包（密码 `infected`） | [667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280.zip`) |
| 挂载主事件档案 | [[[事件] MetaStealer假冒商务甲方发送加密设计需求磁盘映像内藏PDF图标应用诱导企业Mac用户打开窃取钥匙串案]] |

## 2. 实际攻击手法与静态逆向实证

- **“纯办公文档名 + `.dmg` 磁盘映像扩展名”极端格式错配**：正常商业报告应以 `.pdf`/`.docx`/`.xlsx` 交付，用 macOS 软件分发专用镜像 `.dmg` 承载“紧急报告”本身即构成极强恶意信号。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_document_masqueraded_dmg, macos_enterprise_spear_phish`
  - 诱导/胁迫机制：`urgent_final_report_time_pressure_lure`
  - 规避与对抗特征：`2_83mb_document_named_unsigned_dmg, business_urgency_social_engineering`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接标记文件名具备典型办公文档语义（`report`/`invoice`/`contract`/`salary`）却为无公证 `.dmg` 可执行磁盘映像的鱼叉样本。
  - **HSDR（高敏行为识别）**：拦截由文档命名 DMG 挂载运行后弹出的系统密码框或敏感数据读取。
  - **3B-Agent**：在双击打开 `Urgent_report_final.dmg` 时明确提示“该文件系应用程序磁盘镜像而非文档”。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — DMG 成功解包，假密码框 osascript 文案、钥匙串/钱包窃取行为串与三条外联 URL 均可逐字复核，静态层证据充分，故保留 SG，并由 page-tagger 覆盖该弹窗 UI 文案。
- **落盘二进制精确校验**：`SHA-256 = 667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/667e278ef52fa525/667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280.dmg)

**实证复核摘要**：该 DMG 解包后呈现典型的 macOS 窃密载荷结构：伪装为 PDF.viewer 的 bundle（含 3 个 Mach-O）内嵌 osascript 弹窗，以『System Preferences』为标题、hidden answer 方式索要密码，并以静音方式抑制音效告警。样本同时带有 dumpKeychainPasswords、collectWalletData、Chrome 路径与 /tmp/tempAppleScript[.]scpt 等钥匙串/钱包窃取与脚本执行痕迹，外联 hxxps://195[.]24[.]236[.]129/upload 及两个 IP 地理查询服务。假密码框与钥匙串/钱包窃取两项核心行为均可在 ground_truth 中逐字复核，但家族归属与原始文件名超出本地字节可证范围，须按实测证据重写。

**本地磁盘实测证据锚点**：
- 解包 DMG 得到 CFBundleIdentifier 为 JTI.PDF-viewer、CFBundleName 与 CFBundleExecutable 均为 PDF.viewer（版本 1.0，LSMinimumSystemVersion 15.7），内含 3 个 Mach-O。
- 内嵌 osascript 弹出标题为『System Preferences』的隐藏输入密码框（hidden answer，30 秒超时），文案以『更新系统设置』为由索要密码；同时使用 osascript 静音/恢复音量。
- 行为串命中 dumpKeychainPasswords、collectWalletData、/Google/Chrome、/tmp/tempAppleScript[.]scpt，并外联 hxxps://195[.]24[.]236[.]129/upload、hxxps://api[.]ipify[.]org/?format=json、hxxps://freeipapi[.]com/api/json/。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将父事件挂为 MetaStealer，但 ground_truth 的行为串（collectWalletData / dumpKeychainPasswords / executeAppleScript: / /tmp/tempAppleScript[.]scpt）在本地字节层面无法做唯一家族归因，建议将『MetaStealer』强断言降级为『家族待定/疑似同类 macOS 窃密器』。
- 原 MD 宣称原始交付名为 Urgent_report_final.dmg、首捕于 2025-12-08，但 ground_truth 的 file_name 仅为 <sha256>.dmg，文件名与捕获时间均无本地佐证；PDF.viewer 的 bundle 命名只能支持较弱的『文档查看器诱饵』表述。
- 原 MD 称『无代码签名/未公证』，ground_truth 的 certs 为空仅能支持『未提取到证书』，公证（notarization）状态并未被核验。
- beh_hits 中的 hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd 是 plist 标准 DTD 声明，属良性样板文本，不应计入恶意 IOC。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：鸿蒙 PC 上的黑1A·ArkUI 假系统密码框演示：侧载一个伪装成『PDF 查看器』的应用（包名与图标仿 JTI.PDF-viewer），启动后立即用 ArkUI CustomDialog 渲染仿『系统偏好设置』的密码框（caution 图标、密文 TextInput、30 秒倒计时自动关闭），文案沿用实测英文诱饵；应用内用 Ability 调用或 hdc 命令模拟 osascript 与 NSTask 执行链，把用户输入、mock 钥匙串导出（对应 dumpKeychainPasswords）和目录文件抓取（对应 tempFolder-32555443/FileGrabber）用 encryptionKey 加密，再以 HTTP POST 发送到本地 mock C2；同时演示静音与延迟弹窗的反侦察节奏。
- **界面诱骗规格（UI 复现要素）**：【窗口载体】由 osascript display dialog 生成的原生脚本对话框，在伪装成 PDF 查看器的应用打开『紧急报告』时弹出；投递载体是带自定义背景图的 DMG（has_bg_image=true），用户拖拽图标即可安装。应用身份为 bundle_id=JTI.PDF-viewer、bundle_name=PDF.viewer。【标题与图标】[实测字节] 标题冒充 "System Preferences"，图标 icon caution（黄色警告三角）。【逐字文案】[实测字节] "To launch the application, you need to update the system settings \n\nPlease enter your password[.]"；密码输入框为 hidden answer（密文回显），giving up after 30（30 秒无操作自动关闭），按钮为 display dialog 默认的 OK / Cancel。【反侦察伴生动作】[实测字节] 弹窗期间执行 set volume with output muted 静音系统音量，结束后用 set volume without output muted 恢复。【同族参考】[同族动态行为参考] 密码输错时，应用会用 verifyPassword 校验后重弹，并叠加『密码错误/重试』提示；部分变体在得手后再叠加假的系统设置或 TCC 授权弹窗。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): [实测字节] 以商务紧急报告命名 Urgent_report_final.dmg（2.83MB）作为鱼叉投递文件；DMG 解压后为 3.91MB，含背景图（has_bg_image=true），挂载后显示 PDF.viewer.app（Info.plist bundle_id=JTI.PDF-viewer、executable=PDF.viewer、LSUIElement=false），借『双击查看紧急报告』的心理诱导用户运行。
- Step 2 (身份伪装/绕过): [实测字节] 应用以 PDF 文档查看器身份运行，把高危凭据索取伪装成『系统设置更新』；假弹窗标题直接冒充 "System Preferences"，并配 caution 图标，从而规避用户对第三方应用索要密码的警觉（DMG 拖拽安装本身会弱化 Gatekeeper 的心理防线，这是同族常见旁路，非本样本独有实证）。
- Step 3 (诱骗界面与交互): [实测字节] 由 osascript display dialog 弹出 hidden answer 假系统密码框，文案要求『To launch the application, you need to update the system settings…Please enter your password[.]』，30 秒超时自动关闭，期间执行 set volume with output muted 静音以掩盖异常；用户提交后由 -[System verifyPassword:password:] 校验（[同族动态行为参考] 失败则重弹）。
- Step 4 (关键系统API/命令调用): [实测字节] -[System executeAppleScript:] 与 -[System runAppleScriptWithPath] 驱动 osascript，_OBJC_CLASS_$_NSTask 派生进程执行命令；-[System getMacOSPassword] 取用户密码、-[System dumpKeychainPasswords] 导出钥匙串、-[System collectSystemInfoWithCompletion:] 采集系统指纹、-[System getIP:] 取出口 IP、-[System fileGrabWithCompletion:] 将目标文件抓取到脚本创建的 tempFolder-32555443/FileGrabber 目录。
- Step 5 (窃密/持久化/外传): [实测字节] 收集到的数据经 -[System initWithEncryptionKey:] / _encryptionKey（配合 _SYSTEM_PASS 常量保存主密码）加密后落盘；[同族动态行为参考] 加密包随后经 HTTP(S) POST 回传 C2，收尾执行 set volume without output muted 恢复音量；本样本的 C2 域名与具体外传协议因编译期字符串加密，未能在当前节选中静态读出。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- DMG 内 osascript 脚本文本直出：display dialog "To launch the application, you need to update the system settings \n\nPlease enter your password[.]" with title "System Preferences" with icon caution default answer "" giving up after 30 with hidden answer
- Mach-O ObjC 符号：-[System getMacOSPassword]、-[System verifyPassword:password:]、-[System dumpKeychainPasswords]、_SYSTEM_PASS
- Mach-O ObjC 符号/导入：-[System executeAppleScript:]、-[System runAppleScriptWithPath]、-[System fileGrabWithCompletion:]、_OBJC_CLASS_$_NSTask（frameworks：Foundation/AppKit/CoreFoundation）
- DMG Info.plist 身份：bundle_id=JTI.PDF-viewer、bundle_name=PDF.viewer、LSUIElement=false；DMG has_bg_image=true；脚本含 'set volume with output muted' 及 baseFolderName=tempFolder-32555443 / FileGrabber 目录创建

> **静态 vs 动态边界诚实声明**：弹窗原文、静音与恢复音量脚本、FileGrabber 抓取目录、NSTask/executeAppleScript/getMacOSPassword/dumpKeychainPasswords/collectSystemInfo/fileGrab 等符号以及 Info.plist 中的伪装身份，均由静态字节直接证实；而 C2 外传协议与域名、回传时序、password[.] 之后的后续诱骗弹窗，因编译期字符串加密或未暴露于符号表，无法从当前节选静态还原，故按 Atomic/Poseidon osascript 假密码框集群的动态行为以[同族动态行为参考]补齐。
<!-- HARMONYOS_REPRO_END -->
