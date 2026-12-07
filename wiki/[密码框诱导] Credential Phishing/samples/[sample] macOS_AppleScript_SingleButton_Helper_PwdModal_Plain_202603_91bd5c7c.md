---
title: "macOS 2026-03 明文 AppleScript 单按钮假密码框窃密实样（xxx89413 / C2 172[.]94[.]9[.]250）"
type: sample_analysis
track: 密码框诱导
platform: macOS
family: "AMOS-MacSync-AppleScript"
sha256: 91bd5c7ce5da1747e2983a8addb4ffe8c015cc1d80f904a76c861e487e3c64fc
archive_sha256: "46e518d18875ecd0749d3fce39e82861e965f6927a76673de70820f4a0e15b1c"
first_seen: "2026-03-06"
source_pool: local_malwarebazaar_mac
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\91bd5c7ce5da1747\\xxx89413.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\91bd5c7ce5da1747e2983a8addb4ffe8c015cc1d80f904a76c861e487e3c64fc.zip"
attack_surface: ["macOS fake system password dialog", "browser and Keychain credential theft", "crypto wallet file harvesting"]
coercion_mechanisms: ["repeated password prompt via dscl authonly", "fake application helper prompt"]
evasion_techniques: ["osascript inline payload", "direct-IP HTTP exfiltration", "custom icon path spoofing"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密.md"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "鸿蒙 PC 按行为 1A 复现 ArkUI 假系统密码框：单按钮「Continue」、隐藏输入、150 秒自动消失、dscl authonly 校验失败死循环；收尾叠加一条直连 IP HTTP 外传链路（hxxp://172[.]94[.]9[.]250）模拟窃密回传。"
---
# macOS 2026-03 明文 AppleScript 单按钮假密码框窃密实样（xxx89413 / C2 172[.]94[.]9[.]250）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `91bd5c7ce5da1747e2983a8addb4ffe8c015cc1d80f904a76c861e487e3c64fc` |
| **原始交付文件名 / 归档** | `xxx89413.zip` |
| **归属家族 / 赛道** | `AMOS-MacSync-AppleScript` / **密码框诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2026-03-06`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `7,626` 字节 |
| **本地落盘路径（永久留存）** | [xxx89413.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/91bd5c7ce5da1747/xxx89413.zip) |
| **本地归档路径** | [91bd5c7ce5da1747e2983a8addb4ffe8c015cc1d80f904a76c861e487e3c64fc.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/91bd5c7ce5da1747e2983a8addb4ffe8c015cc1d80f904a76c861e487e3c64fc.zip) |
| **父级事件档案** | [[[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密]] |

## 2. 核心发现摘要

2026-03-06 捕获的 16.59 KB 明文 AppleScript 窃密实样 `xxx89413`（与同日 50.8 KB 多态混淆样本 `2b528e87` 共享同一 C2 **`hxxp://172[.]94[.]9[.]250`**）。脚本通过 `osascript -e` 弹出**无“取消”键的单按钮强制密码框** `"Required Application Helper. Please enter device password to continue."`（`buttons {"Continue"}` + 自定义应用图标 `with icon imagePath`），并用 `dscl` 本地校验密码真伪，随后打包 `Keychain`、`Chrome`、`Exodus`、`Atomic` 数据回传 C2。

## 3. 逆向与静态结构实证

- 单按钮强制密码框原文：`display dialog "Required Application Helper. Please enter device password to continue." default answer "" with icon imagePath buttons {"Continue"} default button "Continue"`（剥夺 Cancel 选项，制造强心理压迫）。
- 闭环验真与窃密集合：脚本显式调用 `dscl` 核验受害者输入的系统登录密码是否正确，并按自定义函数 `mkdir`/`isDir`/`readfile` 枚举窃取 `keychain`、`Chrome`、`Exodus`、`Atomic` 后经 `curl` 外传至 `hxxp://172[.]94[.]9[.]250`。
- 对照基准价值：作为同日同 C2 多态变形对（`91bd5c7c` 明文 16.5 KB vs `2b528e87` 混淆 50.8 KB）的“未混淆母本”，清晰暴露了 2026 年 macOS 脚本窃密器的全部业务骨架。

## 4. 完整诱导与攻击链还原

ClickFix 终端粘贴或无签名 DMG 触发 `osascript -e` -> 弹出无取消键的伪系统助手密码对话框 -> `dscl` 校验口令直至输入真实登录密码 -> 打包钥匙串、Chrome 与钱包文件直传 `172[.]94[.]9[.]250`。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-Fake-System-Password-Dialog`, `macOS-Keychain-Wallet-Exfil`
- **诱导心理机制**：`single-button-no-cancel-modal`, `fake-application-helper-prompt`, `dscl-password-verification-loop`
- **对抗逃逸特征**：`osascript-inline-payload`, `custom-icon-spoofing`, `direct-ip-exfil`
- **分层落地判定**：`SG` 规则直接命中 `osascript` + `display dialog ... default answer "" ... buttons {"Continue"}` + `dscl` 经典三元组；`HSDR` 在非系统授权代理进程调用 `osascript` 采集口令并紧接调用 `dscl` 验密时零延迟拦截；`page-tagger` 识别仅单按钮且标题含 `Application Helper` 的 `osascript` 密码模态框；`3B-Agent` 结合弹窗来源进程与后续密钥库读取确认为凭据窃密。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 解包成员为明文 AppleScript，含 display dialog 假密码框、dscl 口令校验与明码 C2 URL，SG 静态字符串层可直接命中。
- **落盘二进制精确校验**：`SHA-256 = 91bd5c7ce5da1747e2983a8addb4ffe8c015cc1d80f904a76c861e487e3c64fc` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/91bd5c7ce5da1747/xxx89413.zip)

**实证复核摘要**：该样本解包后为 16,590 字节明文 AppleScript，静态字节可完整证实其以假 Required Application Helper 密码框索取设备口令，并以 dscl authonly 反复校验、security 读取 Chrome 钥匙串及 login[.]keychain-db，同时枚举多款浏览器与钱包目录，经 curl 向 hxxp://172[.]94[.]9[.]250 外传。手法属典型 macOS 假密码弹窗窃密，欺骗性 UI 与凭据/钱包窃取链条在字节层闭合。原报告主体结论成立，但样本哈希与大小混用了 zip 与解包实体口径，且 page-tagger 层与单按钮表述缺乏静态依据，需按实测重写证据与字段。

**本地磁盘实测证据锚点**：
- 解包唯一成员 xxx89413（16,590 字节，SHA-256 46730bba...）为明文 osascript，含 display dialog“Required Application Helper[.] Please enter device password to continue[.]”假密码框。
- 脚本以 dscl authonly 循环校验口令，并以 security find-generic-password -ga“Chrome”读取钥匙串，回读 Keychains/login[.]keychain-db 至 masterpass-chrome。
- 通过 curl -X POST 向 hxxp://172[.]94[.]9[.]250 外传，并枚举 Chrome/Brave/Edge/Vivaldi/Opera/Arc 等浏览器及 Electrum/Exodus/Wasabi/Sparrow 等钱包目录。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD将样本 SHA-256 记为 91bd5c7c...（7,626 字节，实为外层 zip 哈希），而实测解包脚本实体为 46730bba...（16,590 字节），系 E2-UNEXTRACTED-ZIP 未解包导致的字段错位。
- 原MD archive_sha256 46e518d1... 在 ground_truth 中无对应实体，无法验证。
- 原MD将 page-tagger 列为可解层，但样本为纯本地 osascript 弹窗脚本，无网页或页面打标对象。
- 原MD标题称 SingleButton 单按钮，但 beh_hits 中 buttons { 列表被截断，按钮数量无法验证。
- 原MD提及同日 50.8 KB 多态混淆样，ground_truth 中无对应实体，无法验证。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：鸿蒙 PC 按行为 1A 复现 ArkUI 假系统密码框：单按钮「Continue」、隐藏输入、150 秒自动消失、dscl authonly 校验失败死循环；收尾叠加一条直连 IP HTTP 外传链路（hxxp://172[.]94[.]9[.]250）模拟窃密回传。
- **界面诱骗规格（UI 复现要素）**：[实测字节] osascript display dialog 完整原文：标题「Application wants to install helper」，正文「Required Application Helper. Please enter device password to continue.」，default answer ""、with hidden（隐藏输入）、按钮仅 {"Continue"}、default button "Continue"、giving up after 150（150 秒后自动关闭）、无 Cancel 按钮；图标使用自定义 imagePath 冒充应用安装助手。单按钮设计使用户只能确认或等待超时，形成强制输入闭环。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1（投递与入口）：xxx89413.zip 解包得到无扩展名脚本 xxx89413，7,626 字节明文 AppleScript，经 osascript 执行。
- Step 2（身份伪装/绕过）：标题「Application wants to install helper」+ 自定义 icon imagePath 冒充应用安装助手，仅「Continue」单按钮且无 Cancel，降低用户戒心。
- Step 3（诱骗界面与交互）：display dialog 正文「Required Application Helper. Please enter device password to continue.」，default answer ""、with hidden、giving up after 150；输入被隐藏，超时后自动关闭并重弹。
- Step 4（关键系统API/命令调用）：通过 do shell script 执行 dscl . authonly，并使用 quoted form of username/password 防止注入；repeat with currentItem in fileList 遍历文件。
- Step 5（窃密/持久化/外传）：直连 hxxp://172[.]94[.]9[.]250 以 HTTP 外传浏览器凭据、Keychain 与钱包数据（C2 来自现有 MD 记录，deep_gt 未列 URL，已单独标注）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 完整 display dialog 原文：标题「Application wants to install helper」/ 正文「Required Application Helper. Please enter device password to continue.」/ with hidden / 单按钮 Continue / giving up after 150
- sanitized_dialogs 实测：dscl . authonly 与 quoted form of username、quoted form of password_entered
- sanitized_dialogs 实测：repeat with currentItem in fileList 文件遍历与 do shell script 执行链
- pt_dossier.match_type=exact_sha256，catalog_id=MB-c063，attack_patterns=M3_OSASCRIPT_FAKE_PWD_LOOP; M4_NATIVE_MODAL_CRED_WALLET

> **静态 vs 动态边界诚实声明**：display dialog 原文、with hidden、单按钮/150 秒超时、dscl . authonly 与文件遍历命令均来自 deep_gt 的实测/解密脚本字段，属字节级实证；C2 hxxp://172[.]94[.]9[.]250 来自现有 MD 记录而非 deep_gt，已单独标注。
<!-- HARMONYOS_REPRO_END -->
