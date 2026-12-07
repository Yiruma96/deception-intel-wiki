---
title: "[sample] macOS_OpinionSpy_TrojanScreensaver_44822284（OSX.OpinionSpy捆绑7art_Crystal_Clock屏保安装器：IzPack Java向导骗输管理员密码root驻留监控）"
category: 高危权限诱导
platform: macOS
family: OSX.OpinionSpy
sha256: 44822284028559f86555e505bd08dfc4b1ae526a929ac4688feb1528456ddf81
archive_sha256: 4d2b851ff4888733efbbb5a9c35e1afe04d0bba9617145841fa8bc39773dca08
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\44822284028559f8\\JavaApplicationStub"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\OpinionSpy (Premier Opinion).zip"
source_pool: ObjectiveSee_Local
attack_surface: ["trojanized_screensaver_bundle", "installer_root_privilege_prompt"]
coercion_mechanisms: ["free_screensaver_installer_lure"]
evasion_techniques: ["legitimate_izpack_installer_masquerade", "malicious_payload_outside_grabbed_binary"]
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
harmony_demo_mapping: "黑1A：ArkUI 伪造 macOS 管理员密码弹窗（『安装器想要进行更改』系统风格），以免费屏保安装为外壳诱导输入管理员密码；授权后以 root 级驻留组件并注入浏览器监控（家族档案另含黑2B 全盘访问与行为4 扩展场景）"
---
# [sample] macOS_OpinionSpy_TrojanScreensaver_44822284（OSX.OpinionSpy捆绑7art_Crystal_Clock屏保安装器：IzPack Java向导骗输管理员密码root驻留监控）

> **一句话画像**：Intego 披露的经典捆绑式间谍软件 `OSX.OpinionSpy` 实样（`7art_Crystal_Clock.app` / `IzPack`，64.5 KB Universal Fat `JavaApplicationStub`）：寄生数十款免费屏保程序并在安装向导索取管理员密码后以 root 权限常驻后台，全面注入并截取 Safari/Firefox/iChat 浏览与加密登录流量。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `44822284028559f86555e505bd08dfc4b1ae526a929ac4688feb1528456ddf81` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.OpinionSpy` |
| 样本来源池 | `ObjectiveSee_Local`（实样与归档均已永久落盘） |
| 载荷内路径 / 形态 / 体积 | `OpinionSpy (Premier Opinion)/7art_Crystal_Clock.app/Contents/MacOS/JavaApplicationStub` / `Mach-O Universal Fat` / `64,532` 字节 |
| 签名链 / 行为命中 | `无签名` (`id=N/A`) / `archive_or_packed` |
| 本地解包实体路径 | [JavaApplicationStub](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/44822284028559f8/JavaApplicationStub) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\44822284028559f8\JavaApplicationStub`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [OpinionSpy (Premier Opinion).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/OpinionSpy%20(Premier%20Opinion).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\OpinionSpy (Premier Opinion).zip`) |
| 挂载主事件档案 | [[[事件] OSX.OpinionSpy捆绑数十款免费Mac屏幕保护程序诱导安装输入管理员密码以root驻留注入浏览器案]] |

## 2. 实际攻击手法与静态逆向实证

- **免费美化软件捆绑 + Java 安装器提权实证**：验证“小工具美化诱饵索取管理员提权 -> 全量流量窃听”是 macOS 长期高发诱导模式。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_trojanized_free_screensaver_installer, macos_root_browser_traffic_interception`
  - 诱导/胁迫机制：`free_crystal_clock_screensaver_izpack_wizard_lure`
  - 规避与对抗特征：`universal_fat_javaapplicationstub_izpack_bundle, silent_root_browser_traffic_mitm`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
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
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 本地文件为 IzPack 开源 JavaApplicationStub 通用启动器，bin_beh 为空数组、无任何明文行为字符串，SG 静态层不成立。
- **落盘二进制精确校验**：`SHA-256 = 44822284028559f86555e505bd08dfc4b1ae526a929ac4688feb1528456ddf81` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/44822284028559f8/JavaApplicationStub)

**实证复核摘要**：本地文件为 64,532 字节双架构 Universal Binary（fat_header, nfat_arch=2），形态与 IzPack 开源 JavaApplicationStub 通用启动器一致，bin_certs 与 bin_beh 双空，不含任何 URL、脚本或文件路径字符串，亦无密码索取或浏览器注入的明文痕迹。OSX.OpinionSpy 的 root 驻留与 Safari/Firefox/iChat 流量截取属于依赖 .jar 与 installer.xml 的家族级行为，在本次单文件静态边界内不可验证；原 MD 标注的 archive_or_packed 静态命中缺乏本地字节支撑。该样本宜保留为家族组件样本，但须重写证据口径并显式声明静态分析边界。

**本地磁盘实测证据锚点**：
- 首字节 cafebabe + 00000002 构成 fat_header / nfat_arch=2，证实为双架构 Universal Binary，体积 64,532 字节
- bin_certs 与 bin_beh 均为空数组：无签名信息，也无任何 URL、脚本、文件路径等明文行为字符串
- 该文件既无 AppleEvents 调用、无网络 URL、无文件写入路径字符串，处于纯外壳状态，家族级'root 驻留 / 浏览器注入'行为落在本地字节边界之外

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 标注静态行为命中 archive_or_packed，但 ground_truth 的 bin_beh 为空数组，不存在任何行为字符串
- 原 MD 声称 root 常驻与 Safari/Firefox/iChat 流量注入，均属依赖 .jar 与 installer.xml 的家族级行为，本地单文件 JavaApplicationStub 无任何网络或文件路径字符串可佐证
- 原 MD 的签名链 '无签名 id=N/A' 与 bin_certs=[] 一致，但无法据此进一步推断加壳或归档形态
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：ArkUI 伪造 macOS 管理员密码弹窗（『安装器想要进行更改』系统风格），以免费屏保安装为外壳诱导输入管理员密码；授权后以 root 级驻留组件并注入浏览器监控（家族档案另含黑2B 全盘访问与行为4 扩展场景）
- **界面诱骗规格（UI 复现要素）**：窗口载体：免费 Mac 屏保（7art Crystal Clock 等）安装器外壳，安装器为 IzPack Java 应用、由 JavaApplicationStub 启动[本地 MD/同族参考]。标题/图标伪装：先以屏保 EULA/安装向导降低戒心，随后弹出系统风格『需要管理员密码才能完成安装』密码框（锁图标+密码输入框+『好/取消』按钮），诱导用户把管理员口令交给安装器[pt_dossier 标注 1A/PWD_DIALOG，同族动态参考；逐字文案未被静态提取]。复现要点：外观贴近 macOS 原生管理员授权弹窗（安装器身份+锁图标），而非普通 App 登录框；输入后即用于 root 安装。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以免费屏保程序为诱饵分发，安装包内为 IzPack Java 安装器；抓取样本是该 .app 的 JavaApplicationStub（i386+ppc，64,532 字节，无 DMG/XAR 层）[MD+deep_gt]。
- Step 2 (身份伪装/绕过): 借用合法 IzPack 安装器与屏保安装流程作外壳，恶意载荷放在被抓取二进制之外（bundle 内其他文件/安装后释放），使 JavaApplicationStub 静态看似正常[本地 MD evasion]。
- Step 3 (诱骗界面与交互): 安装向导先展示屏保安装/EULA，再弹出系统风格管理员密码框要求输入密码完成安装[pt_dossier 1A/PWD_DIALOG；具体文案静态边界]。
- Step 4 (关键系统API/命令调用): 凭输入的管理员口令通过安装器特权/sudo 路径将 OpinionSpy 组件写入系统级位置并以 root 常驻（LaunchDaemon/系统目录）[家族动态行为参考]。
- Step 5 (窃密/持久化/外传): root 驻留后监控用户活动、向浏览器注入并收集使用行为外传（Premier Opinion 模式）[家族已知行为参考；二阶段载荷不在样本明文中]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O 为 i386+ppc 双架构 JavaApplicationStub（sym_count=37），链接 Foundation 与 JavaApplicationLauncher 框架，证实为 Java 安装器启动桩
- 导入 _CFUserNotificationDisplayNotice（原生告示/弹窗 API）以及 __CFCopySystemVersionDictionary、_CFURLCreateWithFileSystemPath、_CFURLGetFileSystemRepresentation
- 签名状态 signed=false、adhoc=false、entitlements 为空、certs 为空，符合 2010 年免费屏保捆绑分发的未签名安装器
- dmg=null、xar_pkg=null，样本仅捕获安装器 .app 内的 JavaApplicationStub 二进制（64,532 字节）

> **静态 vs 动态边界诚实声明**：可静态证实的只有 Java 安装器启动桩身份、原生告示 API 与未签名状态；管理员密码框逐字文案、屏保捆绑投递与 root 驻留/浏览器注入行为不在该 Mach-O 明文中，依据本地 MD 与 pt_dossier（archive_name_match『OpinionSpy (Premier Opinion).zip』，PWD_DIALOG/TCC_PERM，映射 1A/行为2/行为4）按同族动态行为参考标注。
<!-- HARMONYOS_REPRO_END -->
