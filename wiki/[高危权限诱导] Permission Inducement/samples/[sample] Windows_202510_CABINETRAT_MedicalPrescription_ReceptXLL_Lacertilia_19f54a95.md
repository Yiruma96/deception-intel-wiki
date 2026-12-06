---
type: sample-analysis
title: "Windows 2025-10 CABINETRAT 伪造乌语医疗处方 recept_ruslana_nekitenko.xll（医疗民生鱼叉 + lacertilia 变种标记 + Excel Resiliency 绕过实样）"
track: "高危权限诱导"
platform: "Windows"
family: "CABINETRAT-Medical-XLL"
sha256: "19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641"
sample_date: "2025-10-01"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/19f54a95737182ba/19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641.xll"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-Excel-XLL-AddIn", "Windows-Native-DLL-RAT"]
coercion_mechanisms: ["ukrainian-personal-medical-prescription-spearphish-lure"]
evasion_techniques: ["per-target-xll-variant-build", "excel-resiliency-disableditems-tampering", "forged-appended-microsoft-pca-2024-cert"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
