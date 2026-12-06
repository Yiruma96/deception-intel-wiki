---
title: "Windows 2026-12 PureLogsStealer 零 UAC 单用户静默安装 MSI（ALLUSERS=2 + MSIINSTALLPERUSER=1 落地 LocalAppData 实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "PureLogsStealer-MSI"
sha256: "29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca"
first_seen: "2026-12-03"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\29f8fc3a8ee34ff7\29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca.msi"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca.zip"
parent_page: "[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案.md"
attack_surface: ["Windows-MSI-PerUser-NoUAC-Install", "Windows-Browser-Credential-Theft"]
coercion_mechanisms: ["standalone-utility-installer-disguise", "zero-uac-silent-user-install"]
evasion_techniques: ["msiinstallperuser-uac-bypass", "external-dat-encrypted-payload-split", "wix-localappdata-staging"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-12 PureLogsStealer 零 UAC 单用户静默安装 MSI（ALLUSERS=2 + MSIINSTALLPERUSER=1 落地 LocalAppData 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca` |
| **归档 SHA-256（MalwareBazaar）** | `29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca` |
| **原始文件名 / 类型** | `Fpmls_standalone.msi` / `msi`（`399,872` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `PureLogsStealer-MSI` |
| **首次捕获日期 / 情报标签** | `2026-12-03` / `msi, PureLogsStealer` |
| **本地解包实样路径** | [29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/29f8fc3a8ee34ff7/29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\29f8fc3a8ee34ff7\29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca.msi`) |
| **本地原始加密归档路径** | [29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca.zip`) |
| **挂载父页面** | [[[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案]] |

## 2. 实样深度逆向摘要

2026-12-03 实时捕获的 399 KB **`PureLogsStealer` 零 UAC 提示 WiX MSI**（`Fpmls_standalone.msi`）。攻击者特意在 MSI `Property` 表中配置 **`ALLUSERS=2` + `MSIINSTALLPERUSER=1` + `MSIFASTINSTALL=7`**，使安装包无需管理员权限、**完全不弹出 Windows UAC 提权框**即可将伪装启动器 `fpmlsApp_79ce.exe` 与加密窃密体 `fpmlsdata95.dat` 静默写入 `%LocalAppData%\fpmlsapp` 并触发浏览器凭据与加密钱包搜刮。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`msi` / `399,872` 字节
- 零 UAC 单用户安装属性铁证：`Property` 表检出 `ALLUSERS=2`、`MSIINSTALLPERUSER=1`、`INSTALLFOLDER -> LocalAppDataFolderpmlsapp`、`Manufacturer=Fpmls`。
- EXE+DAT 载荷分离：内置 `fpmlsApp_79ce.exe` 与独立加密数据文件 `fpmlsdata95.dat` 绕过单文件 PE 特征查杀。

## 4. 真实诱导与攻击链还原

借工具软件或业务文档诱导双击 `.msi` -> 利用 `MSIINSTALLPERUSER=1` 静默跳过 UAC -> 在 `%LocalAppData%\fpmlsapp` 释放启动器与加密 `.dat` -> 解密运行 `PureLogsStealer` 盗取浏览器保存密码与 Cookie。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对未签名且 `MSIINSTALLPERUSER=1` + 随机短伪造 `Manufacturer` + 同目录释放 `.exe`+`.dat` 的 MSI 静态判黑；`HSDR` 在 `msiexec.exe` 向 `%LocalAppData%` 落地未签名 EXE 并读取 Chromium `Login Data` 时阻断。
