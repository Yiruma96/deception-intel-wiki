---
type: sample-analysis
title: "Windows 2025-10 CABINETRAT（首次覆盖 .xll Excel 加载项载体）乌克兰语附件 dodatok.xll（反 VirtualBox + 清除 Excel Resiliency 禁用项 + 追加伪微软 2024 签名实样）"
track: 其他用户行为诱骗
platform: Windows
family: "CABINETRAT-Excel-XLL"
sha256: d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d
sample_date: "2025-10-01"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d69528e2b0680138/d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d.xll"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Excel-XLL-AddIn", "Native-DLL-RAT"]
coercion_mechanisms: ["ukrainian-dodatok-attachment-lure"]
evasion_techniques: ["xll-native-macro-bypass", "certificate-chain-masquerade"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: office_macro_or_template
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2025-10 CABINETRAT（首次覆盖 .xll Excel 加载项载体）乌克兰语附件 dodatok.xll（反 VirtualBox + 清除 Excel Resiliency 禁用项 + 追加伪微软 2024 签名实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`CABINETRAT-Excel-XLL` | 关联事件页：[[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d` |
| **归档 SHA-256（MalwareBazaar）** | `d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d` |
| **原始样本名 / 格式 / 体积** | `dodatok.xll` / `xll` / `285,696` bytes |
| **捕获时间 / 家族标签** | `2025-10-01` / `CABINETRAT` |
| **本地解压样本路径（永久留存）** | [d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d.xll](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d69528e2b0680138/d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d.xll) |
| **本地原始加密归档（永久留存）** | [d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-10-01 捕获的 **全库首例 `.xll`（Microsoft Excel 原生 C/C++ 加载项 DLL）诱骗实样——面向乌克兰目标投放的 `CABINETRAT` 武器化加载项 `dodatok.xll`（乌语意为“附件”，285 KB MinGW 编译原生 DLL）**。在微软默认禁用互联网 Office 宏之后，黑产与定向团伙转向诱导用户双击 `.xll` 并在 Excel 安全提示框中点击“对此会话启用此加载项”直接执行原生代码。该样本集成了三项典型高对抗技术：（1）读取注册表检查 `VirtualBox` 与 `Microsoft Basic Display` 规避沙箱；（2）定位 `App Paths\EXCEL.EXE` 并篡改 **`Software\Microsoft\Office\%s\Excel\Resiliency\DisabledItems`** 防止崩溃后被 Excel 自动拉黑禁用；（3）在 PE 尾部拼接伪造/窃取的 **`Microsoft Windows Code Signing PCA 2024`** 证书块欺骗轻量静态白名单！

### 实测字节级取证证据
- 反虚拟机 + Excel 禁用项篡改铁证：原生 PE 字符串直接检出 `VirtualBox`、`Microsoft Basic Display`、`Software\Microsoft\Office\%s\Excel\Resiliency\DisabledItems`、`App Paths\EXCEL[.]EXE`。
- 伪造微软证书追加铁证：尾部附带 `Microsoft Windows Code Signing PCA 2024` / `Microsoft Root Certificate Authority 2010` 证书结构（非法追加/验签不通过）。

## 3. 端到端诱骗与执行链条

邮件投递乌语公文附件 `dodatok.xll` -> 诱导受害者双击并在 Excel 加载项警告框点击“启用” -> 绕过沙箱检测并清理 `Resiliency\DisabledItems` -> 原生代码落地运行 `CABINETRAT` 全面控制主机。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对邮件/下载目录来源 `.xll` 实施严格 Authenticode 密码学验签（戳穿伪造追加微软证书）并静态命中 `Resiliency\DisabledItems`+`VirtualBox`；`HSDR` 拦截 `EXCEL.EXE` 加载外部未有效签名 `.xll` 后派生进程或修改 Office 韧性注册表。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — PE/.xll 可打印率 0.229，可见明文限于微软 PKI/CRL 与 office[.]microsoft[.]com 等证书链材料，既无 UI 文案也无行为串，不满足 SG 的文本输入条件。
- **落盘二进制精确校验**：`SHA-256 = d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d69528e2b0680138/d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d.xll)

**实证复核摘要**：样本确为 PE 格式 Excel .xll 加载项且哈希吻合，明文中出现微软 PKI/CRL 与 Office 相关材料，可作为签名链材料的旁证；但反虚拟机、Resiliency 绕过、伪造 PCA 2024 证书等关键断言均超出静态可证边界。

**本地磁盘实测证据锚点**：
- 实测为 MZ/PE 的 .xll（magic 4d5a9000），285,696 字节，SHA-256 与 MD 一致；可打印率 0.229，可见明文含 hxxp://crl[.]microsoft[.]com/... 与 Microsoft Windows Code Signing PCA 2024 的 CRL 路径、hxxp://office[.]microsoft[.]com，方向与 MD 所述微软签名链材料相符。
- binary_string_count=1,558，未见 C2、反虚拟化或乌克兰语文本明文，行为断言需反汇编与沙箱验证。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称反 VirtualBox（basic display 检测）、Excel Resiliency DisabledItems 清除、乌克兰语诱饵文案与追加伪微软 2024 证书，ground_truth 未给出对应可读串，无法静态复核。
- MD 将 SG 列为可解层，但样本为低可打印率原生 PE .xll，缺乏 SG 可消费的文本面；且该载体为原生 DLL 加载项而非 VBA 宏模板。
<!-- CLAUDE_AUDIT_END -->
