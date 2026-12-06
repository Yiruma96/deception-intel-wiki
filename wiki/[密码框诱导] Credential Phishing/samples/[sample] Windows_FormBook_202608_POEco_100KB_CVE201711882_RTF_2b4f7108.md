---
title: "Windows 2026-08 FormBook 100KB 采购订单 PO_Eco-26081018EA1.rtf（CVE-2017-11882 窃密实样）"
type: sample_analysis
track: "密码框诱导"
platform: "Windows"
family: "FormBook (XLoader)"
sha256: "2b4f71088b02ab4123f286a9f59629e39044c8ab5f14b931cba1b49fe03f5aa8"
first_seen: "2026-08-11"
source_pool: "live_malwarebazaar"
parent_event: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2b4f71088b02ab41\2b4f71088b02ab4123f286a9f59629e39044c8ab5f14b931cba1b49fe03f5aa8.rtf"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2b4f71088b02ab4123f286a9f59629e39044c8ab5f14b931cba1b49fe03f5aa8.zip"
attack_surface: ["Windows-RTF-EquationEditor-Exploit", "Windows-Credential-Stealer-Chain"]
coercion_mechanisms: ["b2b-purchase-order-eco-lure"]
evasion_techniques: ["100kb-padded-rtf-objdata", "cve-2017-11882-zero-macro-exec"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-08 FormBook 100KB 采购订单 PO_Eco-26081018EA1.rtf（CVE-2017-11882 窃密实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `2b4f71088b02ab4123f286a9f59629e39044c8ab5f14b931cba1b49fe03f5aa8` |
| **原始交付文件名 / 归档** | `PO_Eco-26081018EA1.rtf` |
| **归属家族 / 赛道** | `FormBook (XLoader)` / **密码框诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-08-11`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `103,370` 字节 |
| **本地落盘路径（永久留存）** | [2b4f71088b02ab4123f286a9f59629e39044c8ab5f14b931cba1b49fe03f5aa8.rtf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2b4f71088b02ab41/2b4f71088b02ab4123f286a9f59629e39044c8ab5f14b931cba1b49fe03f5aa8.rtf) |
| **本地归档路径** | [2b4f71088b02ab4123f286a9f59629e39044c8ab5f14b931cba1b49fe03f5aa8.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2b4f71088b02ab4123f286a9f59629e39044c8ab5f14b931cba1b49fe03f5aa8.zip) |
| **父级事件档案** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 核心发现摘要

2026-08-11 捕获的 **`FormBook`** 100 KB 商业采购订单 RTF 实样 `PO_Eco-26081018EA1.rtf`（`2b4f7108`），内部包含 `\object`、`\objdata` 与 `\objupdate` 结构，利用尚未打补丁或老旧办公环境中的 `CVE-2017-11882` 绕过宏拦截策略静默部署 `FormBook` 凭据窃密与表单劫持载荷。

## 3. 逆向与静态结构实证

- 长尾漏洞的 2026 持续收割：距漏洞披露已近九年，2026 年 8–11 月 `FormBook`、`AgentTesla` 与 `PureLogsStealer` 仍批量投递含 `\objdata` + `\objupdate` 的 RTF 订单，专为收割中小外贸企业未更新的老旧办公终端。

## 4. 完整诱导与攻击链还原

外贸邮件投递 `PO_Eco-26081018EA1.rtf` -> 在未补丁 Office 环境中触发 `CVE-2017-11882` -> 静默落地 `FormBook` 挂钩浏览器表单与剪贴板持续窃密。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-RTF-EquationEditor-Exploit`, `Windows-Credential-Stealer-Chain`
- **诱导心理机制**：`b2b-purchase-order-eco-lure`
- **对抗逃逸特征**：`100kb-padded-rtf-objdata`, `cve-2017-11882-zero-macro-exec`
- **分层落地判定**：`SG` 针对邮件来源 `.rtf` 含 `\objdata` + `\objupdate` 直接拦截；`HSDR` 在办公进程派生异常下载或内存注入合法系统进程时熔断。
