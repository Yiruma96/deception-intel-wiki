---
title: "[事件] StrelaStealer 欧洲本地化假发票ZIP与WebDAV无文件邮箱凭据窃密木马"
category: "密码框诱导"
hop: "Hop 31B"
active_period: "2022-11 – 2025"
region: "欧盟（德、西及中西南欧）与美国 100+ 组织"
target_os: "Windows"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 31B"
---

# [事件] StrelaStealer 欧洲本地化假发票ZIP与WebDAV无文件邮箱凭据窃密木马

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2022-11 – 2025 ｜ **主要波及地区**：欧盟（德、西及中西南欧）与美国 100+ 组织 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：StrelaStealer 邮箱凭据窃密团伙

## 一、事件核心摘要

Unit 42 与 Cyble 披露专注企业邮箱凭据的 DLL 窃密木马 StrelaStealer：借 `Factura`/`Rechnung` 本地化假发票邮件附 ZIP 内混淆 JScript，2024 年底演进为 PowerShell 直接从远程 WebDAV 调用 `rundll32.exe` 无文件执行，定向解密 Thunderbird 与 Outlook 邮箱账密供后续 BEC。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 本地化发票邮件投递 ZIP：向欧美高科技与企业员工发送德/西/英语假发票邮件附 ZIP 压缩包。
- 2. 混淆 JS / WebDAV 无文件加载：借 `certutil` 解码或 PowerShell 直连远程 WebDAV 以 `rundll32` 加载 DLL 并弹假报错麻痹用户。
- 3. 超长算术混淆与定向解密：用极长控制流混淆拖垮沙箱，专攻解密 Thunderbird（`logins.json`/`key4.db`）与 Outlook 凭据。
- 4. 自定义 XOR 外传服务 BEC：将窃得企业邮箱账密加密发往 C2（`server.php`）用于商业邮件入侵。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- DLL SHA-256：`0d2d0588a3a7cff3e69206be3d75401de6c69bcff30aa1db59d34ce58d5f799a`；ZIP SHA-256：`3189efaf2330177d2817cfb69a8bfa3b846c24ec534aa3e6b66c8a28f3b18d4b`；C2：`193.109.85.231`。

## 四、一手权威报告逐字原话

> Recently, our researchers have identified a wave of large-scale StrelaStealer campaigns impacting over 100 organizations across the EU and U.S.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截 `rundll32.exe` 直接加载远程 WebDAV UNC 路径 DLL 及非邮件客户端读取 Thunderbird `logins.json`/`key4.db`。

## 六、一手权威信源

- [Large-Scale StrelaStealer Campaign in Early 2024 - Unit 42](https://unit42.paloaltonetworks.com/strelastealer-campaign/)
- [StrelaStealer Targets Europe Stealthily Via WebDAV - Cyble](https://cyble.com/blog/strela-stealer-targets-europe-stealthily-via-webdav/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Web_202507_StrelaStealer_Compact479B_XMLCommentSalted_ForeignObject_SVG_c10f0da2|Web 2025-07 StrelaStealer 极简 479 字节随机 XML 注释加盐 SVG 走私（CDHF205 03(IN) Rg LT.svg 外链加载 zebloexpress[.]com/?u=script 实样）]]（`2025-07-17` | `Web` | `c10f0da2547c`）
- [[samples/[sample] Web_202507_StrelaStealer_SVGForeignObject_ExternalScript_DownloadSet_25f589f3|Web 2025-07 StrelaStealer 矢量图走私 VRE581245_2.svg（SVG <foreignObject> 嵌套 XHTML + 远程加载 zhaolearning[.]com/?u=script + downloadSet() 实样）]]（`2025-07-03` | `Web` | `25f589f33d49`）
- [[samples/[sample] Windows_202605_StrelaStealer_EnglishDictGotoObf_20KB_BAT_e9e82d14|Windows 2026-05 StrelaStealer 同日异构英文词典 goto 混淆批处理 29528552611183566.bat（20 KB 伪散文跳转抗检测实样）]]（`e9e82d14538b` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202605_StrelaStealer_SingleCharSetAssembly_BAT_ed6b2cd3|Windows 2026-05 StrelaStealer 单字符变量拼装批处理 27080313862625729912.bat（零明文命令反射调 DLL 导出窃取邮箱凭据实样）]]（`ed6b2cd3afe9` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202611_StrelaStealer_ArrayCodepoint_ThisConcat_JS_fe0ad06e|Windows 2026-11 StrelaStealer 邮箱凭据窃密 JS（整数码点数组 + this 动态拼装 eval 混淆实样）]]（`fe0ad06eb394` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_RustyStealer_ReleaseSheet_URL_RawIP80_EdgePDFIcon_202606_a49e4491|Windows 2026-06 RustyStealer 假提单 ReleaseSheet.pdf.url（@80 裸 IP WebDAV + msedge IconIndex=11 实样）]]（`a49e44914ab0`，`Windows`，永久落盘验证）
- [[samples/[sample] Web_SVG_StrelaStealer_GermanInvoice_456B_ForeignObject_202507_3ded706c|Web 2025-07 StrelaStealer 德语假发票 456 字节极简 SVG 加载器（Rechnung / 多态盐注释 + yusefs[.]com 实样）]]（`3ded706cb566`，`Web`，永久落盘验证）
- [[samples/[sample] Web_SVG_FacturaDeCobro_Nested_SVG_DOM_Swap_202601_60bd033d|Web 2026-01 FACTURA DE COBRO.svg（SVG 嵌套 SVG Base64 动态 DOM 替换 + 实体混淆跳转实样）]]（`60bd033d7e73`，`Web`，永久落盘验证）
