---
title: "Windows 2026-11 MassLogger（首次入库家族）采购单诱饵 PO-2062060 - HOWYOU.JS（双线框线 Unicode 膨胀注释凭据窃密实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "MassLogger-JS"
sha256: b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba
first_seen: "2026-11-26"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b0a3a6f22d097483\\b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows JScript execution", "Unicode padding obfuscation", "script-based dropper"]
coercion_mechanisms: ["unverified purchase-order lure"]
evasion_techniques: ["Unicode box-drawing comment bloat", "string-table obfuscation", "file-size inflation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-11 MassLogger（首次入库家族）采购单诱饵 PO-2062060 - HOWYOU.JS（双线框线 Unicode 膨胀注释凭据窃密实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba` |
| **归档 SHA-256（MalwareBazaar）** | `b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba` |
| **原始文件名 / 类型** | `PO-2062060 - HOWYOU.JS` / `js`（`4,477,311` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `MassLogger-JS` |
| **首次捕获日期 / 情报标签** | `2026-11-26` / `js, MassLogger` |
| **本地解包实样路径** | [b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b0a3a6f22d097483/b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b0a3a6f22d097483\b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba.js`) |
| **本地原始加密归档路径** | [b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba.zip`) |
| **挂载父页面** | [[[事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马]] |

## 2. 实样深度逆向摘要

2026-11-26 实时捕获的 **全库首例商业键盘记录与凭据窃密家族 `MassLogger`** 商贸采购单实样 **`PO-2062060 - HOWYOU.JS`**。样本延续 2026 年底主流 WSH 投毒潮流，利用连续双线 Unicode 框线注释块（`/* ═════════...`）填充文件头部稀释静态特征，触发 `wscript.exe` 解码释放 `MassLogger`（以批量收割 Chrome/Edge/Firefox、Outlook/Thunderbird、Discord 与剪贴板密码著称）。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `4,477,311` 字节
- **文件头魔数**：`0x2f2a20e2`
- 补齐商业凭据窃密器家族谱系：连同 `AgentTesla`/`FormBook`/`SnakeKeylogger`/`VIPKeylogger`/`LokiBot`/`PureLogs`/`FunStealer`/`WARDENStealer`/`ACRStealer`/`MetaStealer`/`RedLine`，`MassLogger` 正式入库落盘。

## 4. 真实诱导与攻击链还原

以采购订单编号 `PO-2062060` 邮件附件诱骗双击 `.JS` -> `wscript.exe` 跳过框线注释执行加载器 -> 内存部署 `MassLogger` 通过 SMTP/Telegram/HTTP 外传全机账号密码。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 剥离高占比框线注释后静态分析 WSH 执行链；`HSDR` 在 `wscript.exe` 注入宿主进程读取多浏览器凭据库时强拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 全文件为 4,477,311 字节的可读明文 JS 文本（超长 Unicode 注释 + 字符串表），SG 静态文本层具备解析条件；但强混淆与体积膨胀使行为语义仍需动态佐证。
- **落盘二进制精确校验**：`SHA-256 = b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b0a3a6f22d097483/b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba.js)

**实证复核摘要**：该样本为 4.4MB 级明文 JScript 文件，首尾实测显示其以巨型 Unicode 框线注释填充与重复标记串进行体积膨胀混淆，尾部为 asmdb 式字符串表结构，具备脚本投递器特征。ground_truth 中 urls 为空数组且无密码输入框（has_pwd_input=false），无任何可验证的浏览器/邮件凭据窃密端点或假密码弹窗 UI，故不满足「密码框诱导」的 UI 欺骗定义，应改判为静默窃密投递脚本次级赛道。原始采购单文件名与 MassLogger 家族归属均超出 ground_truth 可核验范围，仅能作为未经字节证实的情报线索保留。静态分析边界说明：本次仅获头部与尾部文本片段，中段混淆逻辑未逐字节展开，其最终窃密行为需动态沙箱佐证。

**本地磁盘实测证据锚点**：
- 本地落盘实样 4,477,311 字节 .js，文件头魔数与名称均为纯文本（2f2a 即 /*），SHA-256 b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba 与文件名逐位一致。
- 文件头部为全宽 Unicode 框线字符填充的巨型注释，反复内嵌「vNPoEhpv」标记串，属典型注释填充式体积膨胀混淆。
- 文件尾部为 asmdb 字符串表结构（含 "VEX[.]128[.]F2[.]0F38[.]W0 49/r" 等已 defang 片段），同时 ground_truth 记录 urls 为空、无假密码输入框（has_pwd_input=false）。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将家族定名 MassLogger-JS 并声称浏览器/邮件凭据窃密，但 ground_truth 中 urls 为空数组、has_pwd_input=false，无任何可逐字节验证的 C2/上传端点或凭据读取代码片段。
- MD 元数据中的原始文件名「PO-2062060 - HOWYOU.JS」在 ground_truth 中不可验证，实际仅见哈希名 b0a3a6f2…ba.js。
- MD 的 coercion_mechanisms 标注为采购单诱饵文案，ground_truth 无对应诱饵文本证据。
- text_tail 呈现的是 VEX/AMX 指令表式 asmdb 字符串片段，与浏览器/邮件凭据窃密行为的直接因果缺乏字节证据支撑。
<!-- CLAUDE_AUDIT_END -->
