---
title: "Windows 2026-11 PureLogsStealer 招投标询价单 1.62 MB JS Tender Items List – RFQ_HD-2026-59554.js（2.1 万行合成工程词表变量膨胀实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "PureLogsStealer-SyntheticJS"
sha256: "c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299"
first_seen: "2026-11-26"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c7fcca617e6c4f5f\c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299.js"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299.zip"
parent_page: "[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案.md"
attack_surface: ["Windows-WSH-JScript-Stealer", "AI-Benign-Code-Padding"]
coercion_mechanisms: ["b2b-tender-items-list-rfq-2026-pretext"]
evasion_techniques: ["162mb-21k-synthetic-dev-jargon-var-bloat", "low-entropy-english-programming-chaff"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-11 PureLogsStealer 招投标询价单 1.62 MB JS Tender Items List – RFQ_HD-2026-59554.js（2.1 万行合成工程词表变量膨胀实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299` |
| **归档 SHA-256（MalwareBazaar）** | `c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299` |
| **原始文件名 / 类型** | `Tender Items List – RFQ_HD-2026-59554.js` / `js`（`1,619,571` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `PureLogsStealer-SyntheticJS` |
| **首次捕获日期 / 情报标签** | `2026-11-26` / `js, PureLogsStealer` |
| **本地解包实样路径** | [c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c7fcca617e6c4f5f/c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c7fcca617e6c4f5f\c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299.js`) |
| **本地原始加密归档路径** | [c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299.zip`) |
| **挂载父页面** | [[[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案]] |

## 2. 实样深度逆向摘要

2026-11-26 实时捕获的 1.62 MB 招投标清单诱饵 **`Tender Items List – RFQ_HD-2026-59554.js`**（`PureLogsStealer`）。样本使用自动化代码生成器连续铺设超过 **21,112 个无副作用英文研发术语死变量与注释**（从 `var g2 = "commit patch byte 309"` 一路递增至 `var g21112 = "bin limit space base 222"` 与 `// host result chain space error system`），以极低熵、高“编程感”的良性词表淹没藏匿其中的 `PureLogsStealer` 解密执行段。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `1,619,571` 字节
- **文件头魔数**：`0x2f2f2064`
- 超过 2.1 万个合成死变量铁证：首行 `var g2` 至尾行 `var g21112`（1,619,571 字节），与第 44 波 `AsyncRAT` `KLINES` 共享高度相似的低熵研发词表生成器特征。

## 4. 真实诱导与攻击链还原

以高逼真年度招标物料清单 `.js` 发送至企业商务/招采岗位 -> 绕过面向高熵乱码的静态检测 -> `wscript.exe` 跳过 2.1 万行死变量释放 `PureLogsStealer` 盗取全部浏览器与邮箱密码。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 对 `.js` 做死变量剪枝（剔除从未被引用的 `var gN = "..."` 与注释）后瞬间暴露核心载荷；`HSDR` 阻断 `wscript.exe` 读取浏览器凭据库或注入远程进程。
