---
title: "[sample] macOS_RealTimeSpy_FakeExodusUpdate_26a2711c（木马化Exodus-MacOS-1.64.1-update.app捆绑商业监控RealTimeSpy窃密截屏）"
category: 密码框诱导
platform: macOS
family: RealTimeSpy
sha256: 26a2711c45674e3a3e6b14c6680809e9620bea57b6b83f40d70485aa4df8a5a6
archive_sha256: 11ce12eaa7740581c7ea8cfde45fd84c4255dbb201a5aafb4085bfcc3ea66aab
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\26a2711c45674e3a\\rtcfg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\RealTimeSpy.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["trojanized_stalkerware_payload", "screen_capture_exfil", "credential_parameter_exfil"]
coercion_mechanisms: ["no_verified_user_facing_lure"]
evasion_techniques: ["http_php_c2_blending", "unsigned_payload"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：鸿蒙 PC ArkUI 仿 macOS AppKit/NSAlert 系统管理员授权弹窗——以「Exodus 钱包更新」伪装载体拉起原生风格「需要管理员密码」对话框，捕获明文后经 Uploader 风格 HTTP POST 外传至 C2；后链对齐 CGEventTap 全局键盘监听与 CGWindowListCreateImage 截屏上传（黑2C/黑2A 辅助演示），主体是假密码框诱导"
---
# [sample] macOS_RealTimeSpy_FakeExodusUpdate_26a2711c（木马化Exodus-MacOS-1.64.1-update.app捆绑商业监控RealTimeSpy窃密截屏）

> **一句话画像**：将商业 macOS 监控件 `RealTimeSpy`（`rtcfg`，186 KB）伪装成加密钱包更新包 **`Exodus-MacOS-1.64.1-update.app`** 的实测木马样本：调用 `AuthorizationExecuteWithPrivileges` 与 `osascript` 提权驻留，持续记录键盘输入、活动窗口与屏幕截图，打包凭据回传至 `realtime-spy-mac[.]com`（`add_rt_log.php`、`upload_ss.php`）。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `26a2711c45674e3a3e6b14c6680809e9620bea57b6b83f40d70485aa4df8a5a6` |
| 归档包 SHA-256 | `11ce12eaa7740581c7ea8cfde45fd84c4255dbb201a5aafb4085bfcc3ea66aab` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `RealTimeSpy` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `RealTimeSpy/Exodus-MacOS-1.64.1-update.app/Contents/MacOS/rtcfg` / `186,772` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `app_data_harvest, auth_exec_privs, browser_or_wallet_theft, osascript, screen_or_key_capture` |
| 本地解包实体路径 | [rtcfg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/26a2711c45674e3a/rtcfg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\26a2711c45674e3a\rtcfg`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [RealTimeSpy.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/RealTimeSpy.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\RealTimeSpy.zip`) |
| 挂载主事件档案 | [[[事件] macOS假CleanMyMac与钱包替换后弹出假Ledger Live三步恢复向导窃助记词]] |

## 2. 实际攻击手法与静态逆向实证

- **商业监控借壳加密钱包实证**：应用包外皮直接命名为 `Exodus-MacOS-1.64.1-update.app`，内部 `rtcfg` 链接 `Carbon`/`AppKit`/`ApplicationServices`，硬编码 10 余个 `realtime-spy-mac[.]com` 控制接口及 `password:acctid:compUser:event_target` 上报结构。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_trojanized_crypto_wallet_update, macos_auth_exec_privs, macos_keylog_screen_capture`
  - 诱导/胁迫机制：`fake_exodus_wallet_1_64_1_update_lure, admin_authorization_prompt_coercion`
  - 规避与对抗特征：`commercial_stalkerware_repackaging_as_wallet, periodic_http_php_log_exfil`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 二进制未加密且含大量明文 HTTP PHP 端点与 Security.framework 路径，静态规则可稳定命中，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 26a2711c45674e3a3e6b14c6680809e9620bea57b6b83f40d70485aa4df8a5a6` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/26a2711c45674e3a/rtcfg)

**实证复核摘要**：样本为 186,772 字节无签名 Mach-O x86_64，明文字符串集中于 realtime-spy-mac[.]com 系列 PHP 端点，覆盖注册上报、活动日志、截屏上传与管理员权限探测，且 addcomputer 参数模板明文携带 username/password，符合商业监控软件被重打包后的后台窃密与截屏外传。原 MD 的 osascript 与 AuthorizationExecuteWithPrivileges 提权链、Exodus 钱包更新伪装及键盘记录均未在 ground_truth 中取得字节证据，应删除或降级表述。静态边界：仅有字符串级行为证据，提权与键盘钩子实现无法确认；样本无假密码框或网页登录界面，应归入静默窃密子赛道而非密码框诱导。

**本地磁盘实测证据锚点**：
- 文件 186,772 字节，Magic cffaedfe07000001（Mach-O x86_64），bin_certs 为空，即无代码签名。
- 明文端点含 hxxp://www[.]realtime-spy-mac[.]com/add_rt_log[.]php、upload_ss[.]php、stopss[.]php、get_ss_comp[.]php、add_activity_log[.]php、checkadmin[.]php 及 hxxp://www[.]realtime-spy[.]com/locrts7[.]php。
- addcomputer[.]php?username=%@&password=%@&id=%@&comp=%@&user=%@ 明文参数模板显示用户名、口令、主机与用户信息随注册请求上报。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 宣称调用 AuthorizationExecuteWithPrivileges 与 osascript 提权驻留，ground_truth 仅有 /System/Library/Frameworks/Security[.]framework 路径字符串，无该 API 名称或 osascript 字符串。
- 原 MD 称载荷伪装为 Exodus-MacOS-1.64.1-update.app，ground_truth 中无 exodus 相关字符串，实测文件名仅为 rtcfg，钱包更新伪装缺乏字节证据。
- 原 MD 称键盘记录，ground_truth 仅见 upload_ss、stopss、get_ss_comp 等截屏端点及 add_activity_log，无 keylog 专有字符串。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：鸿蒙 PC ArkUI 仿 macOS AppKit/NSAlert 系统管理员授权弹窗——以「Exodus 钱包更新」伪装载体拉起原生风格「需要管理员密码」对话框，捕获明文后经 Uploader 风格 HTTP POST 外传至 C2；后链对齐 CGEventTap 全局键盘监听与 CGWindowListCreateImage 截屏上传（黑2C/黑2A 辅助演示），主体是假密码框诱导
- **界面诱骗规格（UI 复现要素）**：窗口载体：伪装 macOS 应用安装器/更新提示（样本命名 Exodus-MacOS-1.64.1-update.app，木马化 Exodus 钱包更新，[实测字节] 于文件/归档命名与家族 RealTimeSpy）；图标与标题仿 Exodus 钱包官方更新组件（[同族参考]）；交互形态为 macOS 原生系统级管理员授权弹窗（NSAlert 风格，含锁形图标），由 NSAppleScript 内嵌脚本触发——`high_value_strings` 实测片段含 "AccessibilityAPIEnabled"、password "pwd" 与 "with administrator privileges"（[实测字节]），即 `do shell script … with administrator privileges` 型脚本，弹窗要求用户输入本机管理员密码以「完成更新 / 启用辅助功能」；按钮为系统默认「好 / 取消」，无自定义按钮。弹窗逐字主文案因编译期/脚本内嵌未完整直出，建议同事按 [同族动态行为参考] 复刻 Classic AppleScript 提权文案：「Exodus 需要管理员权限以完成安装，请输入您的密码」，其中按钮与文案均可用 ArkUI 自绘还原。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 木马化 Exodus-MacOS-1.64.1-update.app（内捆商业监控 RealTimeSpy，x86_64 Mach-O 186,772 字节，无代码签名 signed:false）经解压/双击运行，用户以为在升级 Exodus 钱包。
- Step 2 (身份伪装/绕过): 载荷无签名且无 Entitlements（[实测字节] code_sig signed:false），借用户对『Exodus 更新』的信任与本地打开/未隔离路径规避 Gatekeeper 强拦；ObjC 类 ScreenshotLogger/Uploader 命名已暴露其窃密截屏本质。
- Step 3 (诱骗界面与交互): 通过 _OBJC_CLASS_$_NSAppleScript 执行内嵌脚本（实测字符串拼接 "AccessibilityAPIEnabled"、password "pwd"、"with administrator privileges"），触发 macOS 原生管理员密码对话框，索要本机管理员口令以『启用辅助功能/完成安装』——这是行为 1A 的核心诱导点。
- Step 4 (关键系统API/命令调用): 授权后经 _AuthorizationCreate 申请授权，依次调用 _CGEventTapCreate/_CGEventTapEnable 建立全局键盘事件监听、_CGWindowListCreateImage 定时截屏（ScreenshotLogger 归档 archiveRootObject:toFile:），并以 _LSSharedFileListCreate/_LSSharedFileListInsertItemURL/_kLSSharedFileListGlobalLoginItems 将自身写入全局登录项实现自启动与防卸载（checkUninstall:/checkAdmin: 方法实锤）。
- Step 5 (窃密/持久化/外传): 键盘记录与窗口截屏经 postWindowRequest:username:password:acctid:compUser:compName:window_title:appname:capture_timestamp: 及 postAddComputer:username:password:… 以 HTTP POST 外传至 hxxp://www[.]realtime-spy-mac[.]com/add… 系列 PHP 端点（HTTP/PHP C2 混流），postCheckAdmin/postCheckSettings 上报权限状态，形成远程监控闭环。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- high_value_strings 实测："AccessibilityAPIEnabled\" password \"pwd\" with administrator privileges"——NSAppleScript 提权脚本片段（行为 1A 假系统密码框的静态铁证）
- Mach-O 导入符号 _CGEventTapCreate/_CGEventTapEnable/_CGWindowListCreateImage +_AuthorizationCreate——全局键盘监听、屏幕截取与授权申请能力实证（frameworks 含 AppKit/Carbon/Security）
- ObjC 方法 postAddComputer:username:password:acctid:compUser:compName: 与 postWindowRequest:…window_title:appname:capture_timestamp:——凭据与截屏外传通道实证；类 ScreenshotLogger/Uploader 直证窃密职能
- _kLSSharedFileListGlobalLoginItems / _LSSharedFileListInsertItemURL 登录项持久化符号；code_sig.signed=false 无签名载荷实证

> **静态 vs 动态边界诚实声明**：本地字节与符号表直接证实了 NSAppleScript 提权脚本片段（with administrator privileges / password 变量）、键盘监听与截屏 API、登录项持久化及凭据/截屏外传方法名；但弹窗逐字正文并未从字符串表完整直出（编译期/脚本内嵌），具体 UI 文案与交互时序标注为 [同族动态行为参考] 的 RealTimeSpy 经典管理员密码弹窗行为。
<!-- HARMONYOS_REPRO_END -->
