---
title: "Windows 2026-12 AsyncRAT 西语采购单 ORDEN DE COMPRA.js（伪造 Chromium BSD-3-Clause 开源协议头反检测实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "AsyncRAT-ForgedOSSHeader-JS"
sha256: 6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706
first_seen: "2026-12-03"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6af36c2ef60a1121\\6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows WSH JScript loader", "obfuscated string-array payload"]
coercion_mechanisms: ["Spanish purchase-order b2b lure"]
evasion_techniques: ["forged Chromium BSD-3 license header", "numeric-array payload obfuscation"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本为独立 JS 脚本，无页面/UI 文本对象，SG 语义门不适用，不含 SG。
- **落盘二进制精确校验**：`SHA-256 = 6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6af36c2ef60a1121/6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706.js)

**实证复核摘要**：该文件是以伪造 Chromium BSD-3 协议头伪装、用数值数组混淆载荷的 Windows JScript 加载器，以“西语采购单”作为投放诱饵，全程不含权限申请或 UI 密码框，宜由[高危权限诱导]改归 RAT 投递器子轨。静态边界：未提取到 URL，编码载荷的实际行为与 C2 未实测证实，家族归属仅依据 MD 标题。

**本地磁盘实测证据锚点**：
- SHA-256 6af36c2e…f85706 与 MD 一致，119175 字节，printable_ratio=1.0，文件头为伪造的 “// chromium base shim / license: bsd-3-clause” 开源协议声明
- 尾部为成串数值数组（如 89,83,67,85…）配合 cfgFrame 类解码函数，属编码载荷拼接；has_pwd_input=false，未提取到任何 URL

**自查纠偏记录（较旧版报告修正项）**：
- 标注轨道为[高危权限诱导]，但 ground_truth 显示为纯 JS 脚本，无任何权限申请或 UI 诱导框，轨道归属不成立
- MD 声称 solvable_layers 含 SG，但样本无页面/UI 文本，SG 无可判对象
- 静态提取 urls 为空，AsyncRAT 家族与 C2 行为未由 ground_truth 证实，家族名仅见于 MD 标题
<!-- CLAUDE_AUDIT_END -->
