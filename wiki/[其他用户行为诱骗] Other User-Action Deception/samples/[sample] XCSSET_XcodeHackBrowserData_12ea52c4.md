---
title: "[sample] XCSSET_XcodeHackBrowserData_12ea52c4（寄生Xcode工程的恶意AppleScript+内嵌Universal Fat HackBrowserData全量窃密）"
category: 密码框诱导
platform: macOS
family: XCSSET
sha256: 5a212c5ce1e0f41e721ce0940afb381b694a2e32a6d19c1d2210f703636362df
archive_sha256: 68359cf878364d6f372d6e9cc302f546491abe992ed3ef60e61b5a39ec27f97b
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\12ea52c4089d100e\\inner_extracted\\5a212c5c_b.sh"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\XCSSET.zip"
attack_surface: ["macos_xcode_project_infection", "macos_browser_data_theft_tooling", "bundled_hackbrowserdata"]
coercion_mechanisms: ["trojanized_xcode_project_bundle", "developer_toolchain_trust_abuse"]
evasion_techniques: ["base64_encoded_applescript", "no_plaintext_iocs"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, XCSSET]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] XCSSET_XcodeHackBrowserData_12ea52c4（寄生Xcode工程的恶意AppleScript+内嵌Universal Fat HackBrowserData全量窃密）

> **一句话核心结论**：真实 Objective-See `XCSSET.zip` 双代实测包（`XCSSET.A` 伪造 `Xcode.app` 置 `LSUIElement=True` 与编译态 `main.scpt`；`XCSSET.B` 直接内嵌 Universal Fat 开源工具 `HackBrowserData` `12ea52c4089d`），通过感染开发者 Xcode 工程供应链窃取浏览器密码、Cookie、钥匙串与音视频数据。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `12ea52c4089d100e679a2350f03e598b2f3feebfbbd2ed5631a2a7a20b07e826` |
| 归档包 SHA-256 / 体积 | `68359cf878364d6f372d6e9cc302f546491abe992ed3ef60e61b5a39ec27f97b` / `7,653,579` 字节（含 `18` 项） |
| 威胁家族 / 平台 / 来源池 | **XCSSET** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] XCSSET借Xcode工程供应链感染并经shc编译Mach-O与Safari零日窃取macOS浏览器凭证案]] |
| 归档内核心路径 | `XCSSET/B/HackBrowserData` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| Info.plist 关键属性 | `CFBundleIdentifier=None` / `CFBundleName=Xcode` / `LSUIElement=True` |
| 静态命中行为特征 | `av_surveillance, browser_or_wallet_theft, keychain_theft, osascript` |
| 本地实体归档路径（密码 `infect3d`） | [XCSSET.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/12ea52c4089d100e/inner_extracted/5a212c5c_b.sh) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\12ea52c4089d100e\inner_extracted\5a212c5c_b.sh`) |

## 2. 实测逆向证据与攻击手法剖析

- **开源窃密工具直接武器化**：与 Android 侧 SuperCard 武器化开源 NFCGate 如出一辙，macOS 侧 XCSSET.B 直接打包开源 Go 工具 `HackBrowserData`（Universal Fat）实现多浏览器密码/Cookie/历史一键导出，同时保留 `av_surveillance`、`keychain_theft` 与 `osascript` 模块。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_xcode_supply_chain`, `macos_browser_credential_theft`, `macos_keychain_theft`, `macos_av_surveillance`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`trojanized_xcode_build_phase_infection`, `fake_xcode_app_lsui_hiding`
- **对抗规避手法（`evasion_techniques`）**：`compiled_applescript_xcode_app_bundle`, `lsui_element_dock_hiding`, `embedded_open_source_hackbrowserdata`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 主载荷为明文 shell 脚本，SG 可静态识别 `do shell script`、`osascript -e` 与 base64 解码链；但内层 AppleScript 与 HackBrowserData 未在 ground_truth 中展开，静态可见面止于外层脚本。
- **落盘二进制精确校验**：`SHA-256 = 5a212c5ce1e0f41e721ce0940afb381b694a2e32a6d19c1d2210f703636362df` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/12ea52c4089d100e/inner_extracted/5a212c5c_b.sh)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_primary_inner_and_sync_sha`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本实为 Objective-See `XCSSET.zip` 中的 B 代 shell 模块：`b.sh` 以 `do shell script` 调用 `osascript -e` 执行 base64 编码的 AppleScript，同包并置伪造 `Xcode.app` 工程与 `HackBrowserData` 工具，呈现开发者供应链寄生与浏览器数据窃取的结构特征。ground_truth 仅证实哈希、18 项成员清单与脚本首部，原报告所称 Universal Fat 架构、`LSUIElement` 隐藏、钥匙串与音视频窃取均无字节支撑。其证据形态为后台静默窃密脚本而非假密码弹窗，故改归 `silent_infostealer_dropper`；base64 内层未解码，静态边界止于外层脚本与成员布局。

**本地磁盘实测证据锚点**：
- `XCSSET.zip` 共 18 个成员，清单含 `XCSSET/B/b.sh`（47,504 B，SHA-256 `5a212c5c…62df`）、`XCSSET/B/HackBrowserData` 与 `XCSSET/A/Xcode.app/Contents/Resources/Scripts/main.scpt`。
- `b.sh` 首部为 `try do shell script` 调用 `osascript -e`，参数为 `$(echo Vm0weGQx…` 形式的 base64 串，即编码 AppleScript 经 osascript 执行。
- `b.sh` 的 urls 与 certs 均为空，beh_hits 仅命中上述 osascript 编码 blob；同包 `jey.sh`（36,488 B）结构同类。

**自查纠偏记录（较旧版报告修正项）**：
- MD frontmatter `sha256=12ea52c4…`、`local_sample_path` 指向归档 zip，与 E1 修正后的主载荷 `inner_extracted/5a212c5c_b.sh`（47,504 B，SHA-256 `5a212c5c…62df`）不一致；`12ea52c4…` 在 ground_truth 中无对应成员。
- MD 称 HackBrowserData 为 Universal Fat x86_64 无签名 Mach-O、Info.plist `LSUIElement=True`，但 ground_truth 未解析该成员的架构、签名与 plist，均不可验证。
- MD 的静态命中 `av_surveillance`、`keychain_theft`、`browser_or_wallet_theft` 在 ground_truth 中仅见 osascript 一项 beh_hit，无字节级支撑。
- MD 未列出同包 `jey.sh`（36,488 B，SHA-256 `0fbd0e19…`）等并列模块，父事件所称 Safari 零日亦无 ground_truth 证据。
<!-- CLAUDE_AUDIT_END -->
