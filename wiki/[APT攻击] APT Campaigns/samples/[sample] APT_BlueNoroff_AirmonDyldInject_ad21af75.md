---
title: "[sample] APT_BlueNoroff_AirmonDyldInject_ad21af75（朝鲜BlueNoroff 20MB全栈套件：InjectWithDyld+根证书+辅助功能+截屏+osascript七维全中）"
category: APT攻击
platform: macOS
family: BlueNoroff
sha256: 2e30c9e3f0324011eb983eef31d82a1ca2d47bbd13a6d32d9e11cb89392af23d
archive_sha256: e51c5a004709042669970d8bfe77025d6e14ae4189ec647a3338d8009a3503ab
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ad21af758af28b76\\inner_extracted\\2e30c9e3_baseapp-icloud-2e30c9e3f0324011eb983eef31d82a1ca2d47bbd13a6d32d9e11cb89392af23d"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\BlueNoroff.zip"
attack_surface: ["macos_fat_macho_payload", "apt_tooling_archive"]
coercion_mechanisms: ["brand_impersonation_filenames"]
evasion_techniques: ["universal_fat_binary", "no_plaintext_url_or_cert_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, BlueNoroff]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_BlueNoroff_AirmonDyldInject_ad21af75（朝鲜BlueNoroff 20MB全栈套件：InjectWithDyld+根证书+辅助功能+截屏+osascript七维全中）

> **一句话核心结论**：真实 Objective-See `BlueNoroff.zip` 实测 20.3 MB 综合攻击套件（核心 Universal Fat `airmond` `ad21af758af2`，Ad-Hoc `InjectWithDyldAmd64-5555...`），一次性命中 **7 项高危能力**（辅助功能 API、流氓根证书注入、截屏/击键、`osascript`、浏览器/钱包窃密、代理劫持与远程拉取）。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `ad21af758af28b7675c55e64bf5a9b3318f286e4963ff72470a311c2e18f42ff` |
| 归档包 SHA-256 / 体积 | `e51c5a004709042669970d8bfe77025d6e14ae4189ec647a3338d8009a3503ab` / `20,348,655` 字节（含 `12` 项） |
| 威胁家族 / 平台 / 来源池 | **BlueNoroff** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS]] |
| 归档内核心路径 | `BlueNoroff/airmond-ad21af758af28b7675c55e64bf5a9b3318f286e4963ff72470a311c2e18f42ff` |
| Mach-O 架构 / 签名链 | `Universal Fat` / `Ad-Hoc 临时签名` (`id=InjectWithDyldAmd64-555549447f98eb9aab473e57973f4748108c78d4`) |
| 静态命中行为特征 | `a11y_ax_api, browser_or_wallet_theft, dns_or_proxy_hijack, osascript, remote_stage_fetch, root_cert_install, screen_or_key_capture` |
| 本地实体归档路径（密码 `infect3d`） | [BlueNoroff.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ad21af758af28b76/inner_extracted/2e30c9e3_baseapp-icloud-2e30c9e3f0324011eb983eef31d82a1ca2d47bbd13a6d32d9e11cb89392af23d) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ad21af758af28b76\inner_extracted\2e30c9e3_baseapp-icloud-2e30c9e3f0324011eb983eef31d82a1ca2d47bbd13a6d32d9e11cb89392af23d`) |

## 2. 实测逆向证据与攻击手法剖析

- **国家级 APT 全栈 macOS 工具箱实证**：单归档即集成 `InjectWithDyldAmd64` 注入器与 Go/C++ 远控模块，全面覆盖 `a11y_ax_api`、`root_cert_install`、`screen_or_key_capture`、`osascript`、`browser_or_wallet_theft`、`dns_or_proxy_hijack` 与 `remote_stage_fetch`，凸显端侧必须同时防护界面诱骗与底层证书/TCC/DYLD 注入面。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_apt_implant`, `macos_root_ca_install`, `macos_tcc_a11y_abuse`, `macos_screen_capture`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`dprk_crypto_vc_targeted_delivery`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_dyld_injection_loader`, `adhoc_injectwithdyld_id`, `root_ca_and_proxy_mitm`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实际已写入磁盘的 Mach-O 未检出辅助功能 API、osascript、根证书、截屏、浏览器窃密等明文行为字符串；URL 与证书列表均为空，仅剩 plist 元数据与 libc 符号，因此无法为 SG 静态语义层提供可验证的依据。
- **落盘二进制精确校验**：`SHA-256 = 2e30c9e3f0324011eb983eef31d82a1ca2d47bbd13a6d32d9e11cb89392af23d` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ad21af758af28b76/inner_extracted/2e30c9e3_baseapp-icloud-2e30c9e3f0324011eb983eef31d82a1ca2d47bbd13a6d32d9e11cb89392af23d)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_primary_inner_and_sync_sha`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本次落盘的对象是 165,616 字节的 Mach-O Universal Fat 载荷（SHA-256 2e30c9e3…），并非原报告所述的 20.3 MB airmond 主套件，两者哈希错配且正文未同步。对该 Mach-O 的字节提取只得到 pthread 互斥锁符号、Apple plist 文档类型声明以及 com[.]apple[.]application-identifier 与 get-task-allow 两个键，URL 与代码签名证书列表均为空。原报告宣称的辅助功能、根证书、截屏击键、osascript、浏览器钱包窃密、代理劫持与远程拉取七项能力，均无法在当前落盘字节中复现，只能依据外层 zip 成员名推定其为 BlueNoroff APT 工具集组件。静态分析边界为：可以确认容器结构与少量元数据，无法确认具体行为语义，因此应剔除 SG 层结论，仅保留 HSDR 与 3B-Agent。

**本地磁盘实测证据锚点**：
- 实际落盘对象 SHA-256 为 2e30c9e3f0324011eb983eef31d82a1ca2d47bbd13a6d32d9e11cb89392af23d，大小 165,616 字节，Magic 为 cafebabe（Mach-O Universal Fat）。
- 外层 zip 共 12 个成员，含 airmond-ad21af75…、baseapp-icloud-2e30c9e3…、cloudkit-2e30c9e3…、zoom-sdk-support-applescript-1ddef717…、telegram2-14e9bb6d…、keyboardd-432c720a…、readme.txt 等。
- 对实际 Mach-O 载荷提取的 URL 与证书列表均为空，行为命中仅为 pthread_mutexattr_* 系列符号及 com[.]apple[.]application-identifier、com[.]apple[.]security[.]get-task-allow 两个 plist 键。

**自查纠偏记录（较旧版报告修正项）**：
- E1 哈希错配未闭环：原 MD 记录的落盘 SHA-256 为 ad21af75…（airmond 主载荷），而 E1 修正值与 ground_truth 的实际落盘对象均为 baseapp-icloud 2e30c9e3…，正文仍沿用旧哈希与旧路径。
- 体积与对象错位：原 MD 声称 20,348,655 字节的综合套件，而 ground_truth 落盘对象仅 165,616 字节；ext 标为 zip，但 Magic 为 cafebabe00000002，实为外层 zip 内的 Mach-O Universal Fat 成员。
- 七项高危能力缺乏字节支撑：原 MD 列出 a11y_ax_api、root_cert_install、screen_or_key_capture、osascript、browser_or_wallet_theft、dns_or_proxy_hijack、remote_stage_fetch，但 ground_truth 对该 Mach-O 的 urls 为空、certs 为空、beh_hits 仅 pthread_mutexattr_* 与两个 plist 键，全部无法复现。
- 签名声明不可验证：原 MD 称存在 Ad-Hoc 签名 id=InjectWithDyldAmd64-5555…，而 ground_truth 的 bin_certs 为空，无法确认签名身份或临时签名属性。
- solvable_layers 保留 SG 缺乏字节依据，应按零信任原则剔除。
<!-- CLAUDE_AUDIT_END -->
