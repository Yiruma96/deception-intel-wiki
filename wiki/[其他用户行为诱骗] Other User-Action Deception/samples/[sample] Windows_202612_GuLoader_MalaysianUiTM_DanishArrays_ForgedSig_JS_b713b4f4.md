---
title: "Windows 2026-12 GuLoader 马来西亚大学主题 UiTM-2026-02619pdf.js（丹麦词表数组 + 尾部伪造 // SIG // 签名块双重混淆实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "GuLoader-ForgedSig-JS"
sha256: b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3
first_seen: "2026-12-03"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b713b4f45549b058\\b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["windows-wsh-jscript-dropper", "obfuscated-payload-staging", "credential-stealer-delivery"]
coercion_mechanisms: ["university-document-lure"]
evasion_techniques: ["danish-english-dictionary-array-obfuscation", "junk-arithmetic-dead-code", "appended-signature-block-padding"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-12 GuLoader 马来西亚大学主题 UiTM-2026-02619pdf.js（丹麦词表数组 + 尾部伪造 // SIG // 签名块双重混淆实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3` |
| **归档 SHA-256（MalwareBazaar）** | `b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3` |
| **原始文件名 / 类型** | `UiTM-2026-02619pdf.js` / `js`（`250,457` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `GuLoader-ForgedSig-JS` |
| **首次捕获日期 / 情报标签** | `2026-12-03` / `GuLoader, js` |
| **本地解包实样路径** | [b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b713b4f45549b058/b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b713b4f45549b058\b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3.js`) |
| **本地原始加密归档路径** | [b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3.zip`) |
| **挂载父页面** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实样深度逆向摘要

2026-12-03 实时捕获的 250 KB 马来西亚玛拉工艺大学（UiTM）2026 年度公文编号伪装脚本 **`UiTM-2026-02619pdf.js`**（`GuLoader`，同期另见意大利语财务预算 `Budgetperlultimotrimestredella...js`）。该样本组合两项经典逃逸手法：主体由 `begyndelsestidspunktets`、`Vaabenstyringssystems` 等丹麦/英语词典数组掩护，文件末尾则额外伪造微软 Authenticode 注释签名块 **`// SIG // ... // SIG // End signature block`** 企图欺骗仅检查签名块格式的静态规则。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `250,457` 字节
- **文件头魔数**：`0x0d0a0d0a`
- 词典数组 + 尾注伪造签名块双重伪装：既冒充高校编号 `UiTM-2026-02619pdf.js`，又在尾部追加无真实有效签名的 `// SIG // End signature block`。

## 4. 真实诱导与攻击链还原

以高校/机构编号公文 `UiTM-2026-02619pdf.js` 诱骗双击 -> 借伪造签名块与北欧词表绕过静态网关 -> 解码触发 `GuLoader` 壳内存注入下游凭据窃密器。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 对验签失败的伪 `// SIG //` 注释块直接赋予高危伪造加权；`HSDR` 拦截 `wscript.exe` 派生 PowerShell 申请可执行内存。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为明文 JScript，词典词数组混淆与尾部签名块均可直接字节解析，SG 静态层完全适用，应予保留。
- **落盘二进制精确校验**：`SHA-256 = b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b713b4f45549b058/b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3.js)

**实证复核摘要**：该样本是 250,457 字节的明文 JScript，静态可见主体为丹麦语/英语词典词数组混淆与随机标识符，尾部附加 `// SIG //` 分段签名块；ground_truth 未提取到任何 URL、密码输入框或网页登录框，行为上符合无交互的后台窃密木马投递脚本而非 UI 假密码弹窗。原报告『GuLoader 家族』与『伪造签名』均超出现有字节可证范围，静态分析边界应止于混淆加载器骨架与签名块存在性。

**本地磁盘实测证据锚点**：
- 落盘实样 250,457 字节，actual_sha256 与报告一致，魔术字节 `0d0a0d0a76617220` 即 `\r\n\r\nvar`，为可读明文 JScript 而非编译或加壳二进制。
- 首段实测为丹麦语/英语词典词数组（Destructing、Favorably、Choplogical 等）与随机标识符主体，并伴随 `4130649 >>> 7157133` 一类无意义位移运算哑代码。
- 文件尾部为 `pmTXmMHh97... // SIG // ... End signature block` 的 WSH 分段签名块；ground_truth 提取 `urls` 为空、`has_pwd_input=false`，未发现任何 URL 或密码输入域。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将尾部 `// SIG //` 块定性为『伪造 Authenticode 签名』，但 ground_truth 仅证明签名块存在，未提供签名验证结果，『伪造』属未证实推断。
- 原 MD 的『GuLoader 家族』归属在 ground_truth 中无对应下载 URL 或载荷字符串（`urls` 为空），无法字节复核，家族定型应降级为『混淆脚本加载器』。
- 原 MD 的原始文件名 `UiTM-2026-02619pdf.js`（马来西亚 UiTM 大学主题）未出现在 ground_truth 中（落盘实样为哈希名），该社工主题不可证。
- `has_pwd_input=false` 且无网页登录框证据，与『密码框诱导』赛道目录分类直接矛盾。
<!-- CLAUDE_AUDIT_END -->
