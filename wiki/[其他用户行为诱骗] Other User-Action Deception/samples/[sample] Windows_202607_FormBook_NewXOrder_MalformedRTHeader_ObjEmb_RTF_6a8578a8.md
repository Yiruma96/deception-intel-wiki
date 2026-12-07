---
type: sample-analysis
title: "Windows 2026-07 FormBook 外贸订单 NewXOrder#2026-00398_PDF.rtf（畸形 {\rt 头部绕过解析 + 混淆 \objemb\objdata 公式漏洞实样）"
track: 其他用户行为诱骗
platform: Windows
family: "FormBook-Malformed-RTF"
sha256: 6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0
sample_date: "2026-07-20"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6a8578a8755cf42d/6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0.rtf"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-RTF-Obfuscated-Payload", "Windows-Credential-Stealer-Dropper"]
coercion_mechanisms: ["document-attachment-open-lure"]
evasion_techniques: ["malformed-rt-header-parser-evasion", "randomized-control-word-numeric-chaff"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-07 FormBook 外贸订单 NewXOrder#2026-00398_PDF.rtf（畸形 {\rt 头部绕过解析 + 混淆 \objemb\objdata 公式漏洞实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`FormBook-Malformed-RTF` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0` |
| **归档 SHA-256（MalwareBazaar）** | `6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0` |
| **原始样本名 / 格式 / 体积** | `NewXOrder#2026-00398_PDF.rtf` / `rtf` / `135,959` bytes |
| **捕获时间 / 家族标签** | `2026-07-20` / `Formbook` |
| **本地解压样本路径（永久留存）** | [6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0.rtf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6a8578a8755cf42d/6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0.rtf) |
| **本地原始加密归档（永久留存）** | [6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-07-20 实时捕获的 **`FormBook`（XLoader）B2B 订单诱饵 `NewXOrder#2026-00398_PDF.rtf`**（136 KB）。该样本刻意破坏标准 RTF 魔数——将标准 `{\rtf1` 截断改写为畸形头 **`{\rt`**（Microsoft Word 宽容解析器仍可正常打开渲染，但大量依赖 `{\rtf` 魔数的安全网关与静态解析器会直接放行！），并在正文用随机符号与超长数字控制字（`\object56747863\objemb57395753`、`{\*\objdata125422`）包裹恶意 OLE 公式对象（CVE-2017-11882 等经典漏洞链），零点击或单击打开即静默注入 `FormBook` 窃取表单提交数据、键盘记录与保存密码。

### 实测字节级取证证据
- 畸形 RTF 头与混淆 OLE 铁证：文件起始字节为 `{\rt {\*\m2dD4a1EkiP3bN...`（非标准 `{\rtf`），中段含 `\object56747863\objemb57395753` 与 `{\*\objdata125422`（135,959 字节）。

## 3. 端到端诱骗与执行链条

以外贸新订单 `NewXOrder#2026-00398_PDF.rtf` 发送至业务邮箱 -> 畸形 `{\rt` 头部绕过网关魔数检查 -> Word 宽容解析触发内嵌 OLE 漏洞无交互落地 `FormBook` -> 劫持浏览器表单与系统凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 兼容 Word 宽容解析规则（识别 `{\rt` 畸形头 + 带随机数字后缀的 `\objemb`/`\objdata`）直接静态判黑；`HSDR` 阻断 `WINWORD.EXE` 或 `EQNEDT32.EXE` 异常派生进程与内存 Shellcode 注入。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — RTF 是文本容器，ground_truth 中已有 head/tail 实测字节，可直接解析控制词与高熵载荷段，因此 SG 层适用；但嵌入对象流尚未解包，SG 结论仅覆盖文档结构与混淆层。
- **落盘二进制精确校验**：`SHA-256 = 6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6a8578a8755cf42d/6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0.rtf)

**实证复核摘要**：该样本为 135,959 字节 RTF，实测 magic `7b5c72740d0d7b5c` 显示 `\rtf` 关键字被截断为 `{\rt`，随后以 `{\*\` 忽略目标承载随机控制词与大段高熵数据，全文无明文 URL、无密码输入域。就本地字节可见范围而言，它是一种在文档打开时静默投放窃密器的载体，不具备前台假密码弹窗、网页登录框或银行覆盖层。原报告声称的 `\objemb\objdata` 公式漏洞利用与 FormBook 家族归属无法在当前 head/tail 取证片段内复核，须解包嵌入对象流方可定论。

**本地磁盘实测证据锚点**：
- 实测 magic 为 `7b5c72740d0d7b5c`，即 `{\rt` 后紧跟两个回车符（0x0d 0x0d）再进入新组 `{\`，标准 `\rtf` 关键字被截断为畸形 `{\rt`；文件体积 135,959 字节。
- 头部紧随 `{\*\` 忽略目标后，是以随机字母命名的控制词 `\m2dD4a1EkiP3bNxxQWwyiw2seQuWHC0IwSiw1OaWtD2h6c2HoOJwXIcH5EH2kd7fm5P33EKX4tRE9TZTpbtZc4BwzpWETZ0vCDt5YstLBznD9gEYNSoOO2PtHVmcrmL667IZx7ww9oE9W4eaNDFwGyw9sXCjJ1lFQ4n3di7OrdwZeOVajBLjcgRlgDx7E7x`，其后是大段数字/符号随机抖动的载荷数据。
- 全文未提取到任何明文 URL（`urls: []`），且 `has_pwd_input: false`，样本自身不含假密码输入框、网页登录框或银行覆盖层 UI。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD把归档 zip 与解包 rtf 的 SHA-256 记为同一值，但两个不同容器不可能同哈希，属字段逻辑缺陷。
- 原MD标题声称存在 `\objemb\objdata` 公式漏洞，但 ground_truth 的 head/tail 片段只见 `{\*\<随机控制词>` 与高熵数据，未出现这两个字面控制词，需解包嵌入对象复核后才能闭合。
- 原始文件名 `NewXOrder#2026-00398_PDF.rtf` 与家族标签 Formbook 在 ground_truth 中均无对应字段（磁盘文件名仅为哈希），当前无法佐证。
<!-- CLAUDE_AUDIT_END -->
