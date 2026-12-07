---
type: sample-analysis
title: "Windows 2026-12 AgentTesla 冒充马士基海运提单 Maersk BL-37289758.vbs（350 KB 伪造企业报告变量 FinalReport/DefaultPreview 稀释混淆实样）"
track: 其他用户行为诱骗
platform: Windows
family: "AgentTesla-MaerskBL-VBS"
sha256: 0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4
sample_date: "2026-12-04"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0ca1ec7b51855dd9/0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.vbs"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSH-VBScript-Dropper", "Encrypted-Payload-Blob-In-Script"]
coercion_mechanisms: ["forged-b2b-shipping-report-lure"]
evasion_techniques: ["dead-constant-variable-dilution", "350kb-oversized-script-bloat"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-12 AgentTesla 冒充马士基海运提单 Maersk BL-37289758.vbs（350 KB 伪造企业报告变量 FinalReport/DefaultPreview 稀释混淆实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`AgentTesla-MaerskBL-VBS` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4` |
| **归档 SHA-256（MalwareBazaar）** | `0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4` |
| **原始样本名 / 格式 / 体积** | `Maersk BL-37289758-HLCUSEL2609BDGY5-PDF.vbs` / `vbs` / `349,800` bytes |
| **捕获时间 / 家族标签** | `2026-12-04` / `AgentTesla` |
| **本地解压样本路径（永久留存）** | [0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/0ca1ec7b51855dd9/0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.vbs) |
| **本地原始加密归档（永久留存）** | [0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-04 实时捕获的针对国际海运货代与外贸单证员的 **`AgentTesla` 伪马士基/赫伯罗特提单诱饵 `Maersk BL-37289758-HLCUSEL2609BD.vbs`**（349.8 KB）。样本采用 2026 年流行的“伪企业报表语义变量混淆”，全篇以看似正常的商业软件常量命名（`FinalReport1349 = "emea-4291"`、`Const DefaultPreview8340 = 31`、`Const FlatNode1206 = 50221`）藏匿真正载荷解码逻辑，避开随机乱码变量启发式规则，诱骗单证员双击后静默植入 `AgentTesla` 窃取企业邮箱以发起后续 BEC 账款诈骗。

### 实测字节级取证证据
- 海运提单编号诱饵 + 伪企业语义变量实证：`Maersk BL-37289758-HLCUSEL2609BD`、`Dim FinalReport1349 : FinalReport1349 = 'emea-4291'`、`Const DefaultPreview8340 = 31`（349,800 字节）。

## 3. 端到端诱骗与执行链条

以真实格式海运提单号投递 `.vbs` -> `wscript.exe` 跳过海量伪企业常量解码启动隐藏 PowerShell -> 注入 `AgentTesla` 窃取外贸邮箱与浏览器登录凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对海运提单命名 `.vbs` 含数百条未使用伪业务常量 + 动态执行调用 100% 静态判黑；`HSDR` 阻断 `wscript.exe` 派生 PowerShell 或注入 .NET 进程读取邮箱/浏览器凭据。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为明文 VBScript 文本（magic 为 `Dim Fina`）而非编译期加密二进制，虽经 350 KB 死常量稀释，脚本层变量、字符串与 WSH 行为特征仍可静态提取，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0ca1ec7b51855dd9/0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.vbs)

**实证复核摘要**：该样本为 349,800 字节的明文 VBScript 投递器，头部以伪造企业报告变量名（FinalReport/DefaultPreview）与大量死常量构建稀释层，尾部为疑似加密载荷的高熵数据块。ground_truth 摘录内未出现任何明文 URL 或假密码框控件，`urls` 为空且 `has_pwd_input` 为 false，原报告将其归入「密码框诱导」缺乏字节依据，应改判为静默窃密投递子赛道。马士基提单诱饵与 AgentTesla 家族归属仅见于原 MD 元数据，无法由实测字节证实，需保留为待复核证据；真实载荷藏于尾部混淆块，静态可解深度止于元数据与行为边界。

**本地磁盘实测证据锚点**：
- 本地实样存在：`0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.vbs`，349,800 字节，magic 为 `Dim Fina`，即明文 VBScript 文本而非编译二进制。
- text_head 显示大量未使用的 `Dim`/`Const` 声明（如 `FinalReport1349 = "emea-4291"`、`Const FlatNode1206 = 50221`、`Dim InnerList1162`），构成典型死常量稀释层。
- text_tail 为高熵伪随机串并夹杂注释 `' page synced 16321`，全程 `urls` 数组为空、`has_pwd_input` 为 false。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 标题与家族字段声称 AgentTesla 与马士基提单诱饵，但 ground_truth 的 `urls` 为空，头尾可见字节中未出现任何 Maersk/AgentTesla 特征串或明文 C2，家族与具体诱饵归属无法由实测字节证实。
- 目录分类为「密码框诱导」，而 ground_truth 明确 `has_pwd_input` 为 false，可见头尾代码中无假密码弹窗、无网页登录表单、无银行覆盖层，赛道标签与字节事实矛盾。
- 349,800 字节中仅约 600 字节头尾可视，text_tail 为高熵伪随机数据块，若原报告断言具体窃密行为或外联域名，则超出当前可见证据边界。
<!-- CLAUDE_AUDIT_END -->
