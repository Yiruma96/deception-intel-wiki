---
title: "Windows 2026-11 PureLogsStealer 12KB CVE-2017-11882 窃密 RTF 实样（2ad45ed0）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "PureLogsStealer"
sha256: 2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875
first_seen: "2026-11-25"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2ad45ed0cef22039\\2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875.rtf"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875.zip"
attack_surface: ["Windows-Obfuscated-RTF-Object-Stream", "Windows-Document-Exploit-Delivery"]
coercion_mechanisms: ["document-open-triggered-execution"]
evasion_techniques: ["control-word-obfuscated-object-stream", "macro-free-rtf-delivery", "12kb-minimal-dropper"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-11 PureLogsStealer 12KB CVE-2017-11882 窃密 RTF 实样（2ad45ed0）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875` |
| **原始交付文件名 / 归档** | `SecuriteInfo.com.Exploit.CVE-2017-11882.123.59741232` |
| **归属家族 / 赛道** | `PureLogsStealer` / **密码框诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-11-25`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `12,492` 字节 |
| **本地落盘路径（永久留存）** | [2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875.rtf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2ad45ed0cef22039/2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875.rtf) |
| **本地归档路径** | [2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875.zip) |
| **父级事件档案** | [[[事件] LokiBot 结合LLM生成HTML-JS附件老牌凭据窃密木马]] |

## 2. 核心发现摘要

2026-11-25 捕获的新兴 `.NET` 窃密家族 **`PureLogsStealer`**（与同波 `PureHVNC` 同属 PureCoder 地下兵器库）12 KB 极简 RTF 漏洞投递体（`2ad45ed0`），通过 `\object` + `\objdata` + `\objupdate` 实现免宏弹窗落地 `PureLogsStealer`，针对浏览器密码、Cookie、加密钱包与 Telegram 会话实施一站式窃取。

## 3. 逆向与静态结构实证

- PureCoder 地下生态双载体实证：结合同波 `PureRAT/PureHVNC` WiX v4 MSI（`7df05f3a`）与本例 `PureLogsStealer` RTF，呈现同一黑产开发者套件同时覆盖现代 MSI 与长尾 RTF 漏洞的立体投放。

## 4. 完整诱导与攻击链还原

钓鱼邮件附带 12 KB 伪装业务 RTF -> 触发公式编辑器执行链下载部署 `PureLogsStealer` -> 窃取浏览器与桌面客户端保存凭据。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-RTF-EquationEditor-Exploit`, `Windows-Credential-Stealer-Chain`
- **诱导心理机制**：`office-document-exploit-delivery`
- **对抗逃逸特征**：`12kb-minimal-rtf-objdata`, `cve-2017-11882-zero-macro-exec`
- **分层落地判定**：`SG` 静态拦截含 `\objdata` + `\objupdate` 的 RTF 附件；`HSDR` 拦截异常办公进程子链及浏览器 `Login Data` 非法读取。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 12 KB RTF 头合法但正文含异常数字控制字与混淆可打印字符流，属静态可识别的文档内嵌对象异常特征，SG 可覆盖此类结构检测；具体漏洞利用与家族需解码后复核。
- **落盘二进制精确校验**：`SHA-256 = 2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2ad45ed0cef22039/2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875.rtf)

**实证复核摘要**：RTF 头 7b5c727466310d0d 合法，全文 12,492 字节；正文首个扩展控制字组承载大段混淆数据，其后出现以数字控制字 714494581 起始的可打印字符偏移编码流，尾部以十六进制串收束，整体符合结构化文档内嵌加密对象载荷的形态。但本次 ground_truth 未直接出现 Equation.3 对象类、objdata 明文标记或 CVE-2017-11882 特征字符串，PureLogsStealer 家族亦无字节佐证，相关结论只能作为待解码复核的假设。样本无任何假密码窗/登录框，应归入 silent_infostealer_dropper 子类；静态边界止于 RTF 对象流混淆层。

**本地磁盘实测证据锚点**：
- 实测 RTF 为 12,492 字节，魔数 7b5c727466310d0d 为合法 RTF 头；全文 urls 为空，未见任何 URL。
- text_head 首组为星号扩展控制字 iYYAvSNM 起始的混淆数据块（约 160 字符），紧随其后是以数字控制字 714494581 起始、由 = 05 = : / > ? 等可打印字符构成的可疑编码流，符合文档内嵌加密对象载荷形态。
- text_tail 以长十六进制串收尾（...00000000），且 has_pwd_input=false，无密码输入控件或登录框 UI。

**自查纠偏记录（较旧版报告修正项）**：
- MD 所称原始交付文件名 SecuriteInfo.com.Exploit.CVE-2017-11882.123.59741232 与 ground_truth 的 file_name（SHA-256.rtf）不一致，无法在本地字节层复核该命名来源。
- MD 宣称的 object/objdata/objupdate 免宏弹窗链路与 CVE-2017-11882 Equation Editor 特征未在 text_head/text_tail 中直接出现，仅见混淆控制字数据组，需专用解码器还原对象流后方可确认。
- PureLogsStealer 家族归属无字节证据；实测 urls 为空、has_pwd_input=false，亦再次排除密码框 UI 假设。
<!-- CLAUDE_AUDIT_END -->
