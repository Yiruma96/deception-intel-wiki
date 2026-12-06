---
title: "Windows 2024-10 Mekotio（首次入库拉美桌面银行覆盖木马）PowerShell 投放器 172.104.150.66.ps1（随机目录持久化实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "Mekotio-LATAM-Banker"
sha256: "66d759c91948effc1d28df8606d3c8e97df5eb135392562ab455bc2ce5d4eab1"
first_seen: "2024-10-30"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\66d759c91948effc\66d759c91948effc1d28df8606d3c8e97df5eb135392562ab455bc2ce5d4eab1.ps1"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\66d759c91948effc1d28df8606d3c8e97df5eb135392562ab455bc2ce5d4eab1.zip"
parent_page: "[事件] Bizarro 拉美欧洲70家银行全屏遮罩与比特币剪贴板劫持桌面木马.md"
attack_surface: ["Windows-PowerShell-Banker-Dropper", "Desktop-Bank-Overlay-Credential-Phishing"]
coercion_mechanisms: ["tax-or-invoice-lure-post-click-ps1"]
evasion_techniques: ["randomized-alphanumeric-install-path-generator", "portuguese-arquivados3-payload-staging", "split-registry-run-key-persistence"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2024-10 Mekotio（首次入库拉美桌面银行覆盖木马）PowerShell 投放器 172.104.150.66.ps1（随机目录持久化实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `66d759c91948effc1d28df8606d3c8e97df5eb135392562ab455bc2ce5d4eab1` |
| **归档 SHA-256（MalwareBazaar）** | `66d759c91948effc1d28df8606d3c8e97df5eb135392562ab455bc2ce5d4eab1` |
| **原始文件名 / 类型** | `172.104.150.66.ps1` / `ps1`（`10,678` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `Mekotio-LATAM-Banker` |
| **首次捕获日期 / 情报标签** | `2024-10-30` / `LATAMAirlines, Mekotio, ps1` |
| **本地解包实样路径** | [66d759c91948effc1d28df8606d3c8e97df5eb135392562ab455bc2ce5d4eab1.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/66d759c91948effc/66d759c91948effc1d28df8606d3c8e97df5eb135392562ab455bc2ce5d4eab1.ps1) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\66d759c91948effc\66d759c91948effc1d28df8606d3c8e97df5eb135392562ab455bc2ce5d4eab1.ps1`) |
| **本地原始加密归档路径** | [66d759c91948effc1d28df8606d3c8e97df5eb135392562ab455bc2ce5d4eab1.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/66d759c91948effc1d28df8606d3c8e97df5eb135392562ab455bc2ce5d4eab1.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\66d759c91948effc1d28df8606d3c8e97df5eb135392562ab455bc2ce5d4eab1.zip`) |
| **挂载父页面** | [[[事件] Bizarro 拉美欧洲70家银行全屏遮罩与比特币剪贴板劫持桌面木马]] |

## 2. 实样深度逆向摘要

2024-10-30 捕获的 **全库首例拉美/伊比利亚著名桌面银行木马 `Mekotio`（与 `Grandoreiro`/`Guildma`/`Mispadu` 并称拉美银行覆盖四巨头）** 10.6 KB PowerShell 投放器（`172.104.150.66.ps1`）。脚本动态生成随机大小写字母数字路径，从葡语路径 **`hxxp://$httpServerAddress/arquivados3/$GqklAmVc8z`** 拉取带压缩的 `Mekotio` 载荷，并以拼接注册表键名写入 `Set-ItemProperty` 开机自启，专攻巴西、智利、墨西哥与西班牙网银的桌面全屏弹窗钓鱼与比特币剪贴板篡改。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`ps1` / `10,678` 字节
- **文件头魔数**：`0x66756e63`
- **提取网络指标（已去活）**：`hxxp://$httpServerAddress/arquivados3/$GqklAmVc8z`
- 葡语拉美银行木马路径指纹：`/arquivados3/` + 随机名生成函数 `PtV0gzDzDt` + 拼接式 `Set-ItemProperty` 注册表持久化。

## 4. 真实诱导与攻击链还原

由拉美假税务/电子发票邮件附件触发 `Mekotio` PS1 -> 生成随机目录下载解压主程序并写注册表自启 -> 检测银行域名弹出高仿全屏弹窗套取网银密码与安全卡坐标。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 静态命中随机字符目录生成 + 远程拉取归档 + 拆分注册表启动项；`HSDR` 与 `page-tagger` 协同拦截桌面假银行覆盖框。
