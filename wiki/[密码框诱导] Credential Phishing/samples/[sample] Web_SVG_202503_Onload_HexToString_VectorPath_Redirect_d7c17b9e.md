---
title: "Web 2025-03 含真实矢量路径掩护的 onload + hexToString 解码跳转 SVG 钓鱼实样（d7c17b9e）"
type: sample_analysis
track: "密码框诱导"
platform: "Web"
family: "SVG-Onload-HexRedirect-Phish"
sha256: "d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb"
first_seen: "2025-03-12"
source_pool: "live_malwarebazaar"
parent_event: "[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d7c17b9e274b724a\d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb.zip"
attack_surface: ["Web-SVG-Phishing-Smuggling", "Web-Onload-AutoRedirect"]
coercion_mechanisms: ["silent-browser-auto-redirect-to-phish"]
evasion_techniques: ["svg-root-onload-event-trigger", "hex-to-string-url-hiding", "real-bezier-vector-path-camouflage"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
---

# Web 2025-03 含真实矢量路径掩护的 onload + hexToString 解码跳转 SVG 钓鱼实样（d7c17b9e）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb` |
| **原始交付文件名 / 归档** | `d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb.svg` |
| **归属家族 / 赛道** | `SVG-Onload-HexRedirect-Phish` / **密码框诱导**（`Web`） |
| **首次捕获 / 归档日期** | `2025-03-12`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,442` 字节 |
| **本地落盘路径（永久留存）** | [d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb.svg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d7c17b9e274b724a/d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb.svg) |
| **本地归档路径** | [d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb.zip) |
| **父级事件档案** | [[[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管]] |

## 2. 核心发现摘要

2025-03-12 捕获的 1,442 字节高隐蔽跳转型钓鱼 SVG（`d7c17b9e`）。区别于零图形节点的空壳 SVG，本样本包含完整贝塞尔曲线 `<path d="m 2015.26,0 c 1112.97,..." style="fill:#fff">` 模拟真实矢量图标外形以规避“无矢量节点”静态启发规则，同时在根标签绑定 `onload="redirectToLink()"`，借 `hexToString()` 在运行时将十六进制密文实时还原为钓鱼 URL 并自动跳转。

## 3. 逆向与静态结构实证

- 根标签 `onload` + 十六进制隐藏 URL：`onload="redirectToLink()"` 搭配 `hex.match(/.{1,2}/g).map(byte => String.fromCharCode(parseInt(byte, 16))).join('')`，源码中零明文 `http`/`https` 字符串。
- 白色隐形矢量曲线垫片：`<path ... style="fill:#fff">` 在白底上视觉不可见却能骗过仅统计 `<path>` 存在性的粗粒度过滤。

## 4. 完整诱导与攻击链还原

以业务附件发送 `.svg` -> 浏览器打开瞬间触发根元素 `onload` -> `hexToString` 解码目标钓鱼页地址并零点击跳转至凭证收割门户。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-SVG-Phishing-Smuggling`, `Web-Onload-AutoRedirect`
- **诱导心理机制**：`silent-browser-auto-redirect-to-phish`
- **对抗逃逸特征**：`svg-root-onload-event-trigger`, `hex-to-string-url-hiding`, `real-bezier-vector-path-camouflage`
- **分层落地判定**：`SG` 对任何 `.svg` 根元素含 `onload=` 事件属性且内嵌 `parseInt(..., 16)`/`String.fromCharCode` 动态解码脚本直接 100% 判黑；`page-tagger` 与 `3B-Agent` 追踪跳转落地页拦截密码框。
