---
title: "Web 2026-01 FACTURA DE COBRO.svg（SVG 嵌套 SVG Base64 动态 DOM 替换 + 实体混淆跳转实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Web
family: "SVG-Nested-DOM-Smuggling"
sha256: 60bd033d7e7366867fd992daa519609a5096e50cce53d4beca820993e369c8d4
first_seen: "2026-01-13"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\60bd033d7e736686\\60bd033d7e7366867fd992daa519609a5096e50cce53d4beca820993e369c8d4.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\60bd033d7e7366867fd992daa519609a5096e50cce53d4beca820993e369c8d4.zip"
attack_surface: ["Web-SVG-Phishing-Smuggling", "Web-Invoice-Lure"]
coercion_mechanisms: ["fake-pdf-preview-unavailable-lure", "spanish-billing-invoice-urgency"]
evasion_techniques: ["nested-svg-in-svg-base64", "script-octet-stream-container", "dom-importNode-script-reexec"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — 该样本为明文 SVG，Base64 二层载荷可完整还原且 JS 明文可读，静态层（SG）具备充分解析条件，不存在不透明二进制壁垒。
- **落盘二进制精确校验**：`SHA-256 = 60bd033d7e7366867fd992daa519609a5096e50cce53d4beca820993e369c8d4` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/60bd033d7e736686/60bd033d7e7366867fd992daa519609a5096e50cce53d4beca820993e369c8d4.svg)

**实证复核摘要**：该实样为 11,202 字节明文 SVG，字节级可完整解析：外层以『loading image』占位与 application/octet-stream 脚本容器承载 Base64 第二层 SVG，再经 importNode 与 SVG 命名空间下的 script 重建实现动态 DOM 替换与脚本二次执行，嵌套走私手法成立。第二层 SVG 以实体混淆的『Factura no disponible』与『vista previa』文本呈现西语假发票/假 PDF 预览诱饵。但 ground_truth 显示 urls 为空、无密码输入框，任何跳转目标或凭据采集页面均不在实测字节中，原报告『实体混淆跳转』与『密码框诱导』定性缺乏样本级证据。静态可解性充分，不存在不透明二进制边界；建议保留其手法剖析，但将其移出密码框诱导子赛道，改归 Web 假文档 / SVG 走私诱饵子类。

**本地磁盘实测证据锚点**：
- 本地实样 11,202 字节，文件名即 SHA-256（60bd033d…e369c8d4）且与实测一致，magic 为明文『3c 73 76 67』（『<svg xml』）；外层 SVG 以『loading image[.][.][.]』占位文本伪装加载状态。
- 外层 `<script id="b64" type="application/octet-stream">` 内的 Base64 解码后得到第二层 SVG，其标题为实体混淆的西语『F&#97;ctura&#x61; no disponible』，描述含『vista previa』等假 PDF 预览不可用话术。
- 尾段 JS 通过 `document[.]importNode(child, true)` 与 `querySelectorAll('script')` 在 SVG 命名空间重建 script 节点并 `appendChild`，实现嵌套脚本二次执行与动态 DOM 替换；ground_truth 中 urls 为空且 has_pwd_input 为 false。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 标题与 evasion 标签主张『实体混淆跳转 / html-entity-url-obfuscation』，但 ground_truth 中 urls 为空，未出现任何跳转 URL；实体混淆仅见于二层 SVG 文本（如 F&#97;ctura&#x61;），并非 URL 实体混淆，跳转定性超出实测字节。
- 原 MD 将其归入「密码框诱导」，但 ground_truth 的 has_pwd_input 为 false，字节中无密码框、网页登录框或银行覆盖层；实样呈现的是『Factura no disponible / vista previa』假发票与假 PDF 预览诱饵，子赛道归类缺乏样本级证据。
<!-- CLAUDE_AUDIT_END -->
