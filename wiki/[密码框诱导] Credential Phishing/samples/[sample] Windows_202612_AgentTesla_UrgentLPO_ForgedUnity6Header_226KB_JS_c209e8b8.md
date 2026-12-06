---
title: "Windows 2026-12 AgentTesla 紧急采购单 DEC URGENT LPO.js（伪造 Unity 6 商业引擎版权头 v6000.0.725 反检测实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "AgentTesla-ForgedUnity-JS"
sha256: "c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d"
first_seen: "2026-12-05"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c209e8b877de11e5\c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d.js"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d.zip"
parent_page: "[事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马.md"
attack_surface: ["Windows-WSH-JScript-Stealer", "AI-Benign-Engine-Header-Camouflage"]
coercion_mechanisms: ["december-urgent-lpo-purchase-order-urgency"]
evasion_techniques: ["forged-unity-technologies-v6000-copyright-header", "clean-datamodel-helper-code-camouflage"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-12 AgentTesla 紧急采购单 DEC URGENT LPO.js（伪造 Unity 6 商业引擎版权头 v6000.0.725 反检测实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d` |
| **归档 SHA-256（MalwareBazaar）** | `c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d` |
| **原始文件名 / 类型** | `DEC URGENT LPO.js` / `js`（`226,040` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `AgentTesla-ForgedUnity-JS` |
| **首次捕获日期 / 情报标签** | `2026-12-05` / `AgentTesla, js` |
| **本地解包实样路径** | [c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c209e8b877de11e5/c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c209e8b877de11e5\c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d.js`) |
| **本地原始加密归档路径** | [c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d.zip`) |
| **挂载父页面** | [[[事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马]] |

## 2. 实样深度逆向摘要

2026-12-05 实时捕获的 226 KB 年末紧急采购单诱饵 **`DEC URGENT LPO.js`**（`AgentTesla`）。与本波 `AsyncRAT` 假 Chromium BSD 头（`6af36c2e`）形成跨家族对照：样本顶部伪造了商业游戏引擎 **Unity 6** 的序列化源码头 **`// unity scene serialization // copyright (c) unity technologies // v6000.0.725 // Type registration // Import routine // Datamodel helper`**，以极度自然的英文辅助函数 `trace167`/`loadFlip`/`pool556` 包裹 `AgentTesla` 凭据窃密解密流，专门绕过依赖“混淆感”和开源/商业版权白特征的分类器。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `226,040` 字节
- 商业引擎源码拟态铁证：`// unity scene serialization // copyright (c) unity technologies // v6000.0.725`，配合逼真的 `Datamodel helper` 注释与 226 KB 规范 JS 结构。

## 4. 真实诱导与攻击链还原

冒充 12 月紧急本地采购订单 `DEC URGENT LPO.js` 诱导外贸/财务双击 -> 绕过基于混淆度的静态模型 -> `wscript.exe` 执行 `pool556()` 解码部署 `AgentTesla` 窃取全机浏览器、邮件与 FTP 密码。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对商贸邮件附件 `.js` 伪造 `copyright (c) unity technologies` 却在 WSH 环境执行动态拼接解码静态定黑；`HSDR` 阻断 `wscript.exe` 注入内存窃取浏览器凭据。
