---
title: "[sample] OSX_Siggen_FakeWhatsAppDropBox_6f551940（假WhatsApp应用包内藏DropBox执行体+伪造inc.dropbox.com+LSUIElement隐藏）"
category: 高危权限诱导
platform: macOS
family: OSX.Siggen
sha256: 6f551940380e2a4d4db3c9b25e85ef9d3c7628dbb60994b0ec066024cd355d45
archive_sha256: 6e7c3b518e0f501ae2c83431562ecbbe48f9cb3f764568142d96561f03361662
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6f551940380e2a4d\\inner_extracted\\6f551940_DropBox"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Siggen.zip"
attack_surface: ["macos_trojanized_app_bundle", "whatsapp_brand_impersonation"]
coercion_mechanisms: ["whatsapp_desktop_app_impersonation_lure"]
evasion_techniques: ["dropbox_binary_name_masquerade", "base64_embedded_python_stage", "launchctl_watchdog_gate"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 高危权限诱导, OSX.Siggen]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] OSX_Siggen_FakeWhatsAppDropBox_6f551940（假WhatsApp应用包内藏DropBox执行体+伪造inc.dropbox.com+LSUIElement隐藏）

> **一句话核心结论**：真实 Objective-See `Siggen.zip` 实测套件（`WhatsAppService.app/Contents/MacOS/DropBox` `6f551940380e` + 守护脚本 `c.sh`），外壳冒充 WhatsApp 桌面版、内部 `Info.plist` 却伪造 `inc.dropbox.com` 且置 `LSUIElement=True`，集提权、清除隔离与 `launchctl` 远程开关控制于一体。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `6f551940380e2a4d4db3c9b25e85ef9d3c7628dbb60994b0ec066024cd355d45` |
| 归档包 SHA-256 / 体积 | `6e7c3b518e0f501ae2c83431562ecbbe48f9cb3f764568142d96561f03361662` / `94,162` 字节（含 `15` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.Siggen** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] OSX.Siggen克隆WhatsApp桌面版下载站投递Platypus封装应用捆绑包冒用Dropbox标识驻留案]] |
| 归档内核心路径 | `Siggen/WhatsAppService.app/Contents/MacOS/DropBox` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| Info.plist 关键属性 | `CFBundleIdentifier=inc.dropbox.com` / `CFBundleName=DropBox` / `LSUIElement=True` |
| 静态命中行为特征 | `auth_exec_privs, browser_or_wallet_theft, launchd_persist, quarantine_bypass, remote_stage_fetch` |
| 本地实体归档路径（密码 `infect3d`） | [Siggen.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6f551940380e2a4d/inner_extracted/6f551940_DropBox) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6f551940380e2a4d\inner_extracted\6f551940_DropBox`) |

## 2. 实测逆向证据与攻击手法剖析

- **跨品牌套娃与远程开关守卫**：包内 `c.sh` 轮询 `hxxp://usb[.]mine[.]nu/p.php` 检查 `'open'` 指令并核对 `launchctl list | grep HEYgiNb` 维持驻留，主 Mach-O 同步命中 `auth_exec_privs`、`quarantine_bypass`、`browser_or_wallet_theft` 与 `launchd_persist`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_trojanized_installer_app`, `macos_admin_elevation`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cloned_whatsapp_desktop_download_lure`
- **对抗规避手法（`evasion_techniques`）**：`lsui_element_dock_hiding`, `spoofed_inc_dropbox_bundle_id`, `quarantine_bypass`, `launchctl_watchdog_script`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — Mach-O 明文可读，c.sh 与内嵌 base64 Python 阶段均为明文脚本，具备可提取的行为符号与脚本特征，不属全加密不透明二进制，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 6f551940380e2a4d4db3c9b25e85ef9d3c7628dbb60994b0ec066024cd355d45` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6f551940380e2a4d/inner_extracted/6f551940_DropBox)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本源自 Objective-See 归档 Siggen.zip，解包 15 项，其中 WhatsAppService.app/Contents/MacOS/DropBox 为 109,464 字节、magic cffaedfe（64 位、cputype 0x01000007 即 x86_64）的 Mach-O，SHA-256 与 E1 落盘修正一致；同包 c.sh 以 hxxp://usb[.]mine[.]nu/p[.]php 为远程开关，经 launchctl 检测 HEYgiNb 后投递内嵌 base64 的 Python 窃密脚本。二进制内仅见 Security.framework、writeToFile、CFBundleName 等少量行为符号且无 URL，bin_certs 为空，签名状态与 Info.plist 具体键值均缺乏字节级证据。原 MD 所述 inc.dropbox.com、LSUIElement 隐藏、提权与隔离绕过、钱包窃取等断言无法在 ground_truth 中复现，应降级为待复核。就现有实测，其性质是冒充 WhatsApp 应用的静默窃密投递链，而非界面型密码框或权限弹窗诱导，建议改挂信息窃取子轨。

**本地磁盘实测证据锚点**：
- Siggen.zip 解包共 15 项，核心执行体 Siggen/WhatsAppService.app/Contents/MacOS/DropBox 实测 SHA-256 为 6f551940380e2a4d4db3c9b25e85ef9d3c7628dbb60994b0ec066024cd355d45、大小 109,464 字节、magic cffaedfe（64 位 Mach-O，cputype 0x01000007 即 x86_64）。
- Siggen/c.sh 实测通过 curl 请求 hxxp://usb[.]mine[.]nu/p[.]php 作远程开关，并以 launchctl list | grep -ic HEYgiNb 检测驻留状态；满足条件时 echo 内嵌 base64，解码为含 urllib2/getpass/uuid/binascii 的 Python 窃密脚本，同包含 HEYgiNb.py。
- Mach-O 行为符号仅命中 /System/Library/Frameworks/Security[.]framework/Versions/A/Security、writeToFile:atomically:encoding:error:、CFBundleName 及若干 objc 属性选择器，未提取到任何 URL/域名，bin_certs 为空数组。

**自查纠偏记录（较旧版报告修正项）**：
- 归档信息不一致：E1 修正将样本指向解包内 Mach-O（6f551940…），但原 MD 的 local_sample_path / local_archive_path 仍指向 Siggen.zip；MD 所称 archive_sha256=6e7c3b51… 与 94,162 字节体积在 ground_truth 中无对应实测（ground_truth 的 109,464 字节实为 Mach-O 本体，且 ext 标为 zip 与 magic cffaedfe 自相矛盾）。
- Info.plist 断言无法验证：原 MD 声称 CFBundleIdentifier=inc.dropbox.com、CFBundleName=DropBox、LSUIElement=True，但 ground_truth 仅给出 plist 成员名，二进制 beh 字符串仅见 CFBundleName，具体键值无字节级落盘。
- 静态命中与行为存在夸大：原 MD 列出的 auth_exec_privs、browser_or_wallet_theft、launchd_persist、quarantine_bypass 及『提权、清除隔离』叙述，在 bin_beh 中无对应项（仅 Security.framework 路径、writeToFile 等），bin_certs 为空数组，『无签名』亦仅属推断。
- 家族与来源池归属存疑：OSX.Siggen 家族名与 ObjectiveSee_Local 来源池属归档命名，初筛已标记 E8-MISSING-SOURCE-POOL，不能作为实测字节证据。
<!-- CLAUDE_AUDIT_END -->
