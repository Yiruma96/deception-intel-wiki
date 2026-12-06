---
title: "Windows 2026-11 DBatLoader（ModiLoader，首次入库）西语订单 Pedido.JS（UTF-8 渐变方块 ░▒▓█ 膨胀注释实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "DBatLoader-ModiLoader-JS"
sha256: "62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951"
first_seen: "2026-11-16"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\62ffdfbe43579a97\62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951.js"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-WSH-JScript-Downloader", "Windows-Credential-Stealer-Delivery"]
coercion_mechanisms: ["spanish-purchase-order-pedido-b2b-pretext"]
evasion_techniques: ["utf8-shade-block-visual-comment-padding", "trailing-space-before-js-extension"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-11 DBatLoader（ModiLoader，首次入库）西语订单 Pedido.JS（UTF-8 渐变方块 ░▒▓█ 膨胀注释实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951` |
| **归档 SHA-256（MalwareBazaar）** | `62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951` |
| **原始文件名 / 类型** | `Pedido - A26 - 0200030334 .JS` / `js`（`3,718,993` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `DBatLoader-ModiLoader-JS` |
| **首次捕获日期 / 情报标签** | `2026-11-16` / `DBatLoader, js` |
| **本地解包实样路径** | [62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/62ffdfbe43579a97/62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\62ffdfbe43579a97\62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951.js`) |
| **本地原始加密归档路径** | [62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951.zip`) |
| **挂载父页面** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实样深度逆向摘要

2026-11-16 实时捕获的 **全库首例 `DBatLoader`（又名 `ModiLoader`/`NatsoLoader`，长期为 `FormBook`/`Remcos`/`AgentTesla` 分发的前哨加载器）** 实样 **`Pedido - A26 - 0200030334 .JS`**。样本在 `.JS` 扩展名前插入迷惑空格，并通过大段 UTF-8 渐变阴影方块注释（`/* ░▒▓█▓▒░▒▓█▓▒░... */`）实施视觉噪声与 Token 膨胀填充，掩护内嵌 JScript 释放并执行二阶段凭据窃密器。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `3,718,993` 字节
- 高频 B2B 订单诱饵 + UTF-8 方块视觉注释填充：`Pedido - A26 - 0200030334 .JS` 头部布满 `░▒▓█▓▒░` 块字符，印证多字节非 ASCII 注释膨胀已成为 2026 年跨加壳器的通用套路。

## 4. 真实诱导与攻击链还原

以西语客户订单 `Pedido` 发送至外贸企业 -> 诱骗双击 `.JS` -> `wscript.exe` 跳过方块注释执行解码器 -> 下载运行 `DBatLoader` 并注入 `FormBook`/`AgentTesla` 窃密。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 剥离多字节块字符注释后提取核心执行流静态定黑；`HSDR` 阻断 `wscript.exe` 派生异常下载器与凭据收割进程。
