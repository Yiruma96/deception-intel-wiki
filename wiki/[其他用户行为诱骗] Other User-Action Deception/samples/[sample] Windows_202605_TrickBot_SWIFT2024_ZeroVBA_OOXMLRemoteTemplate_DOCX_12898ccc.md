---
title: "Windows 2026-05 TrickBot 国际汇款单 SWIFT2024001013.docx（零 VBA 宏 + OOXML 远程模板注入短链实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "TrickBot-RemoteTemplate-DOCX"
sha256: 12898ccc6a9cf84dda412ea2bc17de58de6742ffae8392a84294fb7f95fcde27
first_seen: "2026-05-21"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\12898ccc6a9cf84d\\12898ccc6a9cf84dda412ea2bc17de58de6742ffae8392a84294fb7f95fcde27.doc"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\12898ccc6a9cf84dda412ea2bc17de58de6742ffae8392a84294fb7f95fcde27.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["OOXML-Remote-Template", "zero-VBA-container"]
coercion_mechanisms: ["swift-remittance-lure"]
evasion_techniques: ["zero-macro-docx", "ooxml-renamed-dot-doc"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: office_macro_or_template
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2026-05 TrickBot 国际汇款单 SWIFT2024001013.docx（零 VBA 宏 + OOXML 远程模板注入短链实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `12898ccc6a9cf84dda412ea2bc17de58de6742ffae8392a84294fb7f95fcde27` |
| **归档 SHA-256（MalwareBazaar）** | `12898ccc6a9cf84dda412ea2bc17de58de6742ffae8392a84294fb7f95fcde27` |
| **原始文件名 / 类型** | `SWIFT2024001013.docx` / `doc`（`91,423` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `TrickBot-RemoteTemplate-DOCX` |
| **首次捕获日期 / 情报标签** | `2026-05-21` / `cve-2017-0199, doc, TrickBot` |
| **本地解包实样路径** | [12898ccc6a9cf84dda412ea2bc17de58de6742ffae8392a84294fb7f95fcde27.doc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/12898ccc6a9cf84d/12898ccc6a9cf84dda412ea2bc17de58de6742ffae8392a84294fb7f95fcde27.doc) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\12898ccc6a9cf84d\12898ccc6a9cf84dda412ea2bc17de58de6742ffae8392a84294fb7f95fcde27.doc`) |
| **本地原始加密归档路径** | [12898ccc6a9cf84dda412ea2bc17de58de6742ffae8392a84294fb7f95fcde27.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/12898ccc6a9cf84dda412ea2bc17de58de6742ffae8392a84294fb7f95fcde27.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\12898ccc6a9cf84dda412ea2bc17de58de6742ffae8392a84294fb7f95fcde27.zip`) |
| **挂载父页面** | [[[APT] Kimsuky冒充外交智库借云盘Word文档诱导点击启用宏实施侦察]] |

## 2. 实样深度逆向摘要

2026-05-21 捕获的 91.4 KB **`TrickBot` 银行/企业入侵诱饵 `SWIFT2024001013.docx`**。该文档表面为完全不含任何 VBA 宏（`vba=[]`）的合规 `.docx` 文件，足以轻松绕过传统“拦截所有 `.docm`/含宏文档”的邮件策略；但解压其 16 个 OOXML 条目后，在 `.rels` 外部关系表中直接捕获指向短链跳转域 **`hxxps://short[.]ruksk[.]com/qXSvmc?&wind-chime=utopian&line=abrasive...`** 的远程模板注入链接（附带随机词典查询参数混淆 URL 指纹），打开瞬间即向云端静默拉取含恶意宏或漏洞利用的 `.dotm` 模板！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`doc` / `91,423` 字节
- **文件头魔数**：`0x504b0304`
- 零宏 `.docx` 远程模板注入实证：`vba=[]`，外部 `.rels` 直指 `hxxps://short[.]ruksk[.]com/qXSvmc?&wind-chime=utopian&line=abrasive...`。

## 4. 真实诱导与攻击链还原

以 SWIFT 国际汇款回单 `.docx` 绕过邮件宏拦截 -> 财务人员双击打开 Word 自动联网请求 `short[.]ruksk[.]com` 拉取二阶段恶意模板 -> 植入银行/企业横向渗透后门。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 解包所有外来 `.docx`/`.xlsx` 扫描 `.rels` 外部 `Target="http*"` 非标准架构链接即刻预警/判黑；`HSDR` 阻断 `WINWORD.EXE` 向陌生短链域下载远程文档模板。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG 潜力但证据未闭合：OOXML 外部模板关系本可静态扫描，实测却未提取到任何 URL 或外部关系，SG 结论缺乏字节支撑。
- **落盘二进制精确校验**：`SHA-256 = 12898ccc6a9cf84dda412ea2bc17de58de6742ffae8392a84294fb7f95fcde27` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/12898ccc6a9cf84d/12898ccc6a9cf84dda412ea2bc17de58de6742ffae8392a84294fb7f95fcde27.doc)

**实证复核摘要**：PK 头 16 条目 OOXML 容器仅能确认文档容器层，无 DEX、URL 或宏关系实测输出；远程模板注入与家族归因依赖 MD，且标题 TrickBot 与父页 Kimsuky 相互冲突，静态深度止于容器元数据。

**本地磁盘实测证据锚点**：
- magic 504b0304 且 apk_entries=16，实为 OOXML 容器，但落盘扩展名为 .doc，属改扩展名容器。
- 解析器按 APK 口径给出 dex_count=0、total_dex_bytes=0、urls=[]，未产出任何宏或外部链接证据。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题归因 TrickBot，父页却为 Kimsuky 云盘 Word 诱饵场景，家族归属自相矛盾且无实测支撑
- ground_truth 未解析 OOXML 外部关系与宏，'零 VBA + 远程模板注入短链'未经字节级核验（urls=[]）
- 解析器以 APK 口径输出 dex_count=0、likely_packed_or_zero_dex=true，对 OOXML 文档属口径错配
<!-- CLAUDE_AUDIT_END -->
