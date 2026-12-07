---
title: "[sample] macOS_ChillyHell_2025SignedBackdoor_9a2f76fe（2025 Jamf披露有效签名模块化后门ChillyHell：Developer ID Maxim Sudakov与LaunchAgents持久化）"
category: 高危权限诱导
platform: macOS
family: ChillyHell
sha256: 9a2f76fecb290b94b214e8a61d0008690f56e2326901ed7fa67b2f8f035d8953
archive_sha256: 0c529d7549cb0f758cab5fd8849e8b4d22a4cd13e09ba53cea4b927b7203eee9
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9a2f76fecb290b94\\applet"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\ChillyHell.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["developer_id_signed_macho_payload", "user_account_enumeration"]
coercion_mechanisms: ["trusted_developer_id_signature_abuse", "signed_utility_masquerade"]
evasion_techniques: ["valid_apple_developer_id_signing", "generic_applet_template_masquerade", "sparse_plaintext_strings"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_a11y_domino_antirevoke
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为4·设备控制级联自授权/防撤权"
harmony_demo_mapping: "黑4·设备控制级联/防撤权：鸿蒙 PC 侧载应用伪装“系统服务/组件安装器”，申请 ohos.permission.CONTROL_DEVICE 并注册开机自启与后台常驻任务，模拟 LaunchDaemon(root) 常驻、launchctl load -F/unload -F 的服务接管与强制卸载式防撤权；同时模拟 dscl 全量本地账户枚举（鸿蒙账户/用户目录查询）。"
---
# [sample] macOS_ChillyHell_2025SignedBackdoor_9a2f76fe（2025 Jamf披露有效签名模块化后门ChillyHell：Developer ID Maxim Sudakov与LaunchAgents持久化）

> **一句话画像**：2025 年 Jamf Threat Labs 披露的模块化 macOS 后门 `ChillyHell` 实样（`applet.app`，361 KB）：持有有效苹果证书 **`Developer ID Application: Maxim Sudakov (R868N47FV5)`** 却保留占位 Bundle ID `com.example.www`，穿透 Gatekeeper 与公证检查后通过 `LaunchAgents` 长期驻留并接收模块化远控指令。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `9a2f76fecb290b94b214e8a61d0008690f56e2326901ed7fa67b2f8f035d8953` |
| 归档包 SHA-256 | `0c529d7549cb0f758cab5fd8849e8b4d22a4cd13e09ba53cea4b927b7203eee9` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `ChillyHell` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `ChillyHell/applet.app/Contents/MacOS/applet` / `361,680` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Developer ID Application: Maxim Sudakov (R868N47FV5)` (`id=com.example.www`) |
| Bundle ID / 名称 / 隐身标记 | `com.example.www` / `applet` / `LSUIElement=None` |
| 静态高敏行为命中 | `launchd` |
| 本地解包实体路径 | [applet](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9a2f76fecb290b94/applet) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9a2f76fecb290b94\applet`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [ChillyHell.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/ChillyHell.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ChillyHell.zip`) |
| 挂载主事件档案 | [[[事件] OSX.FairyTale伪装签名拼写检查器通过Gatekeeper后调用AppleScript提权并异或解码xattr剥离隔离标记案]] |

## 2. 实际攻击手法与静态逆向实证

- **与 `PureLand` 同现 `com.example.www` 占位 Bundle ID**：有效个人签名配粗糙默认 Xcode 工程标识符 `com.example.www` 是灰黑产签名载荷的高置信度异常信号。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_signed_modular_backdoor, macos_launchagent_persistence`
  - 诱导/胁迫机制：`signed_applet_utility_masquerade`
  - 规避与对抗特征：`valid_apple_developer_id_maxim_sudakov, placeholder_com_example_www_bundle_id`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该 Mach-O 虽为编译产物，但仍保留 dscl 账户枚举与 google[.]com 等明文行为串，SG 可据此提取有限静态特征，因此保留；但持久化与远控逻辑不在明文串中，SG 不能单独定案。
- **落盘二进制精确校验**：`SHA-256 = 9a2f76fecb290b94b214e8a61d0008690f56e2326901ed7fa67b2f8f035d8953` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9a2f76fecb290b94/applet)

**实证复核摘要**：本地实测该样本为 361,680 字节的 x86_64 Mach-O applet，SHA-256 与原报告一致，签名链为有效的 Apple Developer ID Application: Maxim Sudakov (R868N47FV5)，可以确认其借助合法的开发者签名获取系统信任。样本中可读的明文串只暴露了 dscl 账户枚举、google[.]com 访问与 Apple 证书校验地址，未见 LaunchAgents 持久化、模块化远控指令或 C2 明文，因此静态可解的深度止于签名信任滥用与账户发现这一行为边界。所以「模块化后门—LaunchAgents 持久化」的定性主要沿用了 Jamf 的外部披露，本地字节不足以独立复现该行为链，报告应据此收敛证据口径。

**本地磁盘实测证据锚点**：
- 本地实测写入磁盘的文件为 361,680 字节 Mach-O（magic `cffaedfe07000001`，CPU 类型 x86_64），SHA-256 为 `9a2f76fecb290b94b214e8a61d0008690f56e2326901ed7fa67b2f8f035d8953`，与原报告一致。
- 签名链实测包含 `Developer ID Application: Maxim Sudakov (R868N47FV5)`，由 Apple Developer ID Certification Authority 签发，证书主体与 MD 一致。
- 明文行为串仅见 `dscl -plist . -readall /Users RecordName UniqueID UserShell NFSHomeDirectory` 账户枚举、`hxxps://google[.]com/` 外联及 Apple CRL/OCSP 校验地址，未出现 LaunchAgents、launchctl 或远控 C2 明文。

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称 `LaunchAgents` 持久化、模块化远控指令及「静态高敏行为命中 launchd」，但 ground_truth 的 bin_beh 中既没有 launchd/LaunchAgents/launchctl 字符串，也没有 C2 域名，上述行为无法由本地字节验证，只能追溯到 Jamf 外部报告。
- MD 标注 Bundle ID `com.example.www`、`LSUIElement=None`，而 ground_truth 未提供 Info.plist/Bundle ID 字段，也没有对应明文串，因此这些说法属于未经实证的断言。
- MD 称样本「穿透 Gatekeeper 与公证检查」，但实测只能确认 Developer ID 证书链，既未见公证票据（notarization ticket），也未见 Gatekeeper 绕过的字节证据。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为4·设备控制级联自授权/防撤权`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_a11y_domino_antirevoke`）
- **对应鸿蒙 PC 模拟目标**：黑4·设备控制级联/防撤权：鸿蒙 PC 侧载应用伪装“系统服务/组件安装器”，申请 ohos.permission.CONTROL_DEVICE 并注册开机自启与后台常驻任务，模拟 LaunchDaemon(root) 常驻、launchctl load -F/unload -F 的服务接管与强制卸载式防撤权；同时模拟 dscl 全量本地账户枚举（鸿蒙账户/用户目录查询）。
- **界面诱骗规格（UI 复现要素）**：窗口载体[实测字节]：通用 AppleScript applet 外壳（signing_id=com.example.www，模板化、无自有品牌；LSUIElement=false，无 Entitlements），以普通前台 .app 双击运行。标题/图标伪装[实测字节+同族参考]：不冒充 Apple 系统组件，而借有效 Developer ID Application: Maxim Sudakov (R868N47FV5) 让 Gatekeeper 显示“已验签开发者”，伪装可信工具/安装器。逐字文案[静态边界]：deep_gt 的 decrypted 为空、sanitized_dialogs 为空，无法给出弹窗原文；但导入 _CFUserNotificationDisplayAlert，具备弹系统风格警告/通知的字节级能力。交互设计[同族参考，非静态直出]：安装 root LaunchDaemon 时走 macOS 原生管理员授权弹窗（系统标准“想进行更改。输入密码以允许此操作。”，按钮“好”/“取消”），或以“服务安装/组件更新”通知诱导点“好”；未发现 NSAlert+libpam 或自绘 WebView 假密码框证据，故不归行为1A/1B。注：本案“防撤权”载体是 launchd 服务而非辅助功能 TCC 级联，静态无 TCC/辅助功能字符串。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 投放通用 AppleScript applet（本地样本 .../applet），用户双击 .app 启动；有效 Developer ID 签名使 Gatekeeper 直接放行，无需右键绕过。[实测字节: signing_id/certs]
- Step 2 (身份伪装/绕过): 使用泛化 bundle id com.example.www 与无品牌 applet 模板冒充通用工具/安装器；Developer ID Application: Maxim Sudakov (R868N47FV5) 提供可信签名外壳；LSUIElement=false、无 Entitlements，不靠 UI 隐身而靠“合法签名+普通 applet”降低告警。[实测字节]
- Step 3 (诱骗界面与交互): _CFUserNotificationDisplayAlert 可弹系统风格警告；root 服务安装阶段预计触发 macOS 原生管理员授权弹窗诱导输入密码/点“好”（[同族参考]；静态未解出逐字文案与 main.scpt 正文）。
- Step 4 (关键系统API/命令调用): 经 _system/_popen 调 launchctl start / load -F / unload -F / asuser %d，围绕 Library/LaunchDaemons/、Library/LaunchAgents/ 安装并加载服务；StartupInstall::DetectServiceManagingSystem 与 IsKnownServiceManager 探测本机服务管理环境。[实测字节: 符号+字符串]
- Step 5 (窃密/持久化/外传): 执行 dscl -plist . -readall /Users RecordName UniqueID UserShell NFSHomeDirectory 枚举全部本地账户，供提权/横向/凭据收集；以 LaunchDaemon root 常驻，并可用 launchctl unload/load -F 强制接管服务形成防撤权；hxxps://google[.]com/ 疑似连通性探测，真实 C2 未在静态明文暴露。[实测字符串；C2 为静态边界]

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- _CFUserNotificationDisplayAlert（CoreFoundation 导入，具备原生系统风格弹窗能力）
- __ZN14StartupInstall21IsKnownServiceManagerERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEERNS_21ServiceManagingSystemE；__ZN14StartupInstall27DetectServiceManagingSystemERKNSt3__16vectorI7ProcessNS0_9allocatorIS2_EEEE（StartupInstall 服务管理探测符号）
- launchctl start / launchctl load -F / launchctl unload -F / launchctl asuser %d + Library/LaunchDaemons/、Library/LaunchAgents/（root 级持久化与服务接管字符串）
- signing_id=com.example.www；证书 Developer ID Application: Maxim Sudakov (R868N47FV5)；dscl -plist . -readall /Users RecordName UniqueID UserShell NFSHomeDirectory（签名伪装 + 全量账户枚举）

> **静态 vs 动态边界诚实声明**：launchctl/dscl 明文字符串、StartupInstall C++ 符号、_CFUserNotificationDisplayAlert 导入及 Developer ID 签名均来自本地 Mach-O 直接提取；applet 的 AppleScript 正文/逐字弹窗因未出现在 decrypted 中而无法静态还原，管理员授权交互与动态弹窗按同族行为标注，未冒充静态字节直出。
<!-- HARMONYOS_REPRO_END -->
