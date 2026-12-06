---
title: "Windows 2026-12 AsyncRAT 西语采购单 ORDEN DE COMPRA.js（伪造 Chromium BSD-3-Clause 开源协议头反检测实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "AsyncRAT-ForgedOSSHeader-JS"
sha256: "6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706"
first_seen: "2026-12-03"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6af36c2ef60a1121\6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706.js"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-WSH-JScript-RAT-Loader", "AI-Benign-OSS-Header-Camouflage"]
coercion_mechanisms: ["spanish-purchase-order-b2b-pretext"]
evasion_techniques: ["forged-chromium-bsd3-open-source-license-header", "clean-notification-handler-code-camouflage"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-12 AsyncRAT 西语采购单 ORDEN DE COMPRA.js（伪造 Chromium BSD-3-Clause 开源协议头反检测实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706` |
| **归档 SHA-256（MalwareBazaar）** | `6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706` |
| **原始文件名 / 类型** | `ORDEN DE COMPRA.js` / `js`（`119,175` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `AsyncRAT-ForgedOSSHeader-JS` |
| **首次捕获日期 / 情报标签** | `2026-12-03` / `AsyncRAT, js` |
| **本地解包实样路径** | [6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6af36c2ef60a1121/6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6af36c2ef60a1121\6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706.js`) |
| **本地原始加密归档路径** | [6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-12-03 实时捕获的西班牙语采购单诱饵 **`ORDEN DE COMPRA.js`**（`AsyncRAT`）。与本波同周捕获的 `AgentTesla` 假 **Unity 6** 场景头（`c209e8b8`）构成震撼的 **“伪造知名开源/商业引擎版权头”CaaS 双胞胎实证**：本样本顶部赫然伪造 **`// chromium base shim // license: bsd-3-clause // r7883 // Notification handler`** 企图借 Chromium 开源许可声明欺骗文本特征模型与初级分析员，暗中却在 WSH 环境下解码执行 `AsyncRAT`。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `119,175` 字节
- 跨家族“伪知名引擎头”商业混淆器实证：同周分别观测到伪 `Chromium BSD-3-Clause`（本例 `AsyncRAT`）与伪 `Unity Technologies v6000.0.725`（本波 `AgentTesla` `c209e8b8`），证实黑产正成批冒用顶级开源/商业源码许可头实施反分类对抗。

## 4. 真实诱导与攻击链还原

以西语“采购订单 `ORDEN DE COMPRA.js`”发送至财务/采购部门 -> 借 Chromium BSD-3 伪开源头绕过静态网关 -> `wscript.exe` 执行解码器植入 `AsyncRAT`。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对邮件附件/下载目录的 `.js` 声称 `chromium base shim` 却在 WSH 环境执行无浏览器 DOM 依赖的二进制载荷直接静态定黑；`HSDR` 阻断 `wscript.exe` 异常注入。
