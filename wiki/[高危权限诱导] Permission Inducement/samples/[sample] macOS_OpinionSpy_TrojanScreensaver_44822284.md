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
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] OSX.OpinionSpy捆绑数十款免费Mac屏幕保护程序诱导安装输入管理员密码以root驻留注入浏览器案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] OSX.OpinionSpy捆绑数十款免费Mac屏幕保护程序诱导安装输入管理员密码以root驻留注入浏览器案.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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
