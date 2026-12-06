---
title: "Web 2025-03 Receipt_.svg 凭据钓鱼（Kratos 套件隐藏锚点 + 仿 Azure SharePoint 预填企业邮箱实样）"
type: sample_analysis
track: "密码框诱导"
platform: "Web"
family: "Kratos-SVG-SharePoint-Phish"
sha256: "fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477"
first_seen: "2025-03-05"
source_pool: "live_malwarebazaar"
parent_event: "[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fa0f8f2150a17dc9\fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477.zip"
attack_surface: ["Web-SVG-Phishing-Smuggling", "Web-SharePoint-Brand-Impersonation"]
coercion_mechanisms: ["payment-receipt-svg-lure", "prefilled-corporate-email-fragment"]
evasion_techniques: ["kratos-kit-yoluqo-affine-guard", "hidden-anchor-display-toggle", "ai-prose-xml-comments", "sharepoint-subdomain-spoofing"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
---

# Web 2025-03 Receipt_.svg 凭据钓鱼（Kratos 套件隐藏锚点 + 仿 Azure SharePoint 预填企业邮箱实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477` |
| **原始交付文件名 / 归档** | `Receipt_.svg` |
| **归属家族 / 赛道** | `Kratos-SVG-SharePoint-Phish` / **密码框诱导**（`Web`） |
| **首次捕获 / 归档日期** | `2025-03-05`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,307` 字节 |
| **本地落盘路径（永久留存）** | [fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477.svg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/fa0f8f2150a17dc9/fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477.svg) |
| **本地归档路径** | [fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477.zip) |
| **父级事件档案** | [[[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管]] |

## 2. 核心发现摘要

2025-03-05 捕获的 1,307 字节收据诱饵 `Receipt_.svg`（`fa0f8f21`），与 Wave 37 五个月后的 `ACHStub_XNZSCHPTIF.svg`（`25657c17`）直接实证了 **`Kratos` SVG 钓鱼套件横跨 2025 年 3 月至 8 月的长期演进**：共享完全相同的 `yoluqo()` 解码守卫、隐藏元素 `<a id="xicebi" style="display:none;">` 及相同英文散文注释（`He composed a beautiful painting in the woods.`），早期本版直接向隐藏锚点写入高仿微软共享文档子域 **`hxxps://azsharepointonlinem[.]faxstoragepro[.]com/MAZRA#jjimenez@perustn[.]com`**（后期 8 月版升级叠加 Google DoubleClick 开放重定向跳板）。

## 3. 逆向与静态结构实证

- 跨半年 Kratos 套件代际演进铁证：3 月版 `fa0f8f21` 直连仿冒子域 `azsharepointonlinem[.]faxstoragepro[.]com` 并借 Fragment 预填目标邮箱 `#jjimenez@perustn[.]com`；8 月版 `25657c17` 则在相同 `xicebi`/`yoluqo` 框架外再套一层 `adclick.g.doubleclick.net` 白域重定向。

## 4. 完整诱导与攻击链还原

以付款收据 `Receipt_.svg` 发送给企业员工 -> 浏览器打开运行 `yoluqo` 守卫激活全屏隐藏链接跳往假 Azure SharePoint 在线文档登录页并自动预填企业邮箱 -> 诱输 M365 密码。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-SVG-Phishing-Smuggling`, `Web-SharePoint-Brand-Impersonation`
- **诱导心理机制**：`payment-receipt-svg-lure`, `prefilled-corporate-email-fragment`
- **对抗逃逸特征**：`kratos-kit-yoluqo-affine-guard`, `hidden-anchor-display-toggle`, `ai-prose-xml-comments`, `sharepoint-subdomain-spoofing`
- **分层落地判定**：`SG` 针对 `.svg` 内含 `application/ecmascript` + `style="display:none;"` 锚点动态赋 `href` + `#<email>` 预填特征一举覆盖整个 `Kratos` 半年多代变种；`page-tagger` 识别假 SharePoint 登录框。
