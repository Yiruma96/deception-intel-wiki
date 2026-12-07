---
title: "[sample] OSX_VSearch_PirritPersist_008cc1f4（39KB极简VSearch/Pirrit守护载荷：搜索广告诱骗提权植入持久化流量劫持）"
category: 高危权限诱导
platform: macOS
family: OSX.VSearch
sha256: 008cc1f4dcd6db615f7cdf02039aefcff60913e057bbbaeb0fed75a39440f912
archive_sha256: d9d068f4916782b1f4c4389038bc9f03f047cef24bc01670e87f5e5fc08a5980
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\008cc1f4dcd6db61\\inner_extracted\\008cc1f4_VSearch"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\VSearch (Pirrit).zip"
attack_surface: ["macos_launchd_persistence", "browser_extension_hijack", "tracking_beacon_callback"]
coercion_mechanisms: ["unconsented_browser_extension_install"]
evasion_techniques: ["unsigned_macho_binary", "apple_prefixed_launchdaemon_masquerade", "safari_extension_tamper_scripts"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 高危权限诱导, OSX.VSearch]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] OSX_VSearch_PirritPersist_008cc1f4（39KB极简VSearch/Pirrit守护载荷：搜索广告诱骗提权植入持久化流量劫持）

> **一句话核心结论**：真实 Objective-See `VSearch (Pirrit).zip` 实测守护进程（`008cc1f4dcd6`，39 KB），经搜索推广假影音安装器骗取管理员密码落地后以 LaunchDaemons/Agents 持久化，持续回传浏览轨迹至 `t[.]trkitok[.]com` 并拉取二阶段劫持脚本。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `008cc1f4dcd6db615f7cdf02039aefcff60913e057bbbaeb0fed75a39440f912` |
| 归档包 SHA-256 / 体积 | `d9d068f4916782b1f4c4389038bc9f03f047cef24bc01670e87f5e5fc08a5980` / `39,404` 字节（含 `2` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.VSearch** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案]] |
| 归档内核心路径 | `VSearch (Pirrit)/VSearch` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `launchd_persist, remote_stage_fetch` |
| 本地实体归档路径（密码 `infect3d`） | [VSearch (Pirrit).zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/008cc1f4dcd6db61/inner_extracted/008cc1f4_VSearch) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\008cc1f4dcd6db61\inner_extracted\008cc1f4_VSearch`) |

## 2. 实测逆向证据与攻击手法剖析

- **轻量持久化流量劫持架构**：39 KB 无签名 C++ Mach-O 同时命中 `launchd_persist` 与 `remote_stage_fetch`，硬编码跟踪回传端点 `hxxp://t[.]trkitok[.]com/track/slog?mid=` 与 `/track/surl?mid=`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_installer_admin_coercion`, `macos_privileged_helper_persist`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_media_player_installer_admin_lure`
- **对抗规避手法（`evasion_techniques`）**：`compact_39kb_daemon`, `launchd_persistence`, `remote_tracking_and_payload_fetch`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 载荷为含大量明文行为字符串的 Mach-O（非加密不透明二进制），跟踪域名与 launchd/浏览器扩展路径可在静态层取证，故保留 SG；但假安装器骗取管理员密码的诱导 UI 不在本载荷字节内，SG 仅能覆盖二进制字符串面。
- **落盘二进制精确校验**：`SHA-256 = 008cc1f4dcd6db615f7cdf02039aefcff60913e057bbbaeb0fed75a39440f912` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/008cc1f4dcd6db61/inner_extracted/008cc1f4_VSearch)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本地实测为 100,872 字节、certs 为空的 x86_64 Mach-O（SHA-256 008cc1f4…），明文可见 t[.]trkitok[.]com 的 slog/surl 跟踪信标，以及 /Library/LaunchDaemons（含 com[.]apple[.] 伪装）、/Library/LaunchAgents、Safari/Chrome/Firefox 扩展与 Chrome 资料路径，字符串面与 VSearch/Pirrit 广告软件的 launchd 持久化及浏览器劫持定位吻合。原报告所述『假影音安装器骗取管理员密码』与『拉取二阶段脚本』在本载荷字节中均无对应证据，只能归因于载荷外分发环节或外部 writeup 推断，不宜写入本样本静态结论。字节层仅支持字符串级攻击面判定，未反编译代码控制流，分析深度止于 static_metadata_plus_beh_boundary。

**本地磁盘实测证据锚点**：
- 解包实测载荷 VSearch：SHA-256 008cc1f4dcd6db615f7cdf02039aefcff60913e057bbbaeb0fed75a39440f912，大小 100,872 字节，magic cffaedfe（x86_64 Mach-O），certs 为空（未见代码签名证书）。
- 明文跟踪端点：hxxp://t[.]trkitok[.]com/track/slog?mid= 与 hxxp://t[.]trkitok[.]com/track/surl?mid=。
- 行为字符串命中 /Library/LaunchDaemons（含 com[.]apple[.] 伪装前缀）、/Library/LaunchAgents、/Library/Safari/Extensions 及 Chrome Web Data / Sync Data Backup 路径，并出现『; rm -R *[.]safariextension』扩展清理片段。

**自查纠偏记录（较旧版报告修正项）**：
- 体积口径混同：MD 标题与正文称 39 KB / 39,404 字节的 Mach-O，实测载荷 VSearch 为 100,872 字节；39,404 应为密码归档包体积，原报告将归档体积误作载荷体积。
- 诱导阶段无字节证据：MD 称『假影音安装器骗取管理员密码』『搜索推广提权』，ground_truth 中无安装器、密码框、osascript 等字符串，该说法仅可追溯至 readme.txt 指向的外部 writeup，不能作为本样本静态结论。
- 二阶段拉取未证实：MD 标称 remote_stage_fetch 与『拉取二阶段劫持脚本』，实测仅见 /track/slog 与 /track/surl 跟踪端点，无二阶段下载 URL 或写入证据。
- 归档哈希与语言判断不可核：archive_sha256 d9d068f4… 与『密码 infect3d』不在 ground_truth 中；『C++』语言判断亦无字节依据（仅 magic、SHA-256 与明文字符串可验）。
<!-- CLAUDE_AUDIT_END -->
