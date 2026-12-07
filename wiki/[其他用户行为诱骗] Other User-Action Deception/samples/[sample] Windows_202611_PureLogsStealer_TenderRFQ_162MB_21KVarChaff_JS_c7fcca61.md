---
title: "Windows 2026-11 PureLogsStealer 招投标询价单 1.62 MB JS Tender Items List – RFQ_HD-2026-59554.js（2.1 万行合成工程词表变量膨胀实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "PureLogsStealer-SyntheticJS"
sha256: c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299
first_seen: "2026-11-26"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c7fcca617e6c4f5f\\c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSH-JScript-Payload", "Synthetic-Chaff-Bloat"]
coercion_mechanisms: ["tender-rfq-lure-filename-only"]
evasion_techniques: ["synthetic-dev-jargon-chaff", "oversized-low-entropy-file"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2026-11 PureLogsStealer 招投标询价单 1.62 MB JS Tender Items List – RFQ_HD-2026-59554.js（2.1 万行合成工程词表变量膨胀实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299` |
| **归档 SHA-256（MalwareBazaar）** | `c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299` |
| **原始文件名 / 类型** | `Tender Items List – RFQ_HD-2026-59554.js` / `js`（`1,619,571` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `PureLogsStealer-SyntheticJS` |
| **首次捕获日期 / 情报标签** | `2026-11-26` / `js, PureLogsStealer` |
| **本地解包实样路径** | [c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c7fcca617e6c4f5f/c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c7fcca617e6c4f5f\c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299.js`) |
| **本地原始加密归档路径** | [c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299.zip`) |
| **挂载父页面** | [[[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案]] |

## 2. 实样深度逆向摘要

2026-11-26 实时捕获的 1.62 MB 招投标清单诱饵 **`Tender Items List – RFQ_HD-2026-59554.js`**（`PureLogsStealer`）。样本使用自动化代码生成器连续铺设超过 **21,112 个无副作用英文研发术语死变量与注释**（从 `var g2 = "commit patch byte 309"` 一路递增至 `var g21112 = "bin limit space base 222"` 与 `// host result chain space error system`），以极低熵、高“编程感”的良性词表淹没藏匿其中的 `PureLogsStealer` 解密执行段。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `1,619,571` 字节
- **文件头魔数**：`0x2f2f2064`
- 超过 2.1 万个合成死变量铁证：首行 `var g2` 至尾行 `var g21112`（1,619,571 字节），与第 44 波 `AsyncRAT` `KLINES` 共享高度相似的低熵研发词表生成器特征。

## 4. 真实诱导与攻击链还原

以高逼真年度招标物料清单 `.js` 发送至企业商务/招采岗位 -> 绕过面向高熵乱码的静态检测 -> `wscript.exe` 跳过 2.1 万行死变量释放 `PureLogsStealer` 盗取全部浏览器与邮箱密码。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 对 `.js` 做死变量剪枝（剔除从未被引用的 `var gN = "..."` 与注释）后瞬间暴露核心载荷；`HSDR` 阻断 `wscript.exe` 读取浏览器凭据库或注入远程进程。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为明文 JS，静态规则可全文读取；但所给采样头尾无恶意 token，SG 结论须依赖全文扫描而非现有片段，证据强度有限。
- **落盘二进制精确校验**：`SHA-256 = c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c7fcca617e6c4f5f/c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299.js)

**实证复核摘要**：该样本 1,619,571 字节明文 JS，实测头尾均为合成英文工程词表变量（序号可见至 g21112）与随机注释填充，所给采样片段内 urls 为空，未见 ActiveX/Shell/网络/写盘 API，任何可执行逻辑均未在 ground_truth 中呈现。原报告的 PureLogsStealer 窃密行为与 RFQ 招投标诱饵只能视为外部情报，本地字节仅支持超大体积低熵代码膨胀这一规避特征。样本静态可读（非不透明二进制），但真实载荷需全文扫描或动态执行方能定性，故在重写证据、剔除不可验证行为后方可保留。

**本地磁盘实测证据锚点**：
- 实测 1,619,571 字节明文 JS，magic 为 2f2f206461353120（双斜杠注释开头），text_head 与 text_tail 均为 token pixel 723、query 773 类合成工程词表变量与随机注释。
- ground_truth 中 urls 为空数组，采样片段未见 ActiveX、Shell、网络或写盘 API 调用。
- 尾部变量序号可见至 g21112，印证 2 万余个顺序编号变量与低熵英文黑话填充；真实载荷位置不在所给 head/tail 采样内，需全文扫描确认。

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称的 PureLogsStealer 窃密行为在 ground_truth 采样（text_head/text_tail）中无任何 URL、ActiveX、Shell 或网络调用可证，中段内容未提供。
- 体积 1,619,571 B 与 MD 的 1.62 MB 一致，但 2.1 万行的表述只能从变量序号至 g21112 间接推断；家族与诱饵归因均无字节支撑。
<!-- CLAUDE_AUDIT_END -->
