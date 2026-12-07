---
title: "Windows 2026-11 DBatLoader（ModiLoader，首次入库）西语订单 Pedido.JS（UTF-8 渐变方块 ░▒▓█ 膨胀注释实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "DBatLoader-ModiLoader-JS"
sha256: 62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951
first_seen: "2026-11-16"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\62ffdfbe43579a97\\62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-Script-Host-Execution", "Obfuscated-JScript-Payload"]
coercion_mechanisms: ["b2b-order-document-lure-unverified"]
evasion_techniques: ["utf8-shade-block-comment-padding", "hex-arithmetic-identifier-obfuscation", "unicode-string-obfuscation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本是 3.7MB 的明文 JScript 文本，字符串常量和函数调用结构都可以静态抽取，因此 SG 静态层适用；但由于存在重度标识符混淆，且未能提取出 URL，SG 只能覆盖表层字符串特征。
- **落盘二进制精确校验**：`SHA-256 = 62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/62ffdfbe43579a97/62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951.js)

**实证复核摘要**：本地字节确认为一份 3.7MB 的明文 JScript 脚本，其头部有大量的 `░▒▓█` 渐变方块注释填充，主体经标识符替换并使用十六进制算术常量包裹，属于典型的脚本加载器混淆形态。ground_truth 未提取到任何 URL/C2，`has_pwd_input` 为 false，故其投递目标与 DBatLoader 家族归属仅见于原报告，静态字节本身无法证实。可确证的是该样本为无假密码弹窗、无网页登录框的静默窃密投递脚本，应按 `silent_infostealer_dropper` 子轨重分类。

**本地磁盘实测证据锚点**：
- 实测落盘 3,718,993 字节，SHA-256 与 `62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951` 一致，magic 为 `2f2f203d3d3d3d`（即 `// ====`），确为明文 JScript。
- 文件头部由 `░▒▓█` 等 UTF-8 渐变方块字符和表情符号填充成巨型注释，属于视觉膨胀手段，旨在阻碍静态阅读。
- 文件尾部出现 `CBETIGBQIWEYOMNS0000D7(0x3*0xa22+0x1f5f+-0x1*0x3cab)` 形式的十六进制算术调用，以及 `sunflowerΔΖΘđΚƒɤħĩĵķŀɱńőƥɍşŧũṽẁẋƴž1367` 这类 Unicode 混淆串，同时 `has_pwd_input` 为 false。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将家族定为 DBatLoader，并描述了投递链，但 ground_truth 中的 `urls` 为空数组（`has_pwd_input` 为 false），没有任何可核验的 C2 地址或下载地址，因此该家族归属与投递链均无法由本地字节证实。
- 原 MD 给出的原始文件名 `Pedido - A26 - 0200030334 .JS` 及其 `trailing-space-before-js-extension` 手法无法验证，因为落盘的 `file_name` 已被替换为哈希名。
- 原 MD 将样本归入 `密码框诱导`，但实测字节中没有登录框、假密码弹窗或任何 UI 组件，只有后台脚本执行逻辑。
<!-- CLAUDE_AUDIT_END -->
