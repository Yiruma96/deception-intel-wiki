---
type: sample-analysis
title: "Web 2024-04 知名初始访问团伙 TA577 八进制编码 URI 钓鱼 PDF（PDF 2.0 隐藏 https\072\057\057loginmlcrosoftonline[.]wobilya[.]info 同形字 M365 诱骗实样）"
track: APT攻击
platform: Web
family: "TA577-OctalURI-M365-PDF"
sha256: 197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a
sample_date: "2024-04-03"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/197e9e7523f08c0f/197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a.pdf"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] TA551劫持企业邮件回复链投递带密码发票压缩包诱导输密解压与启用宏加载器案.md"
attack_surface: ["PDF-URI-lure", "M365-credential-phishing"]
coercion_mechanisms: ["hijacked-email-thread-lure", "m365-login-urgency"]
evasion_techniques: ["octal-escaped-uri-obfuscation", "homoglyph-domain-spoof"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] TA551劫持企业邮件回复链投递带密码发票压缩包诱导输密解压与启用宏加载器案.md"
deception_subtype: web_credential_phishing
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Web 2024-04 知名初始访问团伙 TA577 八进制编码 URI 钓鱼 PDF（PDF 2.0 隐藏 https\072\057\057loginmlcrosoftonline[.]wobilya[.]info 同形字 M365 诱骗实样）

> 归属主线：`APT攻击` | 平台：`Web` | 家族：`TA577-OctalURI-M365-PDF` | 关联事件页：[[[APT] TA551劫持企业邮件回复链投递带密码发票压缩包诱导输密解压与启用宏加载器案]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a` |
| **归档 SHA-256（MalwareBazaar）** | `197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a` |
| **原始样本名 / 格式 / 体积** | `VOLUPTASW.pdf` / `pdf` / `62,841` bytes |
| **捕获时间 / 家族标签** | `2024-04-03` / `TA577-OctalURI-M365-PDF` |
| **本地解压样本路径（永久留存）** | [197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a.pdf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/197e9e7523f08c0f/197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a.pdf) |
| **本地原始加密归档（永久留存）** | [197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a.zip) |

## 2. 核心逆向发现与攻击手法剖析

2024-04-03 捕获的 **知名企业邮件线程劫持与勒索前哨组织 `TA577`（曾因大规模窃取 NTLM 哈希并投递 Pikabot/QakBot/BlackBasta 闻名）PDF 2.0 钓鱼实样 `VOLUPTASW.pdf`**（62.8 KB）。该样本巧妙利用 PDF 规范对字符串内八进制转义符（`\072` = `:`、`\057` = `/`、`\056` = `.`、`\077` = `?`、`\075` = `=`）的原生解析机制，将恶意跳转链接编码为 **`https\072\057\057loginmlcrosoftonline\056wobilya\056info\057\077OVRZ\075SUO`** 彻底绕过静态明文 URL 提取器；解码后显现极其隐蔽的同形字仿冒域名 **`hxxps://loginmlcrosoftonline[.]wobilya[.]info/?OVRZ=SUO`**（以小写 `l` 替换 `i` 伪造微软官方 `login.microsoftonline.com`）收割企业 M365 凭据或投放载荷！

### 实测字节级取证证据
- PDF 2.0 八进制转义 URI 与 `mlcrosoft` 同形字铁证：`%PDF-2.0` + `/URI (https\072\057\057loginmlcrosoftonline\056wobilya\056info\057\077OVRZ\075SUO)` 解码为 `hxxps://loginmlcrosoftonline[.]wobilya[.]info/?OVRZ=SUO`（62,841 字节）。

## 3. 端到端诱骗与执行链条

劫持企业邮件回复链发送 `VOLUPTASW.pdf` -> 八进制 URI 躲过网关 URL 扫描 -> 受害者点击 PDF 内按钮跳转同形字仿冒微软登录域 `loginmlcrosoftonline` 窃取 M365 账号密码与会话。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, page-tagger, 3B-Agent`
- **分层检出与防御落地**：`SG` 必须在提取 PDF `/URI` 时完整执行 PDF 八进制转义解码并识别 `mlcrosoft` 等视觉同形字仿冒；`page-tagger` 识别非官方域高仿 Microsoft 365 登录框实时阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — PDF 内 URI 动作与 M365 同形字登录页属可解析的明文诱骗链接，SG 可基于链接与页面文本判定。
- **落盘二进制精确校验**：`SHA-256 = 197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/197e9e7523f08c0f/197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a.pdf)

**实证复核摘要**：62 KB PDF 2.0（可打印率 0.787），第 9 号对象 URI 动作经八进制转义隐藏 M365 同形字登录链接 hxxps://loginmlcrosoftonline[.]wobilya[.]info，属 TA577 典型点击即钓鱼的凭据窃取前置页。文件级明文可完整核验，UI 密码框位于远端网页而非 PDF 内。

**本地磁盘实测证据锚点**：
- PDF 尾部 /Annots 的 URI 动作以八进制转义写成 https\072\057\057loginmlcrosoftonline\056wobilya\056info\057，解码后为 hxxps://loginmlcrosoftonline[.]wobilya[.]info。
- 域名字符串 loginmlcrosoftonline 以 “l” 冒充 “i” 构造同形字，伪装 Microsoft 在线登录入口。
<!-- CLAUDE_AUDIT_END -->
