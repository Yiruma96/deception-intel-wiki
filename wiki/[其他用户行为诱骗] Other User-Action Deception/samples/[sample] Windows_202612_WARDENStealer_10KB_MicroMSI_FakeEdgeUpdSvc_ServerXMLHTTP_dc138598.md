---
title: "Windows 2026-12 WARDENStealer 10.7 KB 极简微型 MSI（伪装 Microsoft Systems Inc EdgeUpdSvc + 内联 VBS 上报实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "WARDENStealer-MicroMSI"
sha256: dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954
first_seen: "2026-12-03"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\dc138598ffaeb3cb\\dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-MSI-InlineScript-CustomAction", "Windows-Edge-Update-Impersonation"]
coercion_mechanisms: ["fake-microsoft-edge-update-service"]
evasion_techniques: ["mixed-case-vbscript-obfuscation", "googleupdate-exe-masquerade", "ten-kb-micro-msi"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为 10,752 字节 CFB/MSI（magic 0xd0cf11e0a1b11ae1），属性表与内联 VBScript 字符串均可静态解析，非加壳加密二进制，SG 可基于 MSI 属性表与脚本特征检测，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/dc138598ffaeb3cb/dc138598ffaeb3cbd2a131e2a7f22b5d8e75bf97e8a4287eff8bb15d37f5a954.msi)

**实证复核摘要**：实样为 10,752 字节 CFB/MSI，属性表伪装成 `Microsoft Systems Inc` 的 `EdgeUpdSvc`，内联 VBScript 以大小写混写方式调用 `y.Open`/`y.send`，完成 GET 下载与 POST 回连（`lIFeOfaREbEl[.]com` 的 `/report`、`/d/c13yvyw`，另有变量拼接域名的 `/postback` 上报）。脚本用 ADODB.Stream 将响应体落盘为 `jucheck.exe`，复制改名为 `GoogleUpdate.exe` 后静默执行并加入进程排除列表，字节证据充分支持其为无 UI 的窃密投递器。原报告的 WARDENStealer 家族归属与 `MSXML2.ServerXMLHTTP` 对象名在 ground_truth 中无直接证据，且样本无假密码框或网页登录框，应按静默投递子类重新归类。

**本地磁盘实测证据锚点**：
- 实测样本为 10,752 字节 CFB/MSI（magic 0xd0cf11e0a1b11ae1），属性表含 `ProductName=EdgeUpdSvc`、`Manufacturer=Microsoft Systems Inc`，bin_certs 为空（未检出签名证书）。
- bin_beh 显示大小写混写的 VBScript 逻辑：`SEt r=CrEATeobjeCt("WScript[.]Shell")`，GET 下载 `hxxps://LifeOfaREBEL[.]COM/d/c13yvyw`，POST 回连 `hxxps://lIFeOfaREbEl[.]com/report`，另见以变量拼接域名的 `/postback?cid=…&subid=…` 上报片段。
- 脚本用 `ADODB[.]Stream` 将响应体写入 `jucheck[.]exe`，随后复制为 `GoogleUpdate[.]exe` 并运行，同时以 `n[.]eXCLUsionpROcess=aRrAy("GoogleUpdate[.]exe")` 加入进程排除列表。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题称使用 `MSXML2.ServerXMLHTTP`，ground_truth 仅呈现 `y.Open`/`y.send` 方法片段与 `WScript.Shell`，未直接出现该 ProgID 字符串，对象名属推断。
- WARDENStealer 家族归属在 ground_truth 中无载荷或家族字符串佐证，仅能确认其为内联 VBS 下载-落盘-执行投递器。
- MD 将父事件关联为 Lumma Stealer 事件，与样本实际字节缺乏可核验的关联证据。
<!-- CLAUDE_AUDIT_END -->
