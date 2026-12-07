---
title: "[sample] OSX.CreativeUpdate 64MB Qt 自绘框架伪装 Firefox 升级映像与 mdworker 系统进程隐身实测逆向（M1B-03）"
type: sample-analysis
category: 高危权限诱导
family: CreativeUpdate
platform: macOS
sha256: 81c01f0257bf52eb25764a5cd86ff6b1eeee3c401d5278dc3dd2478e121e2d2e
package: org.mozilla.firefox
app_name: "MozillaFirefox / mdworker"
date_analyzed: 2026-12-06
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["fake_browser_update_package", "system_process_name_masquerade", "nested_archive_delivery"]
coercion_mechanisms: ["trojanized_update_lure", "vendor_update_impersonation"]
evasion_techniques: ["mdworker_process_name_spoofing", "dmg_unpacked_analysis_blind_spot", "nested_zip_layering"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [sample-analysis, CreativeUpdate, macOS, 高危权限诱导, Qt5自绘框架, 冒充mdworker, 盗用Firefox包名, LSUIElement隐身, 原生控件树盲区]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\objectivesee_cre\\inner_extracted\\81c01f02_1UQIRIV2MJHGD2F3D2H403W31RTFFF.zip"
sample_on_disk: true
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\CreativeUpdate.zip"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# 实测样本逆向剖析：OSX.CreativeUpdate（`Firefox 58.0.2.dmg` / `mdworker` / `M1B-03`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[CreativeUpdate.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/CreativeUpdate.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CreativeUpdate.zip`)

> **核心归档结论**：本样本（Objective-See 实测档案 `M1B-03`，总包 67.1 MB，68 个成员）是 Patrick Wardle 曝光的 **OSX.CreativeUpdate 供应链/下载站劫持实测真身**。与 Flutter 跨平台自绘样本 `FlutterShell` 互为印证，本样本一方面在 `Firefox 58.0.2.dmg` 中直接盗用官方 `CFBundleIdentifier="org.mozilla.firefox"` 并开启 **`LSUIElement=true`** 隐身驻留；另一方面将核心后门/挖矿客户端封装在名为 **`mdworker`**（冒充 macOS 系统 Spotlight 索引守护进程）的 64 MB **Qt5 跨平台自绘应用**（捆绑无签名 `QtCore.framework` 6.25 MB、`QtNetwork.framework` 1.52 MB、`QtSql.framework`、`QtWebSockets.framework`）内，同时展示了桌面端「系统进程名冒充 + 大体积 Qt 自绘容器造成原生控件树文本盲区」双重对抗手法。

---

## 一、样本元数据与 Qt5 / 系统名冒充取证

| 字段 | 实测值 |
| --- | --- |
| **样本标识 / 来源** | `CreativeUpdate`（Objective-See `blog_0x29` 实测档案 `M1B-03`，`CreativeUpdate.zip`，67,117,622 字节） |
| **假浏览器 DMG 标识** | `CreativeUpdate/Firefox 58.0.2.dmg` → `bundle_name="MozillaFirefox"`、**`bundle_id="org.mozilla.firefox"`**、**`LSUIElement=true`** |
| **Qt5 自绘后门包结构** | `1UQIRIV2MJHGD2F3D2H403W31RTFFF.zip!/mdworker/Frameworks/` 完整打包 `QtCore.framework`（6.25 MB）、`QtNetwork.framework`、`QtSql.framework`、`QtWebSockets.framework` |
| **关键对抗特征** | ① 盗用知名浏览器 `org.mozilla.firefox` 包名却开启 `LSUIElement=true` 隐身；② 可执行目录冒充系统 Spotlight 核心进程 `mdworker`；③ Qt5 自绘框架导致一档纯原生控件树读取受限 |

---

## 二、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（双重零误报身份校验）**：
   - 正常 Mozilla Firefox 绝不会在其主应用 `Info.plist` 中设置 `LSUIElement=true` 隐藏 Dock 图标，也绝不会嵌套一个名为 `mdworker` 且捆绑无签名 Qt5 框架的子目录；「知名浏览器 Bundle ID × 非官方签名 × `LSUIElement=true`」与「非 `/System/Library/` 路径下的第三方 `mdworker` 进程」均为零误报硬规则。
2. **page-tagger 与二档局部 OCR 闭环**：
   - 与 `FlutterShell`（Flutter）、`MacSync`（Electron/WebView）共同构成桌面端跨平台自绘客户端实测矩阵，佐证针对未公证 Qt/Flutter/Electron 模态窗触发按需局部 OCR 的必要性。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — Firefox 58.0.2.dmg 与 mdworker.zip 均未进一步解包，ground_truth 中不存在任何 Mach-O、Qt 框架、Info.plist、证书、URL 或行为字符串字节，因此 SG 静态层没有可验证的明文证据，故剔除 SG，仅保留 HSDR 与 3B-Agent 两个层级。
- **落盘二进制精确校验**：`SHA-256 = 81c01f0257bf52eb25764a5cd86ff6b1eeee3c401d5278dc3dd2478e121e2d2e` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/objectivesee_cre/inner_extracted/81c01f02_1UQIRIV2MJHGD2F3D2H403W31RTFFF.zip)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_primary_inner_and_sync_sha`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本地落盘的审计主样本是 4,469,040 字节的 ZIP（SHA-256 81c01f02…e2d2e），ground_truth 解包记录列出 3 个成员，其中包含命名为 Firefox 58.0.2.dmg 与 mdworker.zip 的载荷，仅在文件名层面可佐证其假浏览器更新与系统 Spotlight 进程名冒充的投递意图。但成员列表中同名内层 zip 与主样本的 size/SHA 完全一致，存在自引用异常；同时 DMG 与 mdworker.zip 均未进一步解包，没有任何 Mach-O、Qt 框架、Info.plist、证书或 URL 字节可供核验。原 MD 关于 67.1 MB/68 成员、Qt5 框架体积、org.mozilla.firefox 包名盗用与 LSUIElement 隐身的叙述，均超出本轮实测可见范围，应降级为待验线索。据此，SG 静态层无明文证据可采，本样本的静态可解边界仅限于归档结构与文件名伪装，载荷类型（挖矿/后门/窃密）无法在 ground_truth 中判定。

**本地磁盘实测证据锚点**：
- 本地落盘主样本为 ZIP（magic 504b0304，文件头 504b03040a000000），实测 4,469,040 字节，SHA-256 为 81c01f0257bf52eb25764a5cd86ff6b1eeee3c401d5278dc3dd2478e121e2d2e，与 E1 落盘修正一致。
- ground_truth 解包记录 total_members=3，成员名为 CreativeUpdate/1UQIRIV2MJHGD2F3D2H403W31RTFFF.zip、CreativeUpdate/Firefox 58.0.2.dmg、CreativeUpdate/mdworker.zip；其中 mdworker.zip 实测 3,575,948 字节、SHA-256 f10dbe68153292426fa5d0598c210da1ab97d1f34e62e28cd5bb1c1d18011019。
- 两个可解析 top payload（同名内层 zip 与 mdworker.zip）均为 ZIP（magic 504b0304），is_macho、is_pe、is_script 全部为 false，urls、certs、beh_hits 均为空，未提取到任何 Mach-O、脚本头或网络 IOC 字节。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的 sha256 字段为占位串 'ObjectiveSee_CreativeUpdate_M1B-03'，并非有效哈希；本地实测主样本 SHA-256 为 81c01f0257bf52eb25764a5cd86ff6b1eeee3c401d5278dc3dd2478e121e2d2e，原 MD 未同步 E1 落盘修正后的哈希与路径。
- 原 MD 称总包 67.1 MB、68 个成员，但 ground_truth 中实际落盘的审计主样本仅 4,469,040 字节、解包成员数 3；此外 ground_truth 未提供外层归档成员清单，上述尺寸和成员数两套说法无法与本轮实测对齐。
- ground_truth 解包记录中的首个成员 CreativeUpdate/1UQIRIV2MJHGD2F3D2H403W31RTFFF.zip 与审计主样本的 size/SHA 完全相同，出现自引用异常，说明该解包结果不能直接当作主样本的自有内容来断言。
- 原 MD 关于 QtCore 6.25 MB、QtNetwork 1.52 MB、QtSql、QtWebSockets、org.mozilla.firefox bundle ID、LSUIElement=true 以及 64 MB Qt5 自绘应用的声明，在 ground_truth 中均无 Mach-O/框架/Info.plist 字节支撑；mdworker.zip 实测仅 3,575,948 字节且未解包。
<!-- CLAUDE_AUDIT_END -->
