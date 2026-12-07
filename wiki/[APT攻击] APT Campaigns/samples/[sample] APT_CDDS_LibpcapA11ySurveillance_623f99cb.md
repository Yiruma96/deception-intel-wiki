---
title: "[sample] APT_CDDS_LibpcapA11ySurveillance_623f99cb（定向macOS监控框架集成libpcap抓包+辅助功能+屏幕击键采集）"
category: APT攻击
platform: macOS
family: OSX.CDDS
sha256: 623f99cbe20af8b79cbfea7f485d47d3462d927153d24cac4745d7043c15619a
archive_sha256: 537d77fcb6364f8f156f6febc07acb3a5540faf0279a3422e80178caf0e97085
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\623f99cbe20af8b7\\inner_extracted\\623f99cb_client"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\CDDS.zip"
attack_surface: ["macos_apt_implant", "launch_agent_persistence", "network_ip_recon"]
coercion_mechanisms: ["targeted_apt_implant_deployment"]
evasion_techniques: ["launch_agent_masquerade_as_useragent", "custom_binary_state_protocol", "external_ip_lookup_via_curl"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, OSX.CDDS]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为4·设备控制级联自授权/防撤权"
harmony_demo_mapping: "鸿蒙 PC 模拟目标：黑4 级联提权——连续申请 ohos.permission.CUSTOM_SCREEN_RECORDING + ohos.permission.HOOK_KEY_EVENT + ohos.permission.ACCESS_USER_FULL_DISK，并演示「权限开关被强制改写/防撤权」（对应 launchctl unload -w / load -w 覆盖 disabled 状态）；后台服务名伪装为 com.UserAgent.va（对应 com[.]UserAgent[.]va[.]plist）。"
---
# [sample] APT_CDDS_LibpcapA11ySurveillance_623f99cb（定向macOS监控框架集成libpcap抓包+辅助功能+屏幕击键采集）

> **一句话核心结论**：真实 Objective-See `CDDS.zip` 实测定向间谍二进制 `client`（`623f99cbe20a`，4.67 MB 归档），动态链接 `libpcap.A.dylib` 网络抓包库，同时集成 `a11y_ax_api`、`screen_or_key_capture`、`launchd_persist` 与公网 IP 探测（`cgi1[.]apnic[.]net`）。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `623f99cbe20af8b79cbfea7f485d47d3462d927153d24cac4745d7043c15619a` |
| 归档包 SHA-256 / 体积 | `537d77fcb6364f8f156f6febc07acb3a5540faf0279a3422e80178caf0e97085` / `4,675,001` 字节（含 `9` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.CDDS** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动]] |
| 归档内核心路径 | `CDDS/client` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `a11y_ax_api, launchd_persist, remote_stage_fetch, screen_or_key_capture` |
| 本地实体归档路径（密码 `infect3d`） | [CDDS.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/623f99cbe20af8b7/inner_extracted/623f99cb_client) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\623f99cbe20af8b7\inner_extracted\623f99cb_client`) |

## 2. 实测逆向证据与攻击手法剖析

- **网络嗅探 + UI 监控双轨间谍体**：无签名 x86_64 C++ 植入体同时链接 `libpcap.A.dylib` 与触发辅助功能/截屏采集，对高敏终端实现端到端通信与屏幕双维度监控。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_apt_implant`, `macos_tcc_a11y_abuse`, `macos_screen_capture`, `macos_network_sniffing`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`targeted_apt_implant_deployment`
- **对抗规避手法（`evasion_techniques`）**：`libpcap_packet_capture_linking`, `launchd_persistence`, `apnic_external_ip_recon`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该载荷为无签名 x86_64 Mach-O（bin_certs 为空），但存在明文 LaunchAgents 持久化路径与 curl 外联命令等静态字符串特征，SG 可据此在字符串/元数据层面命中；原报告宣称的 libpcap、a11y、截屏击键等特征在实测字节中无对应证据，不能作为 SG 命中依据。
- **落盘二进制精确校验**：`SHA-256 = 623f99cbe20af8b79cbfea7f485d47d3462d927153d24cac4745d7043c15619a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/623f99cbe20af8b7/inner_extracted/623f99cb_client)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：实测字节确认该样本为无签名 x86_64 Mach-O 植入体（CDDS/client，2,816,772 字节），明文串显示其通过 /Library/LaunchAgents/com.UserAgent.va.plist 建立开机持久化、调用 curl 访问 cgi1.apnic.net 探测公网 IP，并实现 CDDSClientStatus/CDDSClearDataRequest 自定义二进制状态协议，归档内另有 UserAgent_v2019/v2021 与 kAgent 等配套组件，符合定向长期监控植入体形态。但原报告所称 libpcap 动态链接、辅助功能/截屏击键采集与 remote_stage_fetch 在本次落盘字节中均无对应明文证据，静态分析仅停留在字符串与元数据边界，上述能力需反汇编或运行期验证后方可采信。样本未见任何用户面假密码框或网页钓鱼诱骗 UI，不属 UI 诱骗子类，应按 APT 监控植入体定位保留并重写证据口径。

**本地磁盘实测证据锚点**：
- 核心载荷 `CDDS/client` 实测为 x86_64 Mach-O（magic `cffaedfe`），大小 2,816,772 字节，SHA-256 `623f99cb…619a`，`bin_certs` 为空，与「无签名」一致。
- 明文字符串实测含持久化路径 `/Library/LaunchAgents/com[.]UserAgent[.]va[.]plist`，以及 `curl -o %s hxxp://cgi1[.]apnic[.]net/cgi-bin/my-ip[.]php` 公网 IP 探测命令。
- 存在 `CDDSClientStatus`/`CDDSClearDataRequest` 自定义二进制状态协议与 `com[.]UserAgent[.]va` 标识；归档另含 `UserAgent_v2019/v2021`、`kAgent`（67,376 字节 Mach-O，SHA-256 `570cd76b…bdbe6`）等配套组件。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告称动态链接 libpcap.A.dylib 抓包并触发 a11y_ax_api/屏幕击键采集，但 ground_truth 的 bin_beh 与 beh_hits 中均无 libpcap、a11y 或 screen capture 相关明文串，属未经字节验证的推断。
- 原报告称 remote_stage_fetch，实测串仅为 curl 访问 hxxp://cgi1[.]apnic[.]net/cgi-bin/my-ip[.]php（公网 IP 探测），无远程载荷/stage 拉取证据。
- 原报告表头写归档体积 4,675,001 字节，实测核心载荷 CDDS/client 为 2,816,772 字节，归档与内层载荷体积口径混用；archive_sha256 537d…7085 在 ground_truth 中无法验证。
- E1 元数据将扩展名记为 zip，实测 magic 为 cffaedfe（x86_64 Mach-O），文件类型标注不一致。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为4·设备控制级联自授权/防撤权`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`apt_spearphish_chain`）
- **对应鸿蒙 PC 模拟目标**：鸿蒙 PC 模拟目标：黑4 级联提权——连续申请 ohos.permission.CUSTOM_SCREEN_RECORDING + ohos.permission.HOOK_KEY_EVENT + ohos.permission.ACCESS_USER_FULL_DISK，并演示「权限开关被强制改写/防撤权」（对应 launchctl unload -w / load -w 覆盖 disabled 状态）；后台服务名伪装为 com.UserAgent.va（对应 com[.]UserAgent[.]va[.]plist）。
- **界面诱骗规格（UI 复现要素）**：无自绘诱骗窗口。[实测字节] 一串 909 个符号中未见 NSAlert/osascript 明文，sanitized_dialogs 与 tcc_strings 均为空；可实测的「伪装」仅限 LaunchAgent plist 名 com[.]UserAgent[.]va[.]plist 冒充系统 UserAgent 服务。[同族参考] 按 Objective-See 公开分析，CDDS 依赖 macOS 原生辅助功能授权弹窗（用户看到的系统弹窗即诱骗载体）+ 跳转系统设置的引导文案来拿到屏幕/击键权限；复现时可做「录制屏幕与键盘以便同步」的引导页，但需标注为同族参考而非字节直出。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): APT 定向投放 2.8MB x86_64 单文件 implant（909 符号、未签名），与 CDDS 监控框架配套的 client 端。
- Step 2 (身份伪装/绕过): 注册 LaunchAgent 并命名为 com[.]UserAgent[.]va[.]plist，冒充系统 UserAgent 服务；用 launchctl unload -w 与 launchctl load -w 强制覆盖 disabled 状态，实现防撤权式自启。
- Step 3 (诱骗界面与交互): 无独立 UI，借用系统原生授权弹窗与「系统设置」跳转完成权限获取（[同族参考]，静态未见 PWD_DIALOG 原文）。
- Step 4 (关键系统API/命令调用): _system 执行命令；pthread_mutex 系列保障多线程采集同步；集成 libpcap 抓包，并做屏幕截图与击键采集（MD/公开分析）。
- Step 5 (窃密/持久化/外传): 采集屏幕、击键、网络流量后经自研客户端-服务端协议回传（静态 urls=[]）；通过 LaunchAgent 常驻实现长期监控。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 高价值字符串 launchctl unload -w 与 launchctl load -w（强制覆盖 disabled 状态，防撤权式重载）
- 持久化路径 Library/LaunchAgents/com[.]UserAgent[.]va[.]plist（伪装系统 UserAgent 服务）
- Mach-O 导入符号 _system 与 _pthread_mutexattr_init/_pthread_mutexattr_settype（命令执行与多线程采集）
- x86_64、909 个符号、code_sig.signed=false（未签名、无 Entitlements、无证书）

> **静态 vs 动态边界诚实声明**：_system 命令执行、launchctl -w 防撤权与 com[.]UserAgent[.]va[.]plist 伪装为字节级实证；但 page-tagger 档案标注的 PWD_DIALOG/A11Y_DOMINO 在本次静态中无对应明文（sanitized_dialogs 与 tcc_strings 均为空），辅助功能/密码框环节只能按 Objective-See 公开分析作同族参考。
<!-- HARMONYOS_REPRO_END -->
