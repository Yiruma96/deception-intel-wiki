---
type: sample-analysis
title: "Windows 2026-12 GuLoader 意大利语第四季度预算诱饵 Budgetperlultimotrimestredellanno.js（丹麦语字典变量 + WScript.Sleep 反沙箱 + eval 实样）"
track: 其他用户行为诱骗
platform: Windows
family: "GuLoader-DanishObf-JS"
sha256: 1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f
sample_date: "2026-12-03"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1d58e0f729da9755/1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSH-JScript-Dropper", "Obfuscated-String-Array-Construction"]
coercion_mechanisms: ["italian-q4-budget-finance-lure"]
evasion_techniques: ["danish-dictionary-identifier-polymorphism", "string-array-concat-obfuscation", "embedded-jscript-signature-block"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-12 GuLoader 意大利语第四季度预算诱饵 Budgetperlultimotrimestredellanno.js（丹麦语字典变量 + WScript.Sleep 反沙箱 + eval 实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`GuLoader-DanishObf-JS` | 关联事件页：[[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f` |
| **归档 SHA-256（MalwareBazaar）** | `1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f` |
| **原始样本名 / 格式 / 体积** | `Budgetperlultimotrimestredellanno..pdf.js` / `js` / `251,087` bytes |
| **捕获时间 / 家族标签** | `2026-12-03` / `GuLoader` |
| **本地解压样本路径（永久留存）** | [1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/1d58e0f729da9755/1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f.js) |
| **本地原始加密归档（永久留存）** | [1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-03 实时捕获的高频 Shellcode 加载器 **`GuLoader`（CloudEyE）** 年末财务鱼叉实样 **`Budgetperlultimotrimestredellanno.js`**（251 KB，意语“本年度最后季度预算”，同日并见数字伪 PDF 孪生变种 `233517945_4635442453pdf.js`）。脚本保持 `GuLoader` 2026 标识性风格：以丹麦语长复合词随机命名全部数组与函数（`begyndelsestidspunktets`、`Inddataoperationen`、`kvadreringers`、`evalueringstids`），通过散落全篇的 `WScript.Sleep(152)` 累加延迟消磨沙箱运行配额，并经 `String.fromCharCode` 拼接至 `eval(Thebes)` 触发加密 Shellcode 下载与反调试加载。

### 实测字节级取证证据
- 丹麦词典变量 + 睡眠延迟 + `eval` 铁证：`var begyndelsestidspunktets = ['Destructing','Favorably','Choplogical','Inddataoperationen']`、`WScript.Sleep(152)`、`Understes += String.fromCharCode(kvadreringers)`、`eval(Thebes)`。

## 3. 端到端诱骗与执行链条

年末向欧洲企业财务投递意大利语季度预算附件 -> 诱骗双击 `.js` -> `wscript.exe` 经多次 `WScript.Sleep` 与字符拼接调用 `eval()` -> 拉取并无文件加载 `GuLoader` Shellcode 投递 AgentTesla/Remcos/FormBook。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对财务单据命名 `.js` 出现高密度外语词典垃圾文本 + `WScript.Sleep` + `String.fromCharCode` + `eval` 直接判黑；`HSDR` 拦截 `wscript.exe` 派生 PowerShell 下载 NSIS/加密载荷。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 脚本是完全明文可读的 JScript 源文本（非加密/加壳二进制），SG 静态文本层可解析其变量数组与函数结构，故保留 SG；但脚本文本本身不含 UI 文案，SG 的覆盖范围仅限脚本文本层，无法触及运行时构造的二阶段载荷。
- **落盘二进制精确校验**：`SHA-256 = 1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1d58e0f729da9755/1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f.js)

**实证复核摘要**：该样本为 251 KB 的 Windows JScript 脚本投递器，以丹麦语词典式标识符和字符串数组拼接构建混淆外观，尾部附 JScript 签名字块，静态特征与 GuLoader 系加载器一致。ground_truth 中无任何 URL、无密码输入控件、无假密码弹窗/网页登录框/银行覆盖层，属于无交互诱导的后台静默投递，因此按规则应从『高危权限诱导』重归类为 silent_infostealer_dropper 子轨道。需诚实说明边界：原 MD 声称的 WScript.Sleep 反沙箱、FromCharCode+eval 二级载荷及意大利语 Q4 预算诱饵原名，在 ground_truth 提供的首/尾字节中无法直接验证，静态可解层止于混淆脚本外壳。

**本地磁盘实测证据锚点**：
- 磁盘实样 SHA-256 与报告一致（1d58e0f7…d71f），体积 251,087 字节，魔数 0d0a0d0a76617220（CR LF CR LF 后接 var），首部为丹麦语词典式变量名数组（begyndelsestidspunktets、Undemagnetizable）与 function 定义，确认为明文可读 JScript。
- ground_truth 中 urls 为空数组、has_pwd_input 为 false，脚本头部仅见 concat( 字符串拼接与函数封装，无假密码弹窗、网页登录框或银行覆盖层相关结构。
- 文件尾部为 End signature block 及连续 SIG // 行组成的 JScript 数字签名字块，正文未见明文 C2 域名，次级载荷需运行时构造。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将『归档 SHA-256（MalwareBazaar）』与解压后 JS 的 SHA-256 标为同一值；zip 归档与内部文件哈希不可能相同，属报告统计规则上的缺陷。
- 原 MD 声称的 WScript.Sleep 延时反沙箱与 FromCharCode+eval 二级载荷，在 ground_truth 提供的首/尾文本中均未出现，无法实证，仅可作为待补证假设。
- 原 MD 的意大利语 Q4 预算诱饵原名（Budgetperlultimotrimestredellanno..pdf.js）与 GuLoader 家族归属，在 ground_truth 中只有以哈希命名的脚本与混淆字节，无法从 ground_truth 直接验证。
- 目录归为『高危权限诱导』，但 ground_truth 显示 urls 为空、has_pwd_input 为 false，脚本中没有任何诱导交互界面，因此分类与实测结果不符。
<!-- CLAUDE_AUDIT_END -->
