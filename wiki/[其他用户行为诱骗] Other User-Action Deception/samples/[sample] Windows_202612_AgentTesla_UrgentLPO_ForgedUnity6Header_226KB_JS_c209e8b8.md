---
title: "Windows 2026-12 AgentTesla 紧急采购单 DEC URGENT LPO.js（伪造 Unity 6 商业引擎版权头 v6000.0.725 反检测实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "AgentTesla-ForgedUnity-JS"
sha256: c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d
first_seen: "2026-12-05"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c209e8b877de11e5\\c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSH-JScript-Dropper", "Masquerading-As-Unity-Engine"]
coercion_mechanisms: ["urgent-purchase-order-lure"]
evasion_techniques: ["forged-unity-engine-copyright-header", "benign-datamodel-helper-camouflage"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为明文 JScript 且含可解析的伪造引擎版权头与函数结构，非不透明加密二进制，保留 SG 以提取伪装头特征与 WSH 行为调用链。
- **落盘二进制精确校验**：`SHA-256 = c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c209e8b877de11e5/c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d.js)

**实证复核摘要**：该样本为 226,040 字节的明文 JScript 投递器，头部完整伪造 Unity 6 商业引擎版权头（v6000.0.725）与 scene serialization 注释，正文以无实质行为的 datamodel 辅助函数稀释真实逻辑。ground_truth 摘录未见明文 C2、未见密码框 UI，`urls` 为空且 `has_pwd_input` 为 false，「密码框诱导」归类与字节事实不符，应下修至静默窃密投递子赛道。紧急采购单诱饵与 AgentTesla 家族归属仅见于原 MD 元数据，需在完整解码后复核；当前静态边界止于元数据与行为轮廓。

**本地磁盘实测证据锚点**：
- 本地实样存在：`c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d.js`，226,040 字节，magic 为 `// unity`，开头完整伪造 `// unity scene serialization // copyright (c) unity technologies // v6000[.]0[.]725`。
- text_head 中 `trace167`/`loadFlip`/`trace471` 等函数为无实质行为的 datamodel 辅助代码，用于伪装成 Unity 序列化逻辑，`urls` 数组为空、`has_pwd_input` 为 false。
- text_tail 以 `(function () { pool556(); })();` 自执行收尾，可见片段中既无明文 C2，也无假密码框或网页登录框控件。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 标题所称「DEC URGENT LPO」紧急采购单诱饵在 ground_truth 头尾摘录中无任何对应字符串（头部全为伪造 Unity 6 版权头与 scene serialization 注释，尾部为自执行混淆函数），该诱饵仅存在于语料文件名元数据，无法字节验证。
- MD 将 attack_surface 标为凭据窃取（Windows-WSH-JScript-Stealer），但可见字节仅含无实质行为的 datamodel 辅助函数，`urls` 为空、未见窃密 API 或 C2 明文，行为断言超出可见证据。
- 目录分类「密码框诱导」与 `has_pwd_input` 为 false、且无任何 UI 弹窗代码的事实相矛盾。
<!-- CLAUDE_AUDIT_END -->
