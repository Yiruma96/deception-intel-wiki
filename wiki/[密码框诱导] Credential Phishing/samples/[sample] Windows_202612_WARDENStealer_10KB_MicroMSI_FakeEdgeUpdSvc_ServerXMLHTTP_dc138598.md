---
title: "Windows 2026-12 WARDENStealer 10.7 KB 极简微型 MSI（伪装 Microsoft Systems Inc EdgeUpdSvc + 内联 VBS 上报实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "WARDENStealer-MicroMSI"
sha256: "dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954"
first_seen: "2026-12-03"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\dc138598ffaeb3cb\dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954.msi"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954.zip"
parent_page: "[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案.md"
attack_surface: ["Windows-MSI-InlineVBScript-CustomAction", "Windows-Edge-Update-Impersonation"]
coercion_mechanisms: ["fake-microsoft-edge-update-service-msi-disguise"]
evasion_techniques: ["compact-10kb-micro-msi-dropper", "inline-msxml2-serverxmlhttp-postback-tracker", "mixed-case-vbscript-customaction"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-12 WARDENStealer 10.7 KB 极简微型 MSI（伪装 Microsoft Systems Inc EdgeUpdSvc + 内联 VBS 上报实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954` |
| **归档 SHA-256（MalwareBazaar）** | `dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954` |
| **原始文件名 / 类型** | `dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954.msi` / `msi`（`10,752` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `WARDENStealer-MicroMSI` |
| **首次捕获日期 / 情报标签** | `2026-12-03` / `msi, WARDENStealer` |
| **本地解包实样路径** | [dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/dc138598ffaeb3cb/dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\dc138598ffaeb3cb\dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954.msi`) |
| **本地原始加密归档路径** | [dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954.zip`) |
| **挂载父页面** | [[[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案]] |

## 2. 实样深度逆向摘要

2026-12-03 实时捕获的仅 **10,752 字节（10.7 KB）** 的极简微型武器化 MSI（`WARDENStealer`，`dc138598`）。不同于传统数 MB 级臃肿安装包，本样本将自己伪装成微软浏览器更新服务 **`Manufacturer=Microsoft Systems Inc`**、**`ProductName=EdgeUpdSvc`**（版本 `1.0.1`），直接把混淆大小写的 VBScript 嵌入 MSI `CustomAction` 执行 **`SEt y=crEaTEobjEct("MSXML2.ServerXMLHTTP")`**，向广告联盟式归因回传接口 `/postback?cid=...&subid=...` 及 **`hxxps://lifeofarebel[.]com/report`** 上报感染指标并拉取 `WARDENStealer` 窃密载荷！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`msi` / `10,752` 字节
- 10 KB 微型假微软服务 MSI + 联盟回传接口：`Manufacturer = Microsoft Systems Inc`、`ProductName = EdgeUpdSvc`、内嵌 `MSXML2.ServerXMLHTTP` 调用 `/postback?cid=&subid=` 与 `lifeofarebel[.]com/report`。
- 证明“流量买量联盟（Affiliate Traffic）”直接驱动窃密器 MSI 分发（含 `cid`/`subid` 计费参数）。

## 4. 真实诱导与攻击链还原

由恶意广告/假浏览器更新页诱导下载仅 10.7 KB 的假 `EdgeUpdSvc` MSI -> 双击触发内联 VBScript 上报渠道归因 `postback` 并下载运行 `WARDENStealer` 窃取浏览器与加密钱包凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对无微软官方签名却声称 `Microsoft Systems Inc / EdgeUpdSvc` 且内联 `MSXML2.ServerXMLHTTP` 的微型 MSI 100% 静态判黑；`HSDR` 阻断 `msiexec.exe` 发起未知域 HTTP 载荷拉取。
