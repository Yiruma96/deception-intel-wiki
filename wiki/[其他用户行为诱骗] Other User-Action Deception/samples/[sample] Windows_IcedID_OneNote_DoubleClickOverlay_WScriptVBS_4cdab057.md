---
title: "Windows IcedID OneNote 陷阱 RussvetLLC_Invoice.one（首例 *double click to open 视觉遮罩隐藏 VBS 实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "IcedID"
sha256: 4cdab0573e8b094fe8937a00c833cee67b8ccd9dbb5ae706624e5c12bdb7ae21
first_seen: "2023-04-28"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4cdab0573e8b094f\\4cdab0573e8b094fe8937a00c833cee67b8ccd9dbb5ae706624e5c12bdb7ae21.one"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\4cdab0573e8b094fe8937a00c833cee67b8ccd9dbb5ae706624e5c12bdb7ae21.zip"
attack_surface: ["OneNote document", "embedded VBS execution"]
coercion_mechanisms: ["fake double-click overlay lure"]
evasion_techniques: ["Office macro block bypass", "arithmetic window-style obfuscation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: office_macro_or_template
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows IcedID OneNote 陷阱 RussvetLLC_Invoice.one（首例 *double click to open 视觉遮罩隐藏 VBS 实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `4cdab0573e8b094fe8937a00c833cee67b8ccd9dbb5ae706624e5c12bdb7ae21` |
| **原始交付文件名 / 归档** | `RussvetLLC_Invoice#99880_GoogleSafe#Attach77452254_a1-.one` |
| **归属家族 / 赛道** | `IcedID` / **高危权限诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2023-04-28`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `203,128` 字节 |
| **本地落盘路径（永久留存）** | [4cdab0573e8b094fe8937a00c833cee67b8ccd9dbb5ae706624e5c12bdb7ae21.one](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/4cdab0573e8b094f/4cdab0573e8b094fe8937a00c833cee67b8ccd9dbb5ae706624e5c12bdb7ae21.one) |
| **本地归档路径** | [4cdab0573e8b094fe8937a00c833cee67b8ccd9dbb5ae706624e5c12bdb7ae21.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/4cdab0573e8b094fe8937a00c833cee67b8ccd9dbb5ae706624e5c12bdb7ae21.zip) |
| **父级事件档案** | [[[事件] Bumblebee假语音留言Voicemail与OneDrive宏文档及LNK卷土重来加载链]] |

## 2. 核心发现摘要

微软默认禁用互联网来源 Office 宏后兴起的 **OneNote `.one` 视觉遮罩嵌入附件攻击** 教科书级实样 `RussvetLLC_Invoice#99880_GoogleSafe#Attach77452254_a1-.one`（198 KB，`IcedID` 关联）。文件底层魔数为标准 OneNote `e4 52 5c 7b`，内部直接提取出诱导文案 **`*double click to open`**（贴图遮盖在嵌入恶意脚本图标正上方）以及隐藏 VBS 核心指令 `af.WriteLine("createobject(""wscript.shell"").run (shozatyagi),10-10,true")`（利用算术表达式 `10-10` 等于 `0` 实现无黑框静默执行）。

## 3. 逆向与静态结构实证

- 视觉遮罩点击劫持铁证：二进制内同时提取诱导贴图文本 `*double click to open` 与内嵌脚本 `createobject(""wscript.shell"").run (shozatyagi),10-10,true`（以 `10-10` 替代窗口隐藏参数 `0` 躲避静态匹配）。
- 绕过 Office 宏默认封锁：`.one` 不走 VBA 宏安全机制，文件名更叠加 `GoogleSafe#Attach` 伪造安全扫描通过徽章降低警惕。

## 4. 完整诱导与攻击链还原

以商业发票发送 `.one` 附件 -> OneNote 打开呈现醒目的“双击此处打开安全附件”按钮图片（下方藏有内嵌 VBS） -> 受害者双击并在弹窗点“确定” -> `wscript.exe` 静默拉取并部署 `IcedID` 银行/勒索前置后门。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Windows-OneNote-Embedded-Script-Trap`, `Windows-Visual-Overlay-Button-Deception`
- **诱导心理机制**：`fake-double-click-to-open-button-overlay`, `b2b-invoice-googlesafe-lure`
- **对抗逃逸特征**：`onenote-e4525c7b-bypass-office-macro-block`, `arithmetic-windowstyle-obfuscation-10-10`, `embedded-vbs-wscript-shell`
- **分层落地判定**：`SG` 直接解析 `.one`（魔数 `e4525c7b`）扫描内嵌 `WScript.Shell`/`CreateObject`/`<HTA:`/PE 载荷及 `double click to open` 文本；`page-tagger` 识别 OneNote 页面大面积伪造“Double Click to View/Open”假按钮贴图；`HSDR` 阻断 `ONENOTE.EXE` 派生 `wscript`/`cmd`/`powershell`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含局部 SG：字符串实测含嵌入 VBS 的 wscript.shell 执行串，但“double click to open”视觉遮罩文本未在字节中证实。
- **落盘二进制精确校验**：`SHA-256 = 4cdab0573e8b094fe8937a00c833cee67b8ccd9dbb5ae706624e5c12bdb7ae21` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4cdab0573e8b094f/4cdab0573e8b094fe8937a00c833cee67b8ccd9dbb5ae706624e5c12bdb7ae21.one)

**实证复核摘要**：OneNote 内嵌 VBS 经字节核验，符合绕过 Office 宏封锁的文档投递模式；视觉遮罩与 page-tagger 可解性未在 ground_truth 中体现，需按静态边界改写证据。

**本地磁盘实测证据锚点**：
- OneNote 容器 magic e4525c7b，203KB，printable_ratio 0.039，仅 537 条字符串，绝大多数为 Adobe XMP 命名空间
- 字符串实测含 af[.]WriteLine("createobject(""wscript[.]shell"")[.]run (shozatyagi),10-10,true")，即嵌入 VBS 以 wscript.shell 执行且窗口样式参数为 10-10

**自查纠偏记录（较旧版报告修正项）**：
- MD 头号手法“double click to open”视觉遮罩未出现在 ground_truth 字符串中，仅能确认嵌入 VBS 执行串
- MD solvable_layers 含 page-tagger，但视觉遮罩资产与页面渲染证据未提供
<!-- CLAUDE_AUDIT_END -->
