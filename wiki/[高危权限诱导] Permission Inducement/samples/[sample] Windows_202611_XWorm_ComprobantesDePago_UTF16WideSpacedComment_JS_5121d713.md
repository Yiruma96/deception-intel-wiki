---
type: sample-analysis
title: "Windows 2026-11 XWorm 西班牙语付款凭证 COMPROBANTES DE PAGO.js（227 KB UTF-16LE 宽字符散词注释膨胀对抗实样）"
track: "高危权限诱导"
platform: "Windows"
family: "XWorm-UTF16Spaced-JS"
sha256: "5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623"
sample_date: "2026-11-27"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5121d713ffad08cf/5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/5121d713ffad08cfe366d2fb24b680b5ea142df7d906fb61d09e4b2baaa80623.zip"
parent_page: "[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密.md"
attack_surface: ["Windows-WSH-JScript-Dropper", "Windows-RAT-Delivery"]
coercion_mechanisms: ["spanish-payment-receipt-comprobantes-de-pago-lure"]
evasion_techniques: ["utf16le-widechar-js-encoding", "english-dictionary-word-salad-comment-bloat"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
