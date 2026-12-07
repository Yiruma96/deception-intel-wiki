---
type: sample-analysis
title: "Windows 2025-11 XLoader（FormBook 后继）订单规格书 Order_Specifications_pdf.js（160 KB Hex 字典控制流混淆 + 拉取葡萄牙失陷站 Protected_Script.ps1 实样）"
track: "密码框诱导"
platform: "Windows"
family: "XLoader-HexObf-JS"
sha256: "f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e"
sample_date: "2025-11-24"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f403f97b712e31ae/f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-WSH-JScript-Dropper", "Windows-Credential-Stealer"]
coercion_mechanisms: ["b2b-order-specifications-pdf-double-extension-lure"]
evasion_techniques: ["javascript-obfuscator-hex-lookup-table", "compromised-portuguese-site-ps1-staging"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2025-11 XLoader（FormBook 后继）订单规格书 Order_Specifications_pdf.js（160 KB Hex 字典控制流混淆 + 拉取葡萄牙失陷站 Protected_Script.ps1 实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`XLoader-HexObf-JS` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e` |
| **归档 SHA-256（MalwareBazaar）** | `f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e` |
| **原始样本名 / 格式 / 体积** | `Order_Specifications_pdf.js` / `js` / `159,953` bytes |
| **捕获时间 / 家族标签** | `2025-11-24` / `XLoader-HexObf-JS` |
| **本地解压样本路径（永久留存）** | [f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f403f97b712e31ae/f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e.js) |
| **本地原始加密归档（永久留存）** | [f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-11-24 捕获的 **`XLoader`（FormBook 演进分支）外贸订单规格书诱饵 `Order_Specifications_pdf.js`**（160 KB）。与同期低熵 LLM 洁净脚本形成技术路线对比，该样本采用标准 `javascript-obfuscator` 高强度十六进制查找表混淆（`function _0x5a36(){var _0xf06830={_0xbfa3c5:0x3e3...}`），解码后指向被入侵葡萄牙企业域名 **`hxxps://cstaipas[.]pt/encrypt/Protected_Script[.]ps1`** 拉取二阶段载荷注入 `XLoader` 窃取表单提交与保存凭据。

### 实测字节级取证证据
- Hex 混淆查找表 + 葡萄牙失陷站铁证：`function _0x5a36()` 十六进制表（159,953 字节），载荷 URL 命中 `hxxps://cstaipas[.]pt/encrypt/Protected_Script[.]ps1`。

## 3. 端到端诱骗与执行链条

以伪 PDF 双扩展名 `Order_Specifications_pdf.js` 诱骗双击 -> `wscript.exe` 解码下载 `Protected_Script.ps1` -> 内存注入 `XLoader` 收割浏览器与邮箱凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对伪 `_pdf.js` 含高密度 `_0x` 十六进制查表混淆且外连 `.ps1` 100% 静态判黑；`HSDR` 阻断 `wscript.exe` 拉起无窗 PowerShell 下载载荷。
