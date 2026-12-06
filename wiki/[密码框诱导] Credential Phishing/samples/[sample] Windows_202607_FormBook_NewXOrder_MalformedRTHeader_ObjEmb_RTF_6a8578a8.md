---
type: sample-analysis
title: "Windows 2026-07 FormBook 外贸订单 NewXOrder#2026-00398_PDF.rtf（畸形 {\rt 头部绕过解析 + 混淆 \objemb\objdata 公式漏洞实样）"
track: "密码框诱导"
platform: "Windows"
family: "FormBook-Malformed-RTF"
sha256: "6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0"
sample_date: "2026-07-20"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6a8578a8755cf42d/6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0.rtf"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-RTF-OLE-Exploit", "Windows-Credential-Stealer"]
coercion_mechanisms: ["b2b-new-order-pdf-disguised-rtf-lure"]
evasion_techniques: ["malformed-rt-magic-header-parser-evasion", "randomized-control-word-numeric-chaff", "obfuscated-objemb-objdata-ole-exploit"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
