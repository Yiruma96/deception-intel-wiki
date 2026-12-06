---
title: "Web 西班牙语外贸订单规范 334KB 重度混淆 HTML Smuggling 实样（desckvbrat[.]com[.]br / d9fab11c）"
type: sample_analysis
track: "密码框诱导"
platform: "Web"
family: "LatAm-B2B-HTMLSmuggling"
sha256: "d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b"
first_seen: "2024-09-23"
source_pool: "live_malwarebazaar"
parent_event: "[事件] 伪造Microsoft Azure信息保护与Outlook登录动画HTML附件定向窃取外交政务凭据.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d9fab11ca4564355\d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b.htm"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b.zip"
attack_surface: ["Web-HTML-Smuggling", "Web-B2B-Trade-Phish"]
coercion_mechanisms: ["spanish-b2b-order-specification-lure"]
evasion_techniques: ["334kb-heavy-js-obfuscator-packing", "hex-array-control-flow-flattening", "embedded-payload-smuggling"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
---

# Web 西班牙语外贸订单规范 334KB 重度混淆 HTML Smuggling 实样（desckvbrat[.]com[.]br / d9fab11c）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b` |
| **原始交付文件名 / 归档** | `d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b.htm` |
| **归属家族 / 赛道** | `LatAm-B2B-HTMLSmuggling` / **密码框诱导**（`Web`） |
| **首次捕获 / 归档日期** | `2024-09-23`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `342,080` 字节 |
| **本地落盘路径（永久留存）** | [d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b.htm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d9fab11ca4564355/d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b.htm) |
| **本地归档路径** | [d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d9fab11ca4564355df28e79295d53248b601e2bb117b6fdb9b972e07ba8b176b.zip) |
| **父级事件档案** | [[[事件] 伪造Microsoft Azure信息保护与Outlook登录动画HTML附件定向窃取外交政务凭据]] |

## 2. 核心发现摘要

334 KB 拉美/西语外贸定向攻击 HTML Smuggling 样本（标题 `Especificacin del pedido y perfil de la empresa`——“订单规范与公司简介”，关联巴西域标签 `desckvbrat[.]com[.]br`）。与 `2c132f6b`（2026 类工程语义混淆）形成鲜明代际对照，本样本采用经典 `obfuscator.io` 式重度控制流平坦化与多参十六进制查表（`_0x201916(0x540, 0x4cd, ...)`），将完整二阶段载荷/钓鱼逻辑打包进 334 KB 单 HTML 附件绕过邮件二进制附件过滤。

## 3. 逆向与静态结构实证

- 重度控制流混淆与 334 KB 载荷包裹：尾部逻辑布满多参十六进制查表函数与算术常量折叠（`-0x1b49+-0xcc9*-0x1+0x10*0xe8`），以超大单文件体积包裹编码后二阶段窃密/银行载荷。
- 西语外贸 B2B 话术：瞄准进出口与采购部门，以“订单规范及公司资质档案”作为高打开率邮件附件诱饵。
- 代际混淆对照锚点：与 2026-05 `2c132f6b` 并置展示 2024 -> 2026 HTML Smuggling 从高熵 `_0x` 混淆向低熵类 LLM 语义变量名演进的清晰轨迹。

## 4. 完整诱导与攻击链还原

外贸询盘邮件附带 334 KB `.htm` 附件 -> 绕过针对 `.exe`/`.zip` 的邮件网关拦截 -> 本地浏览器解混淆并动态合成/触发恶意下载或登录窃密页面。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-HTML-Smuggling`, `Web-B2B-Trade-Phish`
- **诱导心理机制**：`spanish-b2b-order-specification-lure`
- **对抗逃逸特征**：`334kb-heavy-js-obfuscator-packing`, `hex-array-control-flow-flattening`, `embedded-payload-smuggling`
- **分层落地判定**：`SG` 针对 >150 KB 本地 `.htm` 含高频 `_0x` 查表与算术控制流平坦化直接标黑；`page-tagger` 监控本地 `.htm` 运行后产生的 Blob 自动下载或凭据表单渲染；`3B-Agent` 结合外贸附件场景阻断。
