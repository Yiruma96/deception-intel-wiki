---
title: "Windows 2026-11 AgentTesla 罕见 .wiz Word 向导扩展名伪装 RTF（Purchaseorder260114318.wiz / CVE-2017-11882 实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "AgentTesla (RTF-WIZ)"
sha256: 18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3
first_seen: "2026-11-18"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\18ade8a2c1c7e152\\18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3.rtf"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3.zip"
attack_surface: ["Windows-RTF-Obfuscated-Document", "Embedded-High-Entropy-Payload"]
coercion_mechanisms: ["no-verified-lure-text"]
evasion_techniques: ["rtf-control-word-obfuscation", "embedded-hex-data-blob"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — RTF 正文仅由异常控制字与高熵数据块构成，无明文 URL、命令或诱饵文本，SG 无可用语义/字符串特征，故剔除静态层。
- **落盘二进制精确校验**：`SHA-256 = 18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/18ade8a2c1c7e152/18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3.rtf)

**实证复核摘要**：本地 11,406 字节 RTF 仅由异常控制字 {\*\21…}、超大参数控制字 \89347606420 及尾部十六进制数据块构成，无可读诱饵文案、无 URL、无密码输入框。原 MD 核心论点 CVE-2017-11882 所需的 objautlink/objupdate/Equation Native/objclass 等特征在本地字节中均未出现，.wiz 扩展名伪装与 AgentTesla 归因亦无法复核。静态可解性因此仅停留在文档结构与行为边界，嵌入数据是否可解码、真实利用方式为何，均无法从现有 ground_truth 实证。

**本地磁盘实测证据锚点**：
- 本地 11,406 字节 RTF，文件头 7b5c727466310d0d（{\rtf1），无宏、无 OOXML 结构
- 正文由 {\*\21…} 与 \89347606420 等异常控制字承载的随机串及尾部十六进制数据块构成，无可读诱饵文本
- 实测 urls 为空、has_pwd_input 为 false，未检出 objautlink/objupdate/Equation Native 等 CVE-2017-11882 特征

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 核心论点 CVE-2017-11882 所需的 objautlink/objupdate/Equation Native/objclass 等特征在本地 11,406 字节中均未出现，实测仅有异常控制字与随机数据块
- 原 MD 声称 .wiz 扩展名伪装（Purchaseorder260114318.wiz），本地取证文件名恒为 SHA-256.rtf，扩展名伪装无法从字节复核
- 原 MD 归因 AgentTesla 家族并称具备下拉/外联行为，但 ground_truth 中 urls 为空且无可读正文，家族归属与外联均无本地证据
- MD 将 page-tagger 列为可解层，但样本为本地 RTF 文档、无网页 UI 文本打标对象，该层适用性不成立
<!-- CLAUDE_AUDIT_END -->
