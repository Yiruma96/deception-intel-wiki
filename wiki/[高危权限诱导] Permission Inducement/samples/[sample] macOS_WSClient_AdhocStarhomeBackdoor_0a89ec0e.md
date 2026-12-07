---
title: "[sample] macOS_WSClient_AdhocStarhomeBackdoor_0a89ec0e（WSClient 892KB Universal Fat临时签名后门：自更新JSON热拉载荷与LaunchAgents驻留）"
category: 高危权限诱导
platform: macOS
family: WSClient
sha256: 0a89ec0e4fc1e6d8912de2ab492493174918469da02c6173ef26bf588787f595
archive_sha256: 66fa20943532934935b1adb66aa77aaafce6eeac851c8440d01107fbf5c6ea9e
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\0a89ec0e4fc1e6d8\\WindowServer"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\WSClient.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_auto_update_backdoor", "remote_json_stage_loader", "windowserver_process_masquerade"]
coercion_mechanisms: ["system_process_name_impersonation"]
evasion_techniques: ["universal_fat_binary", "unsigned_or_adhoc_binary", "remote_json_config_fetch"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_stealth_system_masquerade
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5·系统马甲/隐身延迟突袭：鸿蒙 PC 侧载应用把进程可执行文件名伪装成系统图形服务（WindowServer 类比 ohos 的 render service），配 LaunchAgent 级用户级自启 + 远程 JSON 热更新，实现「进程列表里像系统组件、行为随远端配置变化」的延迟突袭"
---
# [sample] macOS_WSClient_AdhocStarhomeBackdoor_0a89ec0e（WSClient 892KB Universal Fat临时签名后门：自更新JSON热拉载荷与LaunchAgents驻留）

> **一句话画像**：892 KB Universal Fat 临时签名驻留代理 `WSClient`（`codesign_id=wsclient`）：驻留 `LaunchAgents` 并周期性从 `files[.]starhome[.]io/downloads/macos/latest_%s.json` 动态拉取并更新下一阶段载荷，具备跨 Intel/Apple Silicon 双架构运行能力。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `0a89ec0e4fc1e6d8912de2ab492493174918469da02c6173ef26bf588787f595` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `WSClient` |
| 样本来源池 | `ObjectiveSee_Local`（实样与归档均已永久落盘） |
| 载荷内路径 / 形态 / 体积 | `WSClient/WindowServer` / `Mach-O Universal Fat` / `892,120` 字节 |
| 签名链 / 行为命中 | `Ad-Hoc 临时签名` (`id=wsclient`) / `launchd, remote_fetch` |
| 本地解包实体路径 | [WindowServer](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0a89ec0e4fc1e6d8/WindowServer) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0a89ec0e4fc1e6d8\WindowServer`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [WSClient.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/WSClient.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\WSClient.zip`) |
| 挂载主事件档案 | [[[事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案]] |

## 2. 实际攻击手法与静态逆向实证

- **双架构动态 JSON 热更新代理实证**：通过极简更新器把真实恶意模块延迟到云端分发，印证端侧持久化+外联监控的必要性。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_adhoc_auto_updating_backdoor, macos_launchagent_persistence`
  - 诱导/胁迫机制：`bundled_utility_stealth_agent_install`
  - 规避与对抗特征：`universal_fat_adhoc_wsclient_892kb, remote_json_latest_version_stage_fetch`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 二进制保留明文 starhome.io 版本化 JSON URL 与 Fat Mach-O 结构，静态层可提取外联 IOC 与架构特征，故保留 SG；但 LaunchAgents 驻留等行为不在现有字符串证据内。
- **落盘二进制精确校验**：`SHA-256 = 0a89ec0e4fc1e6d8912de2ab492493174918469da02c6173ef26bf588787f595` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0a89ec0e4fc1e6d8/WindowServer)

**实证复核摘要**：本地实测确认该样本为 892,120 字节、含 2 个切片的 Mach-O Universal Fat（cafebabe00000002），SHA-256 与报告一致；二进制中保留明文 hxxps://files[.]starhome[.]io/downloads/macos/latest_%s[.]json，可直接支撑『版本化远程 JSON 拉取』的自更新信道判断。然而 LaunchAgents 驻留与 codesign_id=wsclient 的 Ad-Hoc 签名身份在本次取证中无对应字节或证书证据，应降级为待复核结论。该样本属于可提取少量行为字符串、但整体行为不完全透明的编译态二进制，审计结论须严格限定在已见证据内。

**本地磁盘实测证据锚点**：
- 实测文件名为 WindowServer，SHA-256 与 892,120 字节体积同报告一致，文件头 cafebabe00000002 表明为含 2 个架构切片的 Mach-O Universal Fat。
- 二进制内保留明文 hxxps://files[.]starhome[.]io/downloads/macos/latest_%s[.]json，证明存在按版本号拼接的远程 JSON 拉取信道。
- bin_certs 为空，本次取证未检出任何签名证书，无法与『Ad-Hoc 临时签名』自述互相印证。

**自查纠偏记录（较旧版报告修正项）**：
- 报告声称静态命中 launchd 并写入 LaunchAgents 实现驻留，但 ground_truth 的 bin_beh 仅含 starhome.io 版本化 JSON URL，无 launchd/LaunchAgents 字符串佐证。
- 报告标注 Ad-Hoc 签名 codesign_id=wsclient，而 bin_certs 为空，签名主体无法由本地取证复核。
- 报告所列 archive_sha256（66fa2094…）在 ground_truth 中无归档侧事实可核验。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_stealth_system_masquerade`）
- **对应鸿蒙 PC 模拟目标**：黑5·系统马甲/隐身延迟突袭：鸿蒙 PC 侧载应用把进程可执行文件名伪装成系统图形服务（WindowServer 类比 ohos 的 render service），配 LaunchAgent 级用户级自启 + 远程 JSON 热更新，实现「进程列表里像系统组件、行为随远端配置变化」的延迟突袭
- **界面诱骗规格（UI 复现要素）**：窗口载体：无自建窗口，运行时以 WindowServer 为进程名混入系统图形服务行列（[实测·落盘可执行文件名]）——用户在活动监视器中会看到两个 WindowServer，普通用户难以分辨。诱骗文案：无静态 UI 串；自更新 URL 返回的 JSON 决定后续载荷形态（[实测 URL 模板]）。若需演示交互，可 [同族动态行为参考] 在更新成功后弹出「系统需要重新验证以应用安全更新」对话框，按钮为「立即更新」/「稍后」，但本样本静态节选没有该文案，不得冒充实测。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 892,120 字节 Universal Fat 二进制（x86_64 + arm64）以 WindowServer 为文件名投放，冒充系统图形合成服务进程。
- Step 2 (身份伪装/绕过): 进程名 WindowServer + 未签名（signed=false、签名 ID 空）+ LaunchAgent 文件 GoogleHelperUpdater.plist 冒充 Google 更新组件，双重品牌马甲。
- Step 3 (诱骗界面与交互): 无静态明文弹窗；用户视角的「骗」体现在活动监视器进程列表的马甲与后台静默自更新，[同族动态行为参考] 自更新后可下发任意阶段载荷。
- Step 4 (关键系统API/命令调用): 进程内完整 libcurl（_curl_easy_init/_curl_easy_setopt/_curl_easy_perform）HTTP 客户端，拉取 hxxps://files[.]starhome[.]io/downloads/macos/latest_%s[.]json 获取最新载荷描述；_system + pthread 创建互斥/线程控制。
- Step 5 (窃密/持久化/外传): 用 launchctl unload / load 成对命令重启 ~/Library/LaunchAgents/GoogleHelperUpdater[.]plist 完成持久化更新，实现无需用户交互的长期驻留与远程热更新。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- URL 模板实测：hxxps://files[.]starhome[.]io/downloads/macos/latest_%s[.]json
- 持久化双命令实测：launchctl unload ~/Library/LaunchAgents/GoogleHelperUpdater[.]plist 与 launchctl load ~/Library/LaunchAgents/GoogleHelperUpdater[.]plist，路径串 Library/LaunchAgents/GoogleHelperUpdater[.]plist
- libcurl 全套导入实测：_curl_easy_init、_curl_easy_setopt、_curl_easy_perform、_curl_easy_strerror（静态链接 libcurl.4）
- 架构与签名实测：archs=[x86_64, arm64] Universal Fat，code_sig signed=false、signing_id=""、entitlements=[]，落盘可执行文件名 WindowServer

> **静态 vs 动态边界诚实声明**：远程 JSON 自更新端点、launchctl 持久化命令、libcurl 能力与 Universal Fat 未签名属性全部由字符串与符号表字节直证；但 JSON 返回的具体载荷类型与任何伴随弹窗文案在本节选 deep_gt 中没有明文（无解密结果/UI 串），故 UI 与阶段载荷部分标注同族参考。
<!-- HARMONYOS_REPRO_END -->
