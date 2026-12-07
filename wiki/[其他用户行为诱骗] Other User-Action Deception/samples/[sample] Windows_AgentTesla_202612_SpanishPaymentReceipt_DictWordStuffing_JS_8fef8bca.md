---
title: "Windows 2026-12 AgentTesla 西语付款回单 Recibo de pago.js（230KB 生僻词典单词填充混淆实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "AgentTesla"
sha256: 8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d
first_seen: "2026-12-05"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8fef8bcab79d443c\\8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d.zip"
attack_surface: ["Windows-JScript-Obfuscated-Script", "Dictionary-Word-Stuffing"]
coercion_mechanisms: ["unverified-spanish-receipt-lure"]
evasion_techniques: ["dictionary-word-token-stuffing", "dead-variable-dilution", "utf16-jscript-encoding"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-12 AgentTesla 西语付款回单 Recibo de pago.js（230KB 生僻词典单词填充混淆实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d` |
| **原始交付文件名 / 归档** | `Recibo de pago.js` |
| **归属家族 / 赛道** | `AgentTesla` / **密码框诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-12-05`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `235,534` 字节 |
| **本地落盘路径（永久留存）** | [8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8fef8bcab79d443c/8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d.js) |
| **本地归档路径** | [8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d.zip) |
| **父级事件档案** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 核心发现摘要

2026-12-05 最新捕获的经典凭据窃密木马 **`AgentTesla`** 西语付款回单脚本 `Recibo de pago.js`（230 KB）。样本通篇采用**生僻英语词典词汇填充对抗**（变量名与注释堆满 `fluorindine`、`hydrargyrum`、`decellularize`、`spellbindingly`、`halieutic`、`cyrenian` 等 GRE/化学词典词，并用 `[<+|->...]` 自定义分隔符藏匿真实解码指令），在 230 KB 伪词典赋值中包裹 `ActiveXObject` / `WScript.Shell` 拉起 PowerShell 释放 `AgentTesla` 窃密载荷。

## 3. 逆向与静态结构实证

- 生僻词典低熵稀释：区别于高熵随机字母与十六进制数组，全部变量名取自真实英语大词典（`var crumenal = "spellbindingly"; var nierembergia = "halfpennyworth hydrargyrum";`），企图骗过基于字符频率与词表合法性的静态检测器。
- 自定义定界符切片解码：以 `[<+|->...]` 特殊标记串分段隐藏载荷，运行期正则提取并交由 `WScript.Shell` 调用 PowerShell 落地执行。

## 4. 完整诱导与攻击链还原

以西语财务付款回单邮件投递 `Recibo de pago.js` -> 双击由 Windows Script Host (`wscript.exe`) 解析执行 -> 还原并拉起隐藏 PowerShell 注入 `AgentTesla` -> 横扫本机浏览器、Outlook/Thunderbird、FTP/VPN 客户端保存密码并经 SMTP/Telegram 外传。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-JScript-PowerShell-Loader`, `Windows-Credential-Keylogger-Chain`
- **诱导心理机制**：`spanish-payment-receipt-attachment-lure`
- **对抗逃逸特征**：`rare-english-dictionary-word-stuffing`, `230kb-dead-variable-dilution`, `delimited-token-payload-slicing`
- **分层落地判定**：`SG` 针对 `>100 KB` 邮件附件 `.js` 出现极高死赋值变量密度且同时调用 `WScript.Shell`/`ActiveXObject` 拉起 PowerShell 设立语义规则；`HSDR` 在 `wscript.exe` 派生隐藏 `powershell` 读取浏览器 Login Data 或注入 `.NET` 宿主进程时立即阻断；`3B-Agent` 结合财务回单诱饵定性。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 正文被生僻英语词典词填充为注释与死变量，暴露片段中无明文 IOC 与可读诱饵文本，SG 字符串/语义层无有效抓手，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8fef8bcab79d443c/8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d.js)

**实证复核摘要**：本地 235,534 字节为 UTF-16LE 编码的 JScript（BOM ff fe），通篇以生僻英语词典词填充注释与变量，属典型词表填充/死变量稀释混淆。ground_truth 暴露的头部与尾部片段中 urls 为空、无 WScript/Shell/PowerShell/下载地址等载荷串，实际执行逻辑须先还原词表编码方能判定。西语回单诱饵与 AgentTesla 家族归属缺乏本地字节支撑，样本亦无任何密码框 UI，故只能按静默窃密木马投递子赛道归置并诚实标注静态边界。

**本地磁盘实测证据锚点**：
- 本地 235,534 字节 .js，文件头 fffe0d000a000d00 为 UTF-16LE BOM 加 CRLF
- 头部注释为 endearing (archiulus) etherifications turron[.]… 等生僻词典词堆砌，尾部为 var sensationalises = “reviewer gendercides derogatorily vespers”; 等无意义死变量
- 实测 urls 为空、has_pwd_input 为 false，暴露片段内未见 WScript/Shell/PowerShell/下载地址等载荷串

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称 JScript→PowerShell 加载器与 AgentTesla 家族，但 ground_truth 暴露的头部/尾部字节仅为词典词注释与无意义变量，urls 为空，未见 WScript/Shell/PowerShell 等载荷字符串
- 原 MD 的西语回单诱饵文案（Recibo de pago）在本地字节片段中无对应文本，交付名不可复核
- 原 MD 将 SG 列为可解层，但实测可见字符串均为无害词典词，静态语义层对该混淆体缺乏有效判别依据
<!-- CLAUDE_AUDIT_END -->
