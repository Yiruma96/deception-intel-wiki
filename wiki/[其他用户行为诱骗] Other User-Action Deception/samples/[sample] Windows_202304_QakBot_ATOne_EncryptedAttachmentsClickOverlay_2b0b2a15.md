---
title: "Windows 2023-04 QakBot 视觉遮罩 OneNote 陷阱 AT.one（伪加密附件 Click on the button below 覆盖 PE 实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "QakBot-OneNote-ClickOverlay"
sha256: 2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516
first_seen: "2023-04-19"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2b0b2a15f00c6eed\\2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.one"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["onenote_document_delivery", "embedded_object_carrier"]
coercion_mechanisms: ["document_open_social_engineering"]
evasion_techniques: ["macro_free_onenote_execution_model", "benign_container_metadata"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2023-04 QakBot 视觉遮罩 OneNote 陷阱 AT.one（伪加密附件 Click on the button below 覆盖 PE 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516` |
| **归档 SHA-256（MalwareBazaar）** | `2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516` |
| **原始文件名 / 类型** | `AT.one` / `one`（`216,626` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `QakBot-OneNote-ClickOverlay` |
| **首次捕获日期 / 情报标签** | `2023-04-19` / `1681731194, BB24, one, Qakbot, Quakbot` |
| **本地解包实样路径** | [2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.one](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2b0b2a15f00c6eed/2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.one) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2b0b2a15f00c6eed\2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.one`) |
| **本地原始加密归档路径** | [2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.zip`) |
| **挂载父页面** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实样深度逆向摘要

2023-04-19 捕获的 216 KB 经典视觉按钮遮罩型 **`QakBot` OneNote 陷阱 `AT.one`**。样本在 OneNote 画布上高显眼度渲染提示语 **`"This Document contains encrypted Attachments, to receive them, Click on the button below."`**，并将多个隐藏内嵌载荷直接叠放在伪造的“Open/View”按钮图层之下，使受害者误以为正在解密受保护商务附件而直接触发 `ONENOTE.EXE` 执行恶意内嵌载荷。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`one` / `216,626` 字节
- 高频重复视觉诱导按钮铁证：`.one` 节点内 6 次嵌入 `This Document contains encrypted Attachments, to receive them, Click on the button below.` 文本叠加隐藏 PE，制造大面积热区点击陷阱。

## 4. 真实诱导与攻击链还原

以受保护商务文档名义投递 `AT.one` -> 受害者打开看到“本文档含加密附件，点击下方按钮解密查看” -> 双击覆盖图层触发内嵌载荷 -> 植入 `QakBot` 窃取凭据与邮件线程。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`page-tagger` 与 `SG` 针对 OneNote 出现“encrypted Attachments / Click on the button below”且页面叠加内嵌可执行体直接红牌阻断；`HSDR` 禁止 `ONENOTE.EXE` 拉起任何子可执行进程。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 本地仅见 OneNote 容器头与常规 Adobe XMP 元数据，嵌入对象、诱饵覆盖层与执行链均未解出，静态 SG 无可判恶意语义，故剔除并保守仅保留 HSDR 与 3B-Agent。
- **落盘二进制精确校验**：`SHA-256 = 2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2b0b2a15f00c6eed/2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.one)

**实证复核摘要**：本地字节仅证实实样为 216,626 字节的 MS-ONESTORE OneNote 文档，可解析内容限于 Adobe XMP 元数据（Windows Photo Editor 生成），未见任何覆盖层文本、嵌入 PE、脚本或 C2。MD 所述 '伪加密附件 Click on the button below 覆盖 PE' 与 QakBot 归因在本地字节中完全不可验证，静态分析处于容器元数据层级。该样本不含密码框诱导 UI，应按静默投递子类改判；page-tagger 不适用于 OneNote 二进制容器，应剔除。

**本地磁盘实测证据锚点**：
- 实样 216,626 字节，magic e4525c7b8cd8a74d 符合 MS-ONESTORE OneNote 容器头，确认载体为 OneNote 文档而非脚本或 PE。
- 本地仅解析出常规 Adobe XMP 元数据（xmp:CreatorTool 为 Windows Photo Editor 10[.]0[.]10011[.]16384 及 Adobe XMP 命名空间），未见任何恶意配置或 URL。
- 全量字节扫描未检出 QakBot 字符串、Click on the button below 覆盖文本、嵌入 PE 或下载命令；bin_certs 为空，无签名线索。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题称 '伪加密附件 Click on the button below 覆盖 PE 实样' 与 '视觉遮罩'，但 ground_truth 仅解出 OneNote 容器签名（e4525c7b8cd8a74d）与 Adobe XMP 元数据，未提取到任何覆盖层文本、嵌入 PE、脚本或命令，核心攻击链不可本地验证。
- MD 将 page-tagger 列入可解层，但 OneNote 为 MS-ONESTORE 二进制容器而非网页 DOM，网页打标模型不适用，应剔除该层。
- MD 声称 'zero-macro-onenote-container'：容器本身确无宏，但这也意味着嵌入对象执行需 OneNote 专用解析，本地取证未做该解析，零宏并不等于无可执行内容。
- MD 的 sha256 与归档 SHA-256 同为 2b0b2a15…，而归档路径为 .zip，容器与实样同哈希不成立；本地仅核验 .one 实样，归档字段不可验证。
<!-- CLAUDE_AUDIT_END -->
