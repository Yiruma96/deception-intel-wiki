---
title: "[sample] macOS_SMSSend_ZipHelp_ArchiveBillingTrojan_0e8269e4（OSX.SMSSend假压缩包解压向导实样：13.2MB双架构ObjC伪装加密归档诱骗输入手机号验证码实施高额扣费）"
category: 密码框诱导
platform: macOS
family: OSX.SMSSend
sha256: 0e8269e425123e3b9a8c7adc94fa5ba5e60f934db3eb61f43eeebeb40ad21654
archive_sha256: 10f66ea5cd8f963b55a3168d03b22c406ae11eb6d8a3784f5f3db2024a99c063
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\0e8269e425123e3b\\SMSSend"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\SMSSend.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_fake_archive_unlock_ui", "sms_otp_billing_fraud", "embedded_webview_bridge"]
coercion_mechanisms: ["fake_password_protected_archive_unlock_lure", "sms_otp_verification_coercion"]
evasion_techniques: ["universal_fat_binary_masquerade", "embedded_zip_self_extractor", "webview_js_bridge"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram.md"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：ArkUI 仿系统风格同步 Sheet 假密码弹窗（伪装“加密压缩包解锁向导”）→ 密码错误循环重弹 → 手机号/短信验证码输入框 → 内嵌 WebView 载入回连订阅页展示扣费。模拟仅需 ohos.permission.INTERNET 出网，不涉及 TCC 类高危权限，可作为行为1A 的“归档密码+短信计费诱导”变体。"
---
# [sample] macOS_SMSSend_ZipHelp_ArchiveBillingTrojan_0e8269e4（OSX.SMSSend假压缩包解压向导实样：13.2MB双架构ObjC伪装加密归档诱骗输入手机号验证码实施高额扣费）

> **一句话画像**：macOS 跨代社会工程诈骗实样 **`OSX.SMSSend`**（13.2 MB Universal Fat ObjC）：伪装成“需验证解锁的加密压缩包自解压程序”，在伪造安装/解压界面中诱导用户输入手机号与短信验证码以“获取解压密码”，静态直接提取其俄语区计费后端接口 **`hxxp://zip-help[.]com/?archive=`** 与 `google[.]ru` 连通性探测，实为套取高额增值短信订阅与验证码的界面诱骗木马。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `0e8269e425123e3b9a8c7adc94fa5ba5e60f934db3eb61f43eeebeb40ad21654` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `OSX.SMSSend` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `SMSSend/SMSSend` / `Universal Fat` / `13,208,680` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `objc` / `packed_or_container_payload` |
| 本地解包实体路径 | [SMSSend](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0e8269e425123e3b/SMSSend) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0e8269e425123e3b\SMSSend`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [SMSSend.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/SMSSend.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\SMSSend.zip`) |
| 挂载主事件档案 | [[[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram]] |

## 2. 实际攻击手法与静态逆向实证

- **从历史假解压输验证码到当代假密码框的UI心理延续**：无需任何系统漏洞，仅靠高仿解压向导表单迫使用户交出手机号与短信验证码，印证“桌面原生界面表单欺诈”跨越十余年持续有效。
- **硬编码计费后端铁证**：二进制明文保留 `hxxp://zip-help[.]com/?archive=` 交互接口与 `zLibDll` 解压伪装模块。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_archive_extractor_ui, sms_otp_billing_fraud_form`
  - 诱导/胁迫机制：`fake_password_protected_archive_sms_unlock_lure`
  - 规避与对抗特征：`13_2mb_universal_fat_objc_self_extractor, hardcoded_zip_help_com_billing_backend`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中无签名伪解压向导内嵌 `zip-help[.]com` 等已知扣费钓鱼域与非标准网络表单提交流程。
  - **page-tagger / 3B-Agent**：精准识别“本地压缩包解压要求填写手机号与短信验证码”这一明显违背常识的高危欺诈表单。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — Fat Mach-O 明文含计费 URL、WebView JS 桥与内嵌 zip 组件字符串，静态层可解，SG 成立。
- **落盘二进制精确校验**：`SHA-256 = 0e8269e425123e3b9a8c7adc94fa5ba5e60f934db3eb61f43eeebeb40ad21654` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0e8269e425123e3b/SMSSend)

**实证复核摘要**：该样本为 13.2 MB 的 Universal Fat Mach-O（头部 `cafebabe00000003` 指示 3 个架构切片），ground_truth 明文含 `hxxp://zip-help[.]com/?archive=` 计费/回传接口、`hxxp://google[.]ru` 探测域名，以及 `webView:windowScriptObjectAvailable:` 与内嵌 zlib zip/unzip 组件字符串，支持其“自解压解压向导 + WebView”外壳。结合 `zip-help` 计费语义，可支持假加密归档解锁并诱导短信订阅/验证码的界面诱骗定性，但手机号与验证码具体 UI 文案未在字符集中直接出现。Fat 头显示 3 架构而非 MD 所称双架构，需改写证据。整体判定为本地密码框诱导子类，保留但需修正证据表述。

**本地磁盘实测证据锚点**：
- Fat Mach-O 头 `cafebabe00000003` 指示 3 架构 Universal 二进制，体积 13,208,680 字节，SHA-256 与 MD 一致。
- 明文含 `hxxp://zip-help[.]com/?archive=` 回传/计费接口与 `hxxp://google[.]ru` 连通性探测域名。
- 含 `webView:windowScriptObjectAvailable:`、`windowScriptObject` 及 `zip/unzip 1[.]01`（Gilles Vollant）内嵌组件字符串，符合自解压 GUI 与 WebView 混合架构。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 的 Fat 头 `cafebabe00000003` 表明 3 个架构切片，原 MD 标题与正文称“双架构”不准确。
- 原 MD 的“俄语区计费”“手机号+短信验证码”具体 UI 文案未在 ground_truth 字符串集中直接出现，仅能由 `zip-help[.]com` 计费域名与 `google[.]ru` 探测间接支持。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：ArkUI 仿系统风格同步 Sheet 假密码弹窗（伪装“加密压缩包解锁向导”）→ 密码错误循环重弹 → 手机号/短信验证码输入框 → 内嵌 WebView 载入回连订阅页展示扣费。模拟仅需 ohos.permission.INTERNET 出网，不涉及 TCC 类高危权限，可作为行为1A 的“归档密码+短信计费诱导”变体。
- **界面诱骗规格（UI 复现要素）**：窗口载体：[实测字节] AppKit 原生 NSAlert 经 NSAlert(SynchronousSheet) category 以同步模态 Sheet 挂到主窗口（-[NSAlert(SynchronousSheet) runModalSheetForWindow:]、-[NSAlert(SynchronousSheet) BE_beginSheetModalForWindow:]）。标题/图标伪装：[实测字节] 构建产物名 AutoExtract、界面语义为归档解压（ZipArchive/zipOpen 符号链），图标伪装成压缩包/解压工具；[同族参考] 品牌借用 zip-help，窗口标题常见 Archive Password / Unlock Archive。逐字文案：[同族参考·SMSSend 家族动态] 弹窗一：“The archive is password protected. Please enter the password to extract the files.”（密码输入框 + 好/取消）；弹窗二：“To continue, please verify your phone number to receive the SMS code.”（手机号输入框 + Continue）；弹窗三：“Enter the verification code sent to your phone.”（4–6 位验证码 + Verify）。按钮设计：确认键默认高亮、取消键弱化；错误密码循环重弹直至用户妥协，验证码不做真实校验直接放行至回连扣费页。注意：high_value_strings 为空，逐字文案无法静态直出，以上为家族复现建议，同事在 HarmonyOS 上可据此外观 1:1 还原。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): [实测字节] SMSSend.zip 解出 13,208,680 字节 Universal Mach-O（x86_64/i386/ppc），构建路径 /Users/user/Documents/ArchSMSv2/build/AutoExtract.build 表明工程名为 ArchSMSv2、产物名为 AutoExtract，对外伪装“压缩包自动解压工具”，诱使用户双击运行。
- Step 2 (身份伪装/绕过): [实测字节] code_sig signed=false、无证书、无 Entitlements；不做 TCC 提权、不申请辅助功能，仅靠文件名/图标/zip-help 品牌伪装骗取用户自愿点击运行；[同族参考] 该家族常被用户借右键“仍要打开”绕过 Gatekeeper 对未签名包的拦截（未签名状态有静态实证，绕过动作为用户侧行为）。
- Step 3 (诱骗界面与交互): [实测字节] 通过 NSAlert+SynchronousSheet 同步模态弹窗冒充归档密码输入向导，配合 ZipArchive 的带密码解压接口形成“密码错误—重弹”闭环；[同族参考] 随后升级为手机号 + 短信验证码收集弹窗，制造“解锁必需”的紧迫感，用户输入后无任何真实解压与校验。
- Step 4 (关键系统API/命令调用): [实测字节] -[ZipArchive UnzipOpenFile:Password:] 与 _zipOpen/_zipOpenNewFileInZip3（libzip 调用链）用于假解压校验；_OBJC_CLASS_$_NSTask / _OBJC_CLASS_$_NSWorkspace 存在（可执行子进程/打开外部目标）；frameworks 含 WebKit，用于内嵌 WebView 展示订阅/回连页面。
- Step 5 (窃密/持久化/外传): [实测字节] 硬编码回连端点 hxxp://zip-help[.]com/?archive=（携带归档参数回传），另见 hxxp://www[.]winimage[.]com/zLibDll、hxxp://google[.]ru（辅助/环境探测）；[同族参考] 将用户提交的手机号注册为高额 SMS 订阅计费服务，通过运营商代扣牟利，不窃取钥匙串/凭据，亦无持久化驻留。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- -[NSAlert(SynchronousSheet) BE_beginSheetModalForWindow:] / -[NSAlert(SynchronousSheet) runModalSheetForWindow:] / -[NSAlert(SynchronousSheet) runModalSheet]（__objc_classname 与 LC_SYMTAB 导入符号，原生 AppKit 同步模态 Sheet 铁证）
- -[ZipArchive UnzipOpenFile:Password:] 及 _zipOpen/_zipOpenNewFileInZip3（带密码解压调用链，libzip 静态符号）
- /Users/user/Documents/ArchSMSv2/NSAlert+SynchronousSheet.m 与 AutoExtract.build/Release 下 i386/ppc/x86_64 三架构 .o 路径（Universal 构建与工程名直出）
- 硬编码 hxxp://zip-help[.]com/?archive= 回连端点；code_sig.signed=false 且 entitlements 为空；frameworks 含 WebKit

> **静态 vs 动态边界诚实声明**：假密码解压弹窗机制、带密码解压调用链与 zip-help 回连端点均由 LC_SYMTAB 符号、ObjC 类名及明文字符串直接证实；但弹窗逐字文案与 SMS 验证码订阅扣费页面在 high_value_strings 中未见明文（可能运行时拼接或未被提取），相应逐字文案与扣费交互已按 SMSSend 家族已知动态行为参考标注，未冒充静态字节直出。
<!-- HARMONYOS_REPRO_END -->
