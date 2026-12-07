---
type: sample-analysis
title: "Windows 2025-10 CABINETRAT 伪造乌语医疗处方 recept_ruslana_nekitenko.xll（医疗民生鱼叉 + lacertilia 变种标记 + Excel Resiliency 绕过实样）"
track: 其他用户行为诱骗
platform: Windows
family: "CABINETRAT-Medical-XLL"
sha256: 19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641
sample_date: "2025-10-01"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/19f54a95737182ba/19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641.xll"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Excel-XLL-AddIn", "Native-DLL-RAT"]
coercion_mechanisms: ["ukrainian-medical-prescription-lure"]
evasion_techniques: ["xll-native-macro-bypass", "per-target-variant-build"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: office_macro_or_template
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2025-10 CABINETRAT 伪造乌语医疗处方 recept_ruslana_nekitenko.xll（医疗民生鱼叉 + lacertilia 变种标记 + Excel Resiliency 绕过实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`CABINETRAT-Medical-XLL` | 关联事件页：[[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641` |
| **归档 SHA-256（MalwareBazaar）** | `19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641` |
| **原始样本名 / 格式 / 体积** | `recept_ruslana_nekitenko.xll` / `xll` / `289,280` bytes |
| **捕获时间 / 家族标签** | `2025-10-01` / `CABINETRAT` |
| **本地解压样本路径（永久留存）** | [19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641.xll](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/19f54a95737182ba/19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641.xll) |
| **本地原始加密归档（永久留存）** | [19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-10-01 与 `dodatok.xll` 同日现身的 **`CABINETRAT` 定向医疗处方鱼叉变种 `recept_ruslana_nekitenko.xll`（289 KB，乌语意为“鲁斯兰·内基坚科的医疗处方”）**。与通用“附件”诱饵不同，该样本使用具体个人姓名的医疗单据实施高情感紧迫度精准诱骗，文件体积（289,280 字节 vs 285,696 字节）与内嵌专属构建标记 **`lacertilia`** 均独立变异，再次印证 `.xll` 武器化投递已支持按单个目标/场景自动化定制编译并复用 `Excel\Resiliency\DisabledItems` 持久对抗与伪造微软 2024 PCA 证书填充技术。

### 实测字节级取证证据
- 定向构建差异实证：内嵌独有标记字符串 `lacertilia`（289,280 字节），同享 `VirtualBox`、`Microsoft Basic Display`、`Excel\Resiliency\DisabledItems` 与追加伪 `Microsoft Windows Code Signing PCA 2024` 证书块。

## 3. 端到端诱骗与执行链条

以个人姓名命名的医疗处方 `recept_ruslana_nekitenko.xll` 诱骗目标在 Excel 中启用加载项 -> 原生 DLL 绕过反沙箱并清理禁用项 -> 植入 `CABINETRAT` 后门。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 通过 PE 密码学验签失败+`Resiliency\DisabledItems`+`VirtualBox` 跨构建聚类覆盖整个 `CABINETRAT` `.xll` 家族；`HSDR` 强制管控非受信任路径 `.xll` 加载。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — PE/.xll 可打印率 0.228，可见明文限于微软 PKI/CRL 与 Office 相关串，无诱饵文案或行为文本，不能作为 SG 输入。
- **落盘二进制精确校验**：`SHA-256 = 19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/19f54a95737182ba/19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641.xll)

**实证复核摘要**：样本为 PE 格式 Excel .xll 且哈希吻合，二进制中可见微软 PKI/CRL 证书链材料，但乌克兰语医疗处方诱饵与 lacertilia 变种标记未在静态字节中出现，需更深的逆向与沙箱验证。

**本地磁盘实测证据锚点**：
- 实测为 MZ/PE 的 .xll（magic 4d5a9000），289,280 字节，SHA-256 与 MD 一致；可打印率 0.228，可见明文含 hxxp://www[.]microsoft[.]com/pkiops/... 中的 Microsoft Windows Code Signing PCA 2024 路径等 PKI/CRL 材料。
- binary_string_count=1,541，未见医疗处方诱饵、C2 或反虚拟化明文，行为层仍需动态与反汇编验证。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 lacertilia 变种标记与乌克兰语医疗处方诱饵文本，ground_truth 未显示对应明文串。
- MD 的反 VirtualBox、Excel Resiliency 绕过与逐目标构建等断言，无法由现有 1,541 条二进制串及 PE 头信息复核。
<!-- CLAUDE_AUDIT_END -->
