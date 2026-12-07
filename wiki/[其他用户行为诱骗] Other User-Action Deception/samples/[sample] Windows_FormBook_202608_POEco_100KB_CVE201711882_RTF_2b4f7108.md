---
title: "Windows 2026-08 FormBook 100KB 采购订单 PO_Eco-26081018EA1.rtf（CVE-2017-11882 窃密实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "FormBook (XLoader)"
sha256: 2b4f71088b02ab4123f286a9f59629e39044c8ab5f14b931cba1b49fe03f5aa8
first_seen: "2026-08-11"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2b4f71088b02ab41\\2b4f71088b02ab4123f286a9f59629e39044c8ab5f14b931cba1b49fe03f5aa8.rtf"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2b4f71088b02ab4123f286a9f59629e39044c8ab5f14b931cba1b49fe03f5aa8.zip"
attack_surface: ["Windows-RTF-OLE-equation-exploit", "credential-stealer-delivery"]
coercion_mechanisms: ["fake-B2B-purchase-order-document"]
evasion_techniques: ["100KB-padded-RTF-encoded-blob", "zero-macro-OLE-object-execution"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: office_macro_or_template
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — RTF 头部仅见 `\rt` 与编码混淆的二进制块，未解出 `\objdata`/`\objupdate` 明文结构或可读 shellcode，真实利用载荷处于混淆编码内，SG 静态层无法据实判定，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 2b4f71088b02ab4123f286a9f59629e39044c8ab5f14b931cba1b49fe03f5aa8` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2b4f71088b02ab41/2b4f71088b02ab4123f286a9f59629e39044c8ab5f14b931cba1b49fe03f5aa8.rtf)

**实证复核摘要**：该样本为 103,370 字节畸形化 RTF 文档，头部存在异常的双回车与控制字拼接，主体是高熵混淆字符块，符合内嵌 OLE 利用载荷的零宏执行形态。但本地字节层未能解出原报告所称的 `\objdata`/`\objupdate` 控制字、Equation.3 对象标识或任何可读 URL，故 CVE-2017-11882 具体利用链与 FormBook 家族归属均应视为待验证推断而非实测结论。其诱骗面为伪造 B2B 采购订单文档，不存在密码框或网页登录框，不应留在“密码框诱导”子赛道。

**本地磁盘实测证据锚点**：
- 实测 103,370 字节，magic 为 `7b5c7274 0d0d 7b5c`，即 RTF 头 `{\rt` 后紧跟异常双回车再接 `{\*`，显示头部结构被人为畸形化
- 正文主体为高熵混淆字符块（含大量 `[.]`、`[/]` 替换后的符号噪声），符合 RTF 内嵌编码利用载荷的形态，但未能还原出可读 shellcode 或 URL
- `urls` 为空、`has_pwd_input` 为 false，文本尾部仅见 `9 7 1000 0 00 0 0}}}` 的 RTF 收束，无任何密码输入提示或钓鱼表单痕迹

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 明确声称文件内含 `\object`、`\objdata`、`\objupdate` 与 CVE-2017-11882 利用，但 ground_truth 的 text_head 仅显示 `{\rt` 与混淆字符块，未解码出上述 RTF 控制字或 Equation.3 OLE 对象标识，静态证据不足
- 原 MD 归因 FormBook(XLoader) 家族在 ground_truth 中无任何字节证据；`urls` 为空，未解出任何下载/C2 地址
- 原 MD 标注 solvable_layers 含 SG，与编码载荷不可静态解码的实测边界不符
<!-- CLAUDE_AUDIT_END -->
