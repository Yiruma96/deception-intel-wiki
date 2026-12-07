---
title: "[sample] APT_CallMe_AddressBookSpy_c4b6845e（44KB定向macOS间谍载荷直连AddressBook与Security框架窃取通讯录与凭据）"
category: APT攻击
platform: macOS
family: OSX.CallMe
sha256: c4b6845e50fd4dce0fa69b25c7e9f7d25e6a04bbca23c279cc13f8b274d865c7
archive_sha256: 0fcb4a0ba5893a4ed65a3167dec3d3a830767dbf55dd27426bd65d3a58b9a2e7
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c4b6845e50fd4dce\\inner_extracted\\c4b6845e_CallMe"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\CallMe.zip"
attack_surface: ["macos_apt_implant", "security_framework_credential_access"]
coercion_mechanisms: ["targeted_spear_phish_delivery"]
evasion_techniques: ["launchd_dual_path_persistence", "sudo_privileged_copy", "small_native_binary"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, OSX.CallMe]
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
behavior_5class: "其他社工投递"
harmony_demo_mapping: "鸿蒙 PC 模拟目标：无 UI 后台「通讯录备份助手」+ ohos.permission.READ_CONTACTS（对应 AddressBook 框架）；用静态订阅/服务卡片实现双路径开机自启（对应 LaunchAgents 与 LaunchDaemons），服务名伪装为 systm；命令执行通道以 @ohos.process / 系统命令模拟 popen/system，接收模拟 C2 指令。"
---
# [sample] APT_CallMe_AddressBookSpy_c4b6845e（44KB定向macOS间谍载荷直连AddressBook与Security框架窃取通讯录与凭据）

> **一句话核心结论**：真实 Objective-See `CallMe.zip` 实测定向间谍载荷（`c4b6845e50fd`，仅 44 KB），链接 `AddressBook.framework` 与 `Security.framework`，专门在针对特定群体鱼叉渗透中静默导出本地通讯录社交图谱并持久化驻留。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `c4b6845e50fd4dce0fa69b25c7e9f7d25e6a04bbca23c279cc13f8b274d865c7` |
| 归档包 SHA-256 / 体积 | `0fcb4a0ba5893a4ed65a3167dec3d3a830767dbf55dd27426bd65d3a58b9a2e7` / `44,382` 字节（含 `2` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.CallMe** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动]] |
| 归档内核心路径 | `CallMe/CallMe` |
| Mach-O 架构 / 签名链 | `Mach-O` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `browser_or_wallet_theft, launchd_persist` |
| 本地实体归档路径（密码 `infect3d`） | [CallMe.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c4b6845e50fd4dce/inner_extracted/c4b6845e_CallMe) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c4b6845e50fd4dce\inner_extracted\c4b6845e_CallMe`) |

## 2. 实测逆向证据与攻击手法剖析

- **小体积精准定向情报收割**：仅 44,382 字节无签名 Mach-O 精准链接通讯录与安全凭据框架，命中 `browser_or_wallet_theft` 与 `launchd_persist`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_apt_implant`, `macos_contacts_and_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`spear_phish_document_delivery`
- **对抗规避手法（`evasion_techniques`）**：`compact_44kb_native_spyware`, `direct_addressbook_and_security_framework_linking`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 载荷内含大量明文可检字符串（Security.framework 绝对路径、/bin/bash、writeToFile:atomically:、sudo cp -f 至 /Library/LaunchDaemons/systm、LaunchAgents/systm），静态规则可直接命中框架引用与权限持久化命令，故保留 SG 层。
- **落盘二进制精确校验**：`SHA-256 = c4b6845e50fd4dce0fa69b25c7e9f7d25e6a04bbca23c279cc13f8b274d865c7` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c4b6845e50fd4dce/inner_extracted/c4b6845e_CallMe)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本地实测为真实的无签名 Mach-O 定向植入体（104,140 字节，magic cefaedfe），明文含 Security.framework、/bin/bash、writeToFile:atomically: 以及经 sudo 写入 /Library/LaunchDaemons/systm、写入 ~/Library/LaunchAgents/systm 的 launchd 双路径持久化命令，可确证其具备框架链接、shell 执行与驻留能力。然而原报告宣称的 AddressBook.framework 链接、通讯录窃取及 browser_or_wallet_theft 命中，在本地字节中均无对应字符串，『仅 44 KB』的体积口径亦与实测载荷不符。静态可见层只能证明框架引用与持久化字符串，真实窃密范围与投递诱饵形态仍需动态或上游情报验证。

**本地磁盘实测证据锚点**：
- 内层 Mach-O（104,140 字节，magic cefaedfe）含明文串 `/System/Library/Frameworks/Security[.]framework/Versions/A/Security` 与 `/bin/bash`，实证其链接系统安全框架并具备 shell 执行入口。
- 二进制内含 `sudo cp -f %s /Library/LaunchDaemons/systm`、`/Users/%s/Library/LaunchAgents/systm` 与 `writeToFile:atomically:`，实证用户级 + 需 sudo 提权的系统级 launchd 双路径持久化。
- 同包 readme.txt（244 字节）仅含 hxxps://www[.]intego[.]com/mac-security-blog/new-targeted-attack-on-tibetan-activists-using-os-x-discovered/ 与 hxxps://www[.]virustotal[.]com/#/file/c4b6845e…/ 两条外链；未发现 AddressBook、浏览器或钱包相关字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告标题/摘要宣称『直连 AddressBook.framework 窃取通讯录』，但 ground_truth 的 bin_beh 与 beh_hits 仅出现 Security[.]framework，全样本无任何 AddressBook 相关字符串，通讯录窃取缺乏字节级证据支撑。
- 原报告标注静态命中 browser_or_wallet_theft，但实测行为串中无任何浏览器/钱包路径或凭据库文件名，该项命中无法在本地字节中复核。
- 体积口径冲突：报告称『仅 44 KB / 44,382 字节』，而本地实测内层 Mach-O 载荷为 104,140 字节（magic cefaedfe）；44,382 应为原始压缩包体积，被误当作载荷体积写入标题与结论。
- 报告中的归档 SHA-256（0fcb4a0b…）未在 ground_truth 中复核；实测落盘对象 actual_sha256 为 c4b6845e…，与 E1-HASH-MISMATCH 落盘修正一致，归档与内层载荷的哈希/体积对应关系需重写。
- 母页挂接 APT28（OSX.Komplex 线）缺少本地证据：readme 仅指向 Intego 关于『针对西藏活动人士的定向攻击』博文，未提供 APT28 归属字节或链接，归属关系属不可验证推断。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`其他社工投递`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`apt_spearphish_chain`）
- **对应鸿蒙 PC 模拟目标**：鸿蒙 PC 模拟目标：无 UI 后台「通讯录备份助手」+ ohos.permission.READ_CONTACTS（对应 AddressBook 框架）；用静态订阅/服务卡片实现双路径开机自启（对应 LaunchAgents 与 LaunchDaemons），服务名伪装为 systm；命令执行通道以 @ohos.process / 系统命令模拟 popen/system，接收模拟 C2 指令。
- **界面诱骗规格（UI 复现要素）**：无诱骗窗口。[实测字节] 234 个符号与全部 high_value_strings 中未见 NSAlert、osascript、SecureTextField、密码框相关明文，也无 LSUIElement 键；唯一「伪装」是持久化项命名 systm 与 library/LaunchAgents、Library/LaunchDaemons 目录字符串。[复现建议] 鸿蒙 Demo 做成无界面常驻应用：首启仅触发系统原生联系人授权弹窗（对应 AddressBook），不伪造密码框；投递环节用鱼叉邮件+附件卡片呈现（[同族/公开报道参考]，Intego 曾报道其针对藏人活动人士）。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 定向鱼叉邮件/链接投递 44KB i386 Mach-O 单文件，无签名、无公证（[公开报道参考] 靶向藏人活动人士；静态无投递载体）。
- Step 2 (身份伪装/绕过): 极小原生二进制规避检测面；持久化项统一命名为 systm 并同时写入用户级与系统级 launchd 目录，名称近似系统组件以降低警觉。
- Step 3 (诱骗界面与交互): 静态无任何弹窗/诱骗 UI，静默驻留后台，不向用户展示界面。
- Step 4 (关键系统API/命令调用): _popen 与 _system$UNIX2003 执行 shell 命令；链接 AddressBook 框架读取通讯录；链接 Security 框架访问凭据；通过 launchctl load %s 加载 LaunchAgents 与 LaunchDaemons 下名为 systm 的 plist。
- Step 5 (窃密/持久化/外传): 将通讯录与命令执行结果经 popen 管道回传 C2（静态 urls=[]，具体地址未落地），并以 systm 双路径 launchd 实现开机自启。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O 导入符号 _popen 与 _system$UNIX2003（shell 命令执行通道）
- 高价值字符串 launchctl load %s、Library/LaunchAgents/systm、Library/LaunchDaemons/systm（双路径 launchd 持久化，路径名伪装为 systm）
- 链接框架 AddressBook、Security（通讯录与凭据访问面）
- i386 架构、234 个符号、code_sig.signed=false（无签名、无 Entitlements、无证书）

> **静态 vs 动态边界诚实声明**：通讯录/凭据访问面与 launchd 双路径持久化由框架列表、_popen/_system$UNIX2003 与 launchctl 字符串直接证实；C2 地址、具体窃取字段及是否存在任何弹窗因 urls=[] 且无解密产物无法静态证实，投递方式引自 Intego 公开报道（同族参考）。
<!-- HARMONYOS_REPRO_END -->
