---
title: "[sample] macOS_FindZip_PiratedOffice2016Patcher_c74cd121（OSX.FindZip/Patcher 5.3MB盗版Office 2016 Patcher.app：Swift编写+伪造xattr+文件锁勒索）"
category: 密码框诱导
platform: macOS
family: OSX.FindZip-Patcher
sha256: c74cd121724b3bf1baa16d03e05f2891a8510a6aafeaca7078c6160012d4c7ce
archive_sha256: cf7e5fbe918eb7a61f307f4dcdb6beb7104c395716a6375706e3092d7c4a64a4
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c74cd121724b3bf1\\libswiftCore.dylib"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\FileCoder (FindZip, Patcher).zip"
source_pool: ObjectiveSee_Local
attack_surface: ["pirated_office_2016_patcher_lure", "swift_runtime_framework_artifact"]
coercion_mechanisms: ["pirated_license_activation_lure"]
evasion_techniques: ["unsigned_or_adhoc_no_cert_chain"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI 假系统密码框：还原『Office 2016 激活补丁』窗口（Office 风格图标/标题 + 密码输入框 + Patch/Cancel 按钮），提交后展示『补丁成功』并进入文件锁定演示；档案同时标注行为2（ACCESS_USER_FULL_DISK）与行为5 信号，但 has_lsuielement=false、has_system_masquerade=false，复现时不启用隐身马甲，仅作备注。"
---
# [sample] macOS_FindZip_PiratedOffice2016Patcher_c74cd121（OSX.FindZip/Patcher 5.3MB盗版Office 2016 Patcher.app：Swift编写+伪造xattr+文件锁勒索）

> **一句话画像**：5.3 MB 伪装为 **`Office 2016 Patcher.app`**（`CFBundleIdentifier=NULL.prova`）的 Swift 恶意激活器 `FindZip / Patcher`：通过盗版 BT 站点分发诱导办公用户点击“Start”激活 Office，瞬间以加密压缩包锁定全盘个人文档与凭据备份（因密钥未外传导致受害文件永久不可恢复）。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `c74cd121724b3bf1baa16d03e05f2891a8510a6aafeaca7078c6160012d4c7ce` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `OSX.FindZip-Patcher` |
| 样本来源池 | `ObjectiveSee_Local`（实样与归档均已永久落盘） |
| 载荷内路径 / 形态 / 体积 | `FileCoder (FindZip, Patcher)/Office 2016 Patcher.app/Contents/Frameworks/libswiftCore.dylib` / `Mach-O x86_64` / `5,297,152` 字节 |
| 签名链 / 行为命中 | `Ad-Hoc 临时签名` (`id=com.apple.dt.runtime.swiftAppKit`) / `wallet_browser` |
| 本地解包实体路径 | [libswiftCore.dylib](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c74cd121724b3bf1/libswiftCore.dylib) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c74cd121724b3bf1\libswiftCore.dylib`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [FileCoder (FindZip, Patcher).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/FileCoder%20(FindZip,%20Patcher).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\FileCoder (FindZip, Patcher).zip`) |
| 挂载主事件档案 | [[[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串]] |

## 2. 实际攻击手法与静态逆向实证

- **盗版办公激活器（Crack/Patcher）高频社工入口实证**：占位 Bundle ID `NULL.prova` 配临时签名 `com.apple.dt.runtime.swiftAppKit`，清晰印证“盗版激活工具”跨十年稳居 macOS 社工主通道。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_pirated_office_crack_patcher`
  - 诱导/胁迫机制：`pirated_office_2016_patcher_activation_lure`
  - 规避与对抗特征：`5_3mb_swift_appkit_adhoc_binary_null_prova, fake_crack_start_button_zip_encryption`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 本地落盘实体是 Swift 运行时框架，bin_beh 与 bin_certs 均为空，SG 无法从该实体提取任何可归因的恶意静态特征，因此按静态分析边界原则剔除 SG 层。
- **落盘二进制精确校验**：`SHA-256 = c74cd121724b3bf1baa16d03e05f2891a8510a6aafeaca7078c6160012d4c7ce` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c74cd121724b3bf1/libswiftCore.dylib)

**实证复核摘要**：实测落盘实体为 5,297,152 字节的 64 位 Mach-O `libswiftCore.dylib`（magic `cffaedfe`），证书链与行为字符串提取均为空，形态符合 Swift 运行时框架，而非恶意主逻辑。原 MD 所述伪造 xattr、加密压缩锁定文档、Start 激活按钮及 wallet_browser 命中，均无法在该实体上得到字节级印证。该样本处于静态可解性边界：要支撑 OSX.FindZip/Patcher 的定性，必须重新解包并分析 .app 主可执行体。基于零信任原则，本条仅可保留为待重取证案例，SG 静态层不成立。

**本地磁盘实测证据锚点**：
- 实样为 64 位 Mach-O `libswiftCore.dylib`（magic `cffaedfe`），5,297,152 字节，SHA-256 `c74cd121724b3bf1baa16d03e05f2891a8510a6aafeaca7078c6160012d4c7ce` 与案卷一致；
- 该实体未提取到任何证书链（bin_certs=[]）或行为字符串（bin_beh=[]），没有可归因的恶意静态特征；
- 文件名与 Swift 核心运行时库同名，属于 App 随附的框架实体；案卷所述主逻辑须另行从主可执行体取证。

**自查纠偏记录（较旧版报告修正项）**：
- 本地落盘实体实为 .app/Contents/Frameworks/libswiftCore.dylib（Swift 运行时框架，5,297,152 字节），并非恶意主可执行体；原 MD 把伪造 xattr、Start 激活按钮、ZIP 加密勒索等 App 级行为全部归因于该 dylib，缺少字节依据。
- ground_truth 的 bin_certs 与 bin_beh 均为空数组；原 MD 所称 'wallet_browser' 行为命中与 Ad-Hoc 签名 id=com.apple.dt.runtime.swiftAppKit 无法复现。
- 目录分类 [密码框诱导] 与实样不符：案卷叙述的是盗版激活器或文件加密勒索，且无任何密码框 UI 证据，因此子类应为 other。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI 假系统密码框：还原『Office 2016 激活补丁』窗口（Office 风格图标/标题 + 密码输入框 + Patch/Cancel 按钮），提交后展示『补丁成功』并进入文件锁定演示；档案同时标注行为2（ACCESS_USER_FULL_DISK）与行为5 信号，但 has_lsuielement=false、has_system_masquerade=false，复现时不启用隐身马甲，仅作备注。
- **界面诱骗规格（UI 复现要素）**：[同族参考]（磁盘样本为 bundle 内 libswiftCore.dylib，业务 UI 未静态可见，文案需同事二次确认并保留同族标注）：窗口载体为独立 app 窗口，标题伪装『Office 2016 Patcher / 激活补丁』，图标采用 Office 风格；正文提示补丁需管理员授权，密码输入框 + 『Patch』/『Cancel』按钮；点击后走系统管理员授权（osascript with administrator privileges）或[同族参考]自绘假弹窗。伪造 xattr 与文件锁的『修补进度』可在密码提交后展示，增强可信度。[实测字节] 可展示的真实信号：adhoc 签名 signing_id=com.apple.dt.runtime.swiftCore，无开发者证书。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以『盗版 Office 2016 破解补丁（Patcher.app）』分发（archive: FileCoder (FindZip, Patcher).zip，OS-048），诱导盗版软件用户运行。
- Step 2 (身份伪装/绕过): bundle 内 Mach-O 为 Swift 运行时 dylib，adhoc 重签 signing_id=com.apple.dt.runtime.swiftCore（Apple Swift 运行时标识，非 Developer ID）；无 certs、无 entitlements，训练用户右键打开/绕过 Gatekeeper 首拦（[同族参考] 家族分发方式）。
- Step 3 (诱骗界面与交互): [同族参考] 补丁式窗口提示激活/修补并索要管理员密码（行为1A 的定案来自档案 archive_name_match=OS-048 的 mapped_behaviors，本样本 dylib 不含 UI 字符串）。
- Step 4 (关键系统API/命令调用): Swift stdlib 运行时符号（OS 版本判断）；[档案/MD] 伪造 xattr、文件锁；档案另标注行为2 全盘访问（ACCESS_USER_FULL_DISK）与行为5 隐身信号，静态未证。
- Step 5 (窃密/持久化/外传): [同族参考] 文件锁定勒索（重命名/加锁用户文件）；high_value_strings=[]、urls=[]，无外联地址，二阶段与回传链静态不可见。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O：x86_64、ncmds=18、sym_count=21703；frameworks=[CoreFoundation, Foundation, libobjc.A]
- Swift stdlib 符号：__swift_stdlib_operatingSystemVersion 及 __TMnVSC30_SwiftNSOperatingSystemVersion / __TWVVSC30_SwiftNSOperatingSystemVersion 等 OS 版本判断符号
- 代码签名：signed=true、adhoc=true、signing_id=com.apple.dt.runtime.swiftCore；certs=[]、entitlements=[]
- objc_classes=[_SwiftNativeNSError]；high_value_strings=[]、urls=[]（该二进制无业务字符串与外联地址）

> **静态 vs 动态边界诚实声明**：磁盘落点实际是包内 libswiftCore.dylib：Mach-O 元数据与 adhoc 签名可字节证实，但补丁业务字符串、假密码框文案与文件锁逻辑不在该二进制中；行为1A/2/5 定性来自同族档案 archive_name_match（OS-048），已在对应环节逐处标注同族参考。
<!-- HARMONYOS_REPRO_END -->
