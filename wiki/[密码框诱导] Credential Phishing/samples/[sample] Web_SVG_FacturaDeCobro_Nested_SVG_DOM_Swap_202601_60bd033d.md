---
title: "Web 2026-01 FACTURA DE COBRO.svg（SVG 嵌套 SVG Base64 动态 DOM 替换 + 实体混淆跳转实样）"
type: sample_analysis
track: "密码框诱导"
platform: "Web"
family: "SVG-Nested-DOM-Smuggling"
sha256: "60bd033d7e7366867fd992daa519609a5096e50cce53d4beca820993e369c8d4"
first_seen: "2026-01-13"
source_pool: "live_malwarebazaar"
parent_event: "[事件] StrelaStealer 欧洲本地化假发票ZIP与WebDAV无文件邮箱凭据窃密木马.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\60bd033d7e736686\60bd033d7e7366867fd992daa519609a5096e50cce53d4beca820993e369c8d4.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\60bd033d7e7366867fd992daa519609a5096e50cce53d4beca820993e369c8d4.zip"
attack_surface: ["Web-SVG-Phishing-Smuggling", "Web-Invoice-Lure"]
coercion_mechanisms: ["fake-pdf-preview-unavailable-lure", "spanish-billing-invoice-urgency"]
evasion_techniques: ["nested-svg-in-svg-base64", "script-octet-stream-container", "dom-importNode-script-reexec", "html-entity-url-obfuscation"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
---

# Web 2026-01 FACTURA DE COBRO.svg（SVG 嵌套 SVG Base64 动态 DOM 替换 + 实体混淆跳转实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `60bd033d7e7366867fd992daa519609a5096e50cce53d4beca820993e369c8d4` |
| **原始交付文件名 / 归档** | `FACTURA DE COBRO.svg` |
| **归属家族 / 赛道** | `SVG-Nested-DOM-Smuggling` / **密码框诱导**（`Web`） |
| **首次捕获 / 归档日期** | `2026-01-13`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `11,202` 字节 |
| **本地落盘路径（永久留存）** | [60bd033d7e7366867fd992daa519609a5096e50cce53d4beca820993e369c8d4.svg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/60bd033d7e736686/60bd033d7e7366867fd992daa519609a5096e50cce53d4beca820993e369c8d4.svg) |
| **本地归档路径** | [60bd033d7e7366867fd992daa519609a5096e50cce53d4beca820993e369c8d4.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/60bd033d7e7366867fd992daa519609a5096e50cce53d4beca820993e369c8d4.zip) |
| **父级事件档案** | [[[事件] StrelaStealer 欧洲本地化假发票ZIP与WebDAV无文件邮箱凭据窃密木马]] |

## 2. 核心发现摘要

2026-01-13 在野捕获的西班牙语催款发票附件 `FACTURA DE COBRO.svg`（11.17 KB）。本样本展示了一种极为隐蔽的 **SVG-in-SVG 动态 DOM 整树替换**技术：外层 SVG 仅显示极简灰色提示 `loading image...`，并把 7.49 KB 的二阶段高仿 PDF 报错界面藏在 `<script id="b64" type="application/octet-stream">` 数据块中；加载后脚本清空外层 DOM、导入解码后的内层 SVG 节点，并用 `createElementNS` 重新激活带十进制/十六进制 HTML 实体混淆的跳转脚本（`&#104;ttps://&#x6A;a[.]cat/kangc8`）。

## 3. 逆向与静态结构实证

- 非典型数据藏匿：将 7,490 字节内层完整 SVG 编码为 Base64 置于 `type="application/octet-stream"` 的 `<script id="b64">` 标签内，规避只扫描常规 `<script>` 可执行代码的静态网关。
- DOM 整树替换与脚本复活：尾部脚本执行 `while (current.firstChild) current.removeChild(...)` -> `document.importNode(child, true)` -> 遍历 `newDoc.querySelectorAll('script')` 以 `createElementNS` 重新挂载，使内层跳转脚本立即生效。
- 内层西语 PDF 视觉诱饵与混合实体混淆：解码后内层 SVG 伪造 PDF 预览失败界面（`F&#97;ctur&#x61; no disponible` / `Abrir ZIP` / `Haz clic para descargar o abrir el archivo ZIP con la factura.`），同时自动触发 `location.href='&#104;ttps://&#x6A;a[.]cat/kangc8'`（加泰罗尼亚短链）完成零点击/点击双保险跳转。

## 4. 完整诱导与攻击链还原

西语账单邮件附带 `FACTURA DE COBRO.svg` -> 受害者浏览器打开先见 `loading image...` -> 瞬间被内层 Base64 解码的假 PDF 发票预览界面替换并自动/点击跳往短链 `ja[.]cat/kangc8` -> 投递下游凭证钓鱼页或恶意 ZIP。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-SVG-Phishing-Smuggling`, `Web-Invoice-Lure`
- **诱导心理机制**：`fake-pdf-preview-unavailable-lure`, `spanish-billing-invoice-urgency`
- **对抗逃逸特征**：`nested-svg-in-svg-base64`, `script-octet-stream-container`, `dom-importNode-script-reexec`, `html-entity-url-obfuscation`
- **分层落地判定**：`SG` 针对 `.svg` 内含 `<script type="application/octet-stream">` 超长 Base64 块与 `createElementNS(..., "script")` 动态脚本复活模式直接拦截；`page-tagger` 在渲染后实时识别伪 PDF 预览报错界面与西班牙语“打开账单 ZIP”强诱导；`3B-Agent` 追踪 DOM 整树替换与短链跳转完成零漏报阻断。
