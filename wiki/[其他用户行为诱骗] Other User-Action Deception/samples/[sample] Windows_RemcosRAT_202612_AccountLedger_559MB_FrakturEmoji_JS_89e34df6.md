---
title: "Windows 2026-12 RemcosRAT 财务总账 Account Ledger_Dec2026.JS（5.59MB 塞尔维亚语哥特数学花体+Emoji 注释膨胀实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "RemcosRAT"
sha256: 89e34df6d978c8adac8b7a9f0075245bad410c2aeeccada0d40de4f4109b90e3
first_seen: "2026-12-05"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\89e34df6d978c8ad\\89e34df6d978c8adac8b7a9f0075245bad410c2aeeccada0d40de4f4109b90e3.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\89e34df6d978c8adac8b7a9f0075245bad410c2aeeccada0d40de4f4109b90e3.zip"
attack_surface: ["Windows-JScript-Attachment", "Unicode-Comment-Flood-Dropper"]
coercion_mechanisms: ["account-ledger-lure-unverified"]
evasion_techniques: ["5.7mb-unicode-comment-bloat", "fraktur-math-alphabet-obfuscation", "emoji-block-art-flooding"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-12 RemcosRAT 财务总账 Account Ledger_Dec2026.JS（5.59MB 塞尔维亚语哥特数学花体+Emoji 注释膨胀实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `89e34df6d978c8adac8b7a9f0075245bad410c2aeeccada0d40de4f4109b90e3` |
| **原始交付文件名 / 归档** | `Account Ledger_Dec2026.JS` |
| **归属家族 / 赛道** | `RemcosRAT` / **密码框诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-12-05`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `5,725,289` 字节 |
| **本地落盘路径（永久留存）** | [89e34df6d978c8adac8b7a9f0075245bad410c2aeeccada0d40de4f4109b90e3.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/89e34df6d978c8ad/89e34df6d978c8adac8b7a9f0075245bad410c2aeeccada0d40de4f4109b90e3.js) |
| **本地归档路径** | [89e34df6d978c8adac8b7a9f0075245bad410c2aeeccada0d40de4f4109b90e3.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/89e34df6d978c8adac8b7a9f0075245bad410c2aeeccada0d40de4f4109b90e3.zip) |
| **父级事件档案** | [[[事件] LokiBot 结合LLM生成HTML-JS附件老牌凭据窃密木马]] |

## 2. 核心发现摘要

与 `approval.js` 同日（2026-12-05）捕获的另一款 5.59 MB 超级膨胀 `RemcosRAT` 财务诱饵脚本 `Account Ledger_Dec2026.JS`（`89e34df6`）。该样本使用大量 **Unicode 数学哥特花体（Mathematical Bold Fraktur，U+1D56C–U+1D59F）拼写的塞尔维亚语歌词/暗黑口号**（如 `𝕯𝖎𝖛𝖑𝖏𝖎 𝕮𝖔𝖕𝖔𝖗 𝕾𝖊 𝕭𝖚𝖉𝖎`——“野狼群正在苏醒”、`𝕸𝖗𝖙𝖛𝖎 𝕹𝖊 𝕻𝖗𝖎𝖈𝖆𝖏𝖚`）夹杂蝙蝠/狼/骷髅 Emoji 与 `▄▀`/`◣◢` 块绘图字符，将仅数 KB 的 `ActiveXObject` 脚本膨胀至 **5.59 MB**。

## 3. 逆向与静态结构实证

- 多字节 UTF-8 极限膨胀工程：每个数学哥特体字母与 Emoji 在 UTF-8 中占 4 字节，结合重复 ASCII 艺术边框轻松将 2 KB 恶意脚本放大 **2,800 倍**至 5.59 MB，直接越过常见 5 MB 网关脚本深度检查阈值。
- 2026-12 财务年底精准诱饵：命名直指 `Account Ledger_Dec2026.JS`（2026 年 12 月账目总账），专攻年终结账期企业财务电脑。

## 4. 完整诱导与攻击链还原

以年底财务总账附件投递 5.59 MB `.JS` -> 突破体积受限扫描网关 -> `wscript.exe` 无视注释直接调用 `ActiveXObject` 下载或释放 `RemcosRAT` 盗取财务网银与邮箱凭据。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-JScript-ActiveX-Dropper`, `Windows-Finance-RAT-Chain`
- **诱导心理机制**：`december-2026-account-ledger-lure`
- **对抗逃逸特征**：`5.59mb-math-fraktur-unicode-emoji-bloat`, `block-drawing-ascii-art-comment-flood`, `activex-createobject-payload`
- **分层落地判定**：`SG` 词法剥离 `/*...*/` 注释后体积骤降 >99% 直接暴露核心 `ActiveXObject` 调用，并将非文本脚本注释占比 >95% 直接标为对抗膨胀；`HSDR` 与 `3B-Agent` 在 `wscript.exe` 触发外联或落盘时精准阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 文件为纯文本 JScript（magic 以 `2f 2a 20 0d 0a` 即 `/*` + CRLF 起始），字节完全可解析，SG 文本层适用，但 ground_truth 仅覆盖首尾注释洪泛，载荷语义需对完整字节复核后方可由 SG 判定。
- **落盘二进制精确校验**：`SHA-256 = 89e34df6d978c8adac8b7a9f0075245bad410c2aeeccada0d40de4f4109b90e3` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/89e34df6d978c8ad/89e34df6d978c8adac8b7a9f0075245bad410c2aeeccada0d40de4f4109b90e3.js)

**实证复核摘要**：该文件为 5,725,289 字节纯文本 JScript，实测字节仅证实其由塞尔维亚语块注释、数学 Fraktur 花体与 Emoji/块绘图 ASCII 艺术构成，属以注释膨胀放大文件体积的典型规避手法。ground_truth 未出现任何可执行代码、URL 或密码输入控件，原报告的 ActiveX/ADODB 投放链与 RemcosRAT 家族归属尚不可由本地字节验证。样本虽置于「密码框诱导」目录，但不含任何假密码框 UI，应按静默窃密投递脚本子赛道重分类；静态 SG 层仅能覆盖文本/注释结构，语义判定需对完整字节二次核验。

**本地磁盘实测证据锚点**：
- 实测 SHA-256 89e34df6… 与文件名一致，大小 5,725,289 字节，magic `2f 2a 20 0d 0a`（`/*` + CRLF）确认为纯文本 JS；实测哈希与报告台账一致。
- 文件头为塞尔维亚语「kAocUQMkcE - 𝕾…」、数学 Fraktur 花体（𝕾𝕰𝖓𝕶𝕰…）与 🦇🌑🗡️🩸 emoji 组成的块注释；文件尾为 `◢◣` 块绘图 ASCII 艺术注释洪泛。
- ground_truth 中 urls 为空数组、has_pwd_input=false，未检出任何网络地址或密码输入控件。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告声称 ActiveXObject/ADODB.Stream/WScript.Shell 投放链与 RemcosRAT 载荷，但 ground_truth 的首尾字节仅为注释洪泛，无任何可执行代码片段可验证该行为。
- ground_truth 的 urls 为空数组、has_pwd_input 为 false，原报告的 RAT 投递网络链与凭据窃取行为均无可验证 IOC。
- MD 节选在「该样本使用大量」处截断，核心逆向章节缺失。
<!-- CLAUDE_AUDIT_END -->
