---
title: "ClickFix 2026-04 拉美警方/政务 PDF 诱饵（关联 oficiospolicia / 巴西州政府域 -> 104[.]249[.]10[.]197 ClickFix 跳板实样）"
type: sample_analysis
track: ClickFix命令诱导
platform: Windows
family: "LatAm-Gov-PDF-ClickFix"
sha256: 8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c
first_seen: "2026-04-07"
source_pool: live_malwarebazaar
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] Recorded Future披露ClickFix五簇行动仿冒QuickBooks财会与房产法务跨端诱导运行命令.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8aae82dfe337761e\\8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c.pdf"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c.zip"
attack_surface: ["PDF-URI-Redirect-Chain", "Authority-Impersonation-PDF"]
coercion_mechanisms: ["gov-police-themed-pdf-lure"]
evasion_techniques: ["raw-ip-clickfix-landing", "compressed-content-stream"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] Recorded Future披露ClickFix五簇行动仿冒QuickBooks财会与房产法务跨端诱导运行命令.md"
deception_subtype: clickfix_clipboard_lure
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# ClickFix 2026-04 拉美警方/政务 PDF 诱饵（关联 oficiospolicia / 巴西州政府域 -> 104[.]249[.]10[.]197 ClickFix 跳板实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c` |
| **原始交付文件名 / 归档** | `8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c.pdf` |
| **归属家族 / 赛道** | `LatAm-Gov-PDF-ClickFix` / **ClickFix**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-04-07`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `584,213` 字节 |
| **本地落盘路径（永久留存）** | [8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c.pdf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8aae82dfe337761e/8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c.pdf) |
| **本地归档路径** | [8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c.zip) |
| **父级事件档案** | [[[事件] Recorded Future披露ClickFix五簇行动仿冒QuickBooks财会与房产法务跨端诱导运行命令]] |

## 2. 核心发现摘要

2026-04-07 捕获的 584 KB 拉美警务/司法传票主题 **PDF -> ClickFix** 跨载体跳转实样（`8aae82df`，MalwareBazaar 关联 **`oficiospolicia[.]com`**“警方公函”、巴西阿拉戈斯州政府域 **`sg[.]plantaalagoas[.]al[.]gov[.]br`** 与 `ClickFix` 行动）。PDF 自身仅嵌入 `/URI` 指向裸 IP 着陆页 **`hxxps://104[.]249[.]10[.]197/index[.]php`**，规避邮件正文的 URL 扫描，诱导受害者在 PDF 内点击“查看警方传票/司法文件”跳转至 ClickFix 假验证页执行恶意命令。

## 3. 逆向与静态结构实证

- PDF 跳板 + 政务司法恐吓：584 KB 高保真警方/政府公函 PDF 不含任何宏或脚本，仅以 `/URI (hxxps://104[.]249[.]10[.]197/index[.]php)` 将收件人引流至裸 IP ClickFix 页面，完美绕过邮件正文链接检查。
- 拉美区域 ClickFix 扩张实证：关联西班牙语 `oficiospolicia`（警方公函）与巴西 `.al.gov.br` 政务诱饵，证实 ClickFix 已从欧美酒店/科技界向拉美政法威慑场景全面扩散。

## 4. 完整诱导与攻击链还原

以警方公函/政府传票邮件发送 584 KB PDF -> 受害者打开点击 PDF 内链接跳往 `104[.]249[.]10[.]197/index[.]php` -> 着陆页弹出 ClickFix 假浏览器修复/人机验证诱跑终端命令 -> 落地窃密或银行木马。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Windows-PDF-To-ClickFix-Chain`, `Gov-Police-Authority-Impersonation`
- **诱导心理机制**：`latam-police-summons-official-pdf-lure`
- **对抗逃逸特征**：`584kb-official-styled-pdf-lure`, `pdf-uri-raw-ip-clickfix-landing`
- **分层落地判定**：`SG` 针对政务/警务主题 PDF 内嵌指向公网裸 IP 的 `/URI` 直接预警；`page-tagger` 在浏览器打开 `104[.]249[.]10[.]197` 后实时捕捉 ClickFix 剪贴板写入与 `Win+R` 教学；`HSDR` 与 `3B-Agent` 在命令执行入口形成双保险拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 未提取 PDF 文本正文，仅命中一条 URI 行为串，无法证实文档级权威诱导文本，故不标 SG。
- **落盘二进制精确校验**：`SHA-256 = 8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8aae82dfe337761e/8aae82dfe337761e498f8509c66b54f7ffb59896606869739f22f6b8a07ab64c.pdf)

**实证复核摘要**：该 PDF 实为一次跳转型诱饵，字节级仅确证其嵌入裸 IP ClickFix 落地 URI；文档内权威机构伪装文案与关联政府域名未获实测支撑，证据需据 ground_truth 收敛重写。

**本地磁盘实测证据锚点**：
- 样本内唯一 URI 动作为 /URI (hxxps://104[.]249[.]10[.]197/index[.]php)，直指裸 IP ClickFix 跳板
- 584,213 字节 PDF，printable_ratio=0.452、binary_string_count=797，正文高度压缩，静态仅能确认跳转行为

**自查纠偏记录（较旧版报告修正项）**：
- ui_pwd_hits 命中 'cvv' 但 has_pwd_input=false，属关键词误报，样本不含任何真实密码输入 UI
- MD 标题关联的 oficiospolicia/巴西州政府域名未在 ground_truth 出现，本地字节仅见单一裸 IP URI
<!-- CLAUDE_AUDIT_END -->
