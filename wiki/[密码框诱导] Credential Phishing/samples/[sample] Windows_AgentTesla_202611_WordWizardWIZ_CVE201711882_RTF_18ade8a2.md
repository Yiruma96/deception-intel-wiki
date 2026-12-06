---
title: "Windows 2026-11 AgentTesla 罕见 .wiz Word 向导扩展名伪装 RTF（Purchaseorder260114318.wiz / CVE-2017-11882 实样）"
type: sample_analysis
track: "密码框诱导"
platform: "Windows"
family: "AgentTesla (RTF-WIZ)"
sha256: "18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3"
first_seen: "2026-11-18"
source_pool: "live_malwarebazaar"
parent_event: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\18ade8a2c1c7e152\18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3.rtf"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3.zip"
attack_surface: ["Windows-RTF-EquationEditor-Exploit", "Windows-Rare-Office-Extension-WIZ"]
coercion_mechanisms: ["b2b-purchase-order-lure", "rare-wiz-word-association-bypass"]
evasion_techniques: ["rare-wiz-word-wizard-extension-spoof", "rtf-objautlink-objupdate-cve201711882", "11kb-minimal-exploit-rtf"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-11 AgentTesla 罕见 .wiz Word 向导扩展名伪装 RTF（Purchaseorder260114318.wiz / CVE-2017-11882 实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3` |
| **原始交付文件名 / 归档** | `Purchaseorder260114318.wiz` |
| **归属家族 / 赛道** | `AgentTesla (RTF-WIZ)` / **密码框诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-11-18`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `11,406` 字节 |
| **本地落盘路径（永久留存）** | [18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3.rtf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/18ade8a2c1c7e152/18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3.rtf) |
| **本地归档路径** | [18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3.zip) |
| **父级事件档案** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 核心发现摘要

2026-11-18 实时捕获的 **`AgentTesla`** 罕见扩展名规避实样 **`Purchaseorder260114318.wiz`**（11.4 KB，全库首例 **`.wiz` Word 向导扩展名**伪装 RTF！）。尽管邮件安全网关普遍对 `.rtf`/`.doc` 施加严格过滤，Windows 默认仍将冷门后缀 `.wiz` 关联给 Microsoft Word 直接打开；该文件底层实为标准 RTF（`{\rt`），内嵌 `\object`、`\objdata`、`\objautlink` 与 `\objupdate` 触发 `CVE-2017-11882` 公式编辑器零点击执行链，直接落地 `AgentTesla` 窃取企业邮箱与浏览器保存密码。

## 3. 逆向与静态结构实证

- 冷门 `.wiz` 后缀绕过网关黑名单：使用 Microsoft Word 历史向导后缀 `.wiz` 避开 `.rtf`/`.doc`/`.docm` 附件拦截策略，而 Word 仍按文件魔数无感解析为 RTF。
- OLE 自动链接更新触发：`\object` + `\objdata` + `\objautlink` + `\objupdate` 组合利用公式编辑器漏洞跳过宏禁用横幅。

## 4. 完整诱导与攻击链还原

采购单邮件附带 `Purchaseorder260114318.wiz` -> 穿透常规后缀黑名单 -> 双击由 Microsoft Word 打开解析底层 RTF 触发 `CVE-2017-11882` -> 静默拉取运行 `AgentTesla` 窃取全机凭据。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-RTF-EquationEditor-Exploit`, `Windows-Rare-Office-Extension-WIZ`
- **诱导心理机制**：`b2b-purchase-order-lure`, `rare-wiz-word-association-bypass`
- **对抗逃逸特征**：`rare-wiz-word-wizard-extension-spoof`, `rtf-objautlink-objupdate-cve201711882`, `11kb-minimal-exploit-rtf`
- **分层落地判定**：`SG` 针对任何冷门 Office 关联后缀（`.wiz`/`.wbk`/`.rtf`）按真实魔数 `{\rt` 解析并直接拦截内含 `\objdata` + `\objautlink`/`\objupdate` 的漏洞文档；`HSDR` 阻断 `EQNEDT32.EXE` / `WINWORD.EXE` 异常发起外联下载与凭据库读取。
