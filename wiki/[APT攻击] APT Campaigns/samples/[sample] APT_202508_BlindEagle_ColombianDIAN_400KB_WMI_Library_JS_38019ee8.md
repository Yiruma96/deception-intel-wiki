---
title: "APT 2025-08 拉美 BlindEagle（APT-C-36）哥伦比亚税务局 DIAN 假电子发票 400 KB WMI 硬件诊断伪装 JS 实样"
type: sample-analysis
track: "APT攻击"
platform: "Windows"
family: "BlindEagle-DIAN-WMI-JS"
sha256: "38019ee88bba4b4ceb159643c5a2a2608b628ef673e7ab7516ef47f6f6230618"
first_seen: "2025-08-27"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\38019ee88bba4b4c\38019ee88bba4b4ceb159643c5a2a2608b628ef673e7ab7516ef47f6f6230618.js"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\38019ee88bba4b4ceb159643c5a2a2608b628ef673e7ab7516ef47f6f6230618.zip"
parent_page: "[APT] Machete伪装拉美军政机密电报自解压包前台展示真实公文植入间谍套件案.md"
attack_surface: ["Windows-WSH-JScript-APT-Dropper", "Windows-WMI-CIMv2-Masquerade"]
coercion_mechanisms: ["colombian-dian-tax-electronic-invoice-lure", "corporate-entity-omni-tours-spoofing"]
evasion_techniques: ["400kb-benign-wmi-hardware-library-camouflage", "swbemlocator-root-cimv2-embedding"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# APT 2025-08 拉美 BlindEagle（APT-C-36）哥伦比亚税务局 DIAN 假电子发票 400 KB WMI 硬件诊断伪装 JS 实样

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `38019ee88bba4b4ceb159643c5a2a2608b628ef673e7ab7516ef47f6f6230618` |
| **归档 SHA-256（MalwareBazaar）** | `38019ee88bba4b4ceb159643c5a2a2608b628ef673e7ab7516ef47f6f6230618` |
| **原始文件名 / 类型** | `VER FACTURA EQUIVALENTE A DOCUMENTO ELECTRNIC0 EMITIDA ANTE LA DIAN FE1540236 AB00 900085397 OMNI TOURS COLOMBIA SAS.js` / `js`（`400,078` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Windows` / `BlindEagle-DIAN-WMI-JS` |
| **首次捕获日期 / 情报标签** | `2025-08-27` / `BlindEagle, js, TAG-144` |
| **本地解包实样路径** | [38019ee88bba4b4ceb159643c5a2a2608b628ef673e7ab7516ef47f6f6230618.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/38019ee88bba4b4c/38019ee88bba4b4ceb159643c5a2a2608b628ef673e7ab7516ef47f6f6230618.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\38019ee88bba4b4c\38019ee88bba4b4ceb159643c5a2a2608b628ef673e7ab7516ef47f6f6230618.js`) |
| **本地原始加密归档路径** | [38019ee88bba4b4ceb159643c5a2a2608b628ef673e7ab7516ef47f6f6230618.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/38019ee88bba4b4ceb159643c5a2a2608b628ef673e7ab7516ef47f6f6230618.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\38019ee88bba4b4ceb159643c5a2a2608b628ef673e7ab7516ef47f6f6230618.zip`) |
| **挂载父页面** | [[[APT] Machete伪装拉美军政机密电报自解压包前台展示真实公文植入间谍套件案]] |

## 2. 实样深度逆向摘要

2025-08-27 实时捕获的拉美定向威胁组织 **`BlindEagle`（APT-C-36）** 针对哥伦比亚企业的精准税务电子发票诱饵 **`VER FACTURA EQUIVALENTE A DOCUMENTO ELECTRNIC0 EMITIDA ANTE LA DIAN FE1540236 AB00 900085397 OMNI TOURS COLOMBIA SAS.js`**（400,078 字节，冒充哥伦比亚国家税务海关总署 DIAN 及当地旅游企业税号 `900085397`）。其最独特的逃逸设计在于**将真正恶意逻辑埋藏在一整套长达 400 KB 的合法风格 `WbemScripting.SWbemLocator`（`root\cimv2`）WMI 硬件资产采集库中**（枚举 `Controller1394`、`Fan`、`HeatPipe`、`TemperatureProbe` 等大量企业 IT 运维类），极大干扰静态分类器与沙箱分析。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `400,078` 字节
- 高仿真当地税号定向鱼叉：文件名完整构造哥伦比亚 DIAN 电子发票编号与真实风格企业税号 `900085397 OMNI TOURS COLOMBIA SAS`，并故意用数字 `0` 替换字母 `O`（`ELECTRNIC0`）。
- 400 KB 合法 WMI 库寄生伪装：以 `new ActiveXObject("WbemScripting.SWbemLocator").ConnectServer('.', 'root\\cimv2')` 开头包裹数百个 CIMv2 硬件属性表，用于环境反沙箱探针兼做代码稀释壳。

## 4. 真实诱导与攻击链还原

冒充哥伦比亚税务局 DIAN 发送带企业税号的假电子发票 `.js` -> 绕过面向短脚本与高熵混淆的静态检测 -> `wscript.exe` 执行 WMI 硬件探针识别沙箱并释放二阶段远控（AsyncRAT/Remcos/NjRAT）窃取企业网银凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对“税务发票命名 `.js` 却封装巨型 `WbemScripting.SWbemLocator` 硬件探针库”的极端语义错位静态判黑；`HSDR` 阻断 `wscript.exe` 执行后续内存加载或外联。
