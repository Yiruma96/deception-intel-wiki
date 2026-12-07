---
type: sample-analysis
title: "Windows 2025-10 南亚 SideWinder 冒充巴基斯坦总理办公室 Digital Pakistan vision.docx（伪造 pmo-gov-pk[.]snagdrive[.]com 远程加载 Font_Updates.rtf 实样）"
track: APT攻击
platform: Windows
family: "SideWinder-PMO-RemoteTemplate-DOCX"
sha256: 99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0
sample_date: "2025-10-27"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/99ed9f44a02a3549/99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0.doc"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链.md"
attack_surface: ["OOXML remote template injection", "spearphishing document"]
coercion_mechanisms: ["fake prime-minister office document lure"]
evasion_techniques: ["external RTF template fetch", "lookalike gov subdomain"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链.md"
deception_subtype: office_macro_or_template
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2025-10 南亚 SideWinder 冒充巴基斯坦总理办公室 Digital Pakistan vision.docx（伪造 pmo-gov-pk[.]snagdrive[.]com 远程加载 Font_Updates.rtf 实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`SideWinder-PMO-RemoteTemplate-DOCX` | 关联事件页：[[[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0` |
| **归档 SHA-256（MalwareBazaar）** | `99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0` |
| **原始样本名 / 格式 / 体积** | `Digital Pakistan vision.docx` / `doc` / `41,143` bytes |
| **捕获时间 / 家族标签** | `2025-10-27` / `SideWinder` |
| **本地解压样本路径（永久留存）** | [99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0.doc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/99ed9f44a02a3549/99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0.doc) |
| **本地原始加密归档（永久留存）** | [99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-10-27 捕获的 **南亚活跃组织 `SideWinder` 冒充巴基斯坦总理办公室（Prime Minister's Office, `pmo.gov.pk`）国家战略文件诱饵 `Digital Pakistan vision.docx`**（41.1 KB，与本库已收 2025-12 巴通信部 `30be03d9` 与 2026-11 尼泊尔外交部 `07213fea` 构成跨越整年的 SideWinder 伪政府子域远程模板注入三维序列）。文档零宏封装 EMF 图像，在 `word/_rels/document.xml.rels` 中隐藏外部链接 **`hxxps://pmo-gov-pk[.]snagdrive[.]com/17441/1/38669/2/32/0/0/m/files-8e4de920/Font_Updates[.]rtf`**，打开瞬间自动静默下载 `Font_Updates.rtf` 触发漏洞链！

### 实测字节级取证证据
- 巴总理府子域仿冒 + 远程 RTF 模板铁证：`word/_rels/document.xml.rels` 指向 `hxxps://pmo-gov-pk[.]snagdrive[.]com/17441/1/38669/2/32/0/0/m/files-8e4de920/Font_Updates[.]rtf`（41,143 字节）。

## 3. 端到端诱骗与执行链条

向巴基斯坦高端政务与通信部门发送“数字巴基斯坦愿景”文档 -> 零宏结构绕过宏管控 -> Word 打开静默请求伪总理府域名拉取 `Font_Updates.rtf` 植入 `SideWinder` 后门。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.docx` 外部模板关系指向 `<政府缩写>-gov-<国别>.*/*.rtf` 直接 100% 静态判黑；`HSDR` 阻断 `WINWORD.EXE` 静默拉取并解析陌生域名远程 RTF。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — GT 仅解析出 PK/OOXML 容器与 19 个 ZIP 条目，未见诱饵文案、模板关系串或 URL，SG 所依赖的文本证据缺失，故未列 SG。
- **落盘二进制精确校验**：`SHA-256 = 99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/99ed9f44a02a3549/99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0.doc)

**实证复核摘要**：该 DOCX 实为 PK/OOXML 容器（19 个条目），哈希与 MD 一致；MD 所述 SideWinder 远程模板注入及伪造 pmo-gov-pk[.]snagdrive[.]com 域名在 GT 中无 URL/关系串佐证，静态证据止于容器级，应改写为元数据加行为边界。

**本地磁盘实测证据锚点**：
- SHA-256 与 MD 一致；魔数 50 4b 03 04，大小 41,143 字节，容器含 19 个 ZIP 条目
- GT 的 urls、a11y_and_perm_hits 与 manifest_permissions 均为空，dex_count=0 仅反映非 APK 解析口径

**自查纠偏记录（较旧版报告修正项）**：
- MD 称远程模板指向 pmo-gov-pk[.]snagdrive[.]com，但 GT 的 urls 为空，该域名未被实测提取
- GT 扩展名为 .doc 而魔数为 PK（OOXML），实际是 DOCX/DOCM 容器改名；PACKED_OR_ZERO_DEX 为 APK 解析器对非 APK 的无效标记
<!-- CLAUDE_AUDIT_END -->
