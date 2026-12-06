---
type: sample-analysis
title: "Windows 2025-10 CABINETRAT（首次覆盖 .xll Excel 加载项载体）乌克兰语附件 dodatok.xll（反 VirtualBox + 清除 Excel Resiliency 禁用项 + 追加伪微软 2024 签名实样）"
track: "高危权限诱导"
platform: "Windows"
family: "CABINETRAT-Excel-XLL"
sha256: "d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d"
sample_date: "2025-10-01"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d69528e2b0680138/d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d.xll"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-Excel-XLL-AddIn", "Windows-Native-DLL-RAT"]
coercion_mechanisms: ["ukrainian-dodatok-attachment-excel-addin-enable-lure"]
evasion_techniques: ["xll-native-dll-macro-bypass", "excel-resiliency-disableditems-tampering", "virtualbox-basic-display-antivm", "forged-appended-microsoft-pca-2024-cert"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
