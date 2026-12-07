---
type: sample-analysis
title: "Windows 2026-11 XWorm 西班牙语付款凭证 COMPROBANTES DE PAGO.js（227 KB UTF-16LE 宽字符散词注释膨胀对抗实样）"
track: 其他用户行为诱骗
platform: Windows
family: "XWorm-UTF16Spaced-JS"
sha256: 5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623
sample_date: "2026-11-27"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5121d713ffad08cf/5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-JScript-File", "UTF-16LE-Obfuscation"]
coercion_mechanisms: ["payment-receipt-lure-unverified"]
evasion_techniques: ["utf16le-widechar-encoding", "dictionary-word-salad-comment-bloat", "file-size-inflation-via-comments"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2026-11 XWorm 西班牙语付款凭证 COMPROBANTES DE PAGO.js（227 KB UTF-16LE 宽字符散词注释膨胀对抗实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`XWorm-UTF16Spaced-JS` | 关联事件页：[[[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623` |
| **归档 SHA-256（MalwareBazaar）** | `5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623` |
| **原始样本名 / 格式 / 体积** | `COMPROBANTES DE PAGO.js` / `js` / `227,674` bytes |
| **捕获时间 / 家族标签** | `2026-11-27` / `XWorm` |
| **本地解压样本路径（永久留存）** | [5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/5121d713ffad08cf/5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623.js) |
| **本地原始加密归档（永久留存）** | [5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-27 实时捕获的西语区财务付款回执诱饵 **`COMPROBANTES DE PAGO.js`**（227.6 KB，`XWorm`）。脚本以 UTF-16LE 宽字符编码存储（打破仅按 UTF-8/ASCII 扫描的静态规则），并在大段注释块中以冷门英文词典散词（`detune (alborak) Ingush twill. Granada overmix fluorochrome ... erythroxylaceae`）制造 227 KB 体积膨胀以掩护底层 `wscript.exe` 解码拉起 `XWorm` 远控。

### 实测字节级取证证据
- UTF-16LE 宽字符 + 生僻英文词注释铁证：`// detune (alborak) Ingush twill. Granada overmix fluorochrome.` + 尾部 `erythroxylaceae`（227,674 字节）。

## 3. 端到端诱骗与执行链条

冒充西语客户发送付款凭证 `COMPROBANTES DE PAGO.js` -> UTF-16LE 编码躲过 ASCII 网关规则 -> `wscript.exe` 解析运行植入 `XWorm`。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 统一解码 UTF-16LE 并剔除异常词典散词注释后静态判黑；`HSDR` 拦截 `wscript.exe` 派生 PowerShell 或持久化驻留。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为 UTF-16LE 明文 JScript，BOM/CRLF 与注释结构可直接解码解析，SG 静态层适用；仅载荷逻辑因注释膨胀与取证切片有限而需沙箱确认。
- **落盘二进制精确校验**：`SHA-256 = 5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5121d713ffad08cf/5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623.js)

**实证复核摘要**：本地实测确认该文件为 227,674 字节的 UTF-16LE 明文 JScript，BOM/CRLF 头、英文生僻词注释膨胀与尾部少量 var 字符串赋值均可复核，属于典型的注释填充式脚本容器。可验证的反分析特征仅为宽字符编码与散词注释膨胀；MD 所载 XWorm 家族、`COMPROBANTES DE PAGO.js` 西语付款凭证诱饵及远控窃密链在 ground_truth 中无对应证据（URL 为空、无密码输入框、无载荷明文），应视为未证实元数据。父页面 AsyncRAT/TryCloudflare/假税务发票叙事与本样本亦不一致，建议保留样本但按实测字节重写证据并撤回不可验证的家族与诱饵命名。

**本地磁盘实测证据锚点**：
- 落盘文件 227,674 字节，实际 SHA-256 `5121d713…a80623` 与文件名一致；magic 头 `ff fe 0d 00 0a 00` 为 UTF-16LE BOM + CRLF，确证宽字符 JScript 编码。
- text_head 为 `//` 注释区，内容为英文生僻词散词堆砌（如 `detune (alborak) Ingush twill[.] Granada overmix fluorochrome[.]`、`blossomest[.]Tannenberg`），符合注释膨胀式反静态手法。
- text_tail 仅见 `var skippered/techomaticblog/homophene/fuckhouse` 等字符串赋值；本轮取证提取 urls 为空、无密码输入框，未发现网络 IOC 或明文载荷。

**自查纠偏记录（较旧版报告修正项）**：
- MD 将原始样本名写为 `COMPROBANTES DE PAGO.js` 并主打西语付款凭证诱饵，但 ground_truth.file_name 仅为 SHA-256 哈希名，样本头尾亦无西语文本，原始文件名与诱饵主题均不可字节验证。
- MD 指认家族为 XWorm 并叙述远控窃密行为链，但实测仅有英文生僻词注释与少量 var 字符串；urls 为空、has_pwd_input=false，无 C2、载荷或持久化证据，家族归属与行为链不可验证。
- 父页面为 AsyncRAT 滥用 TryCloudflare 隧道 + 假税务发票事件，与本 MD 的 XWorm/付款凭证叙事不一致，存在跨样本串页。
- 样本归入 [高危权限诱导]，但实测无权限弹窗、假密码框或诱导授权 UI（has_pwd_input=false），目录归属与实测行为不符。
<!-- CLAUDE_AUDIT_END -->
