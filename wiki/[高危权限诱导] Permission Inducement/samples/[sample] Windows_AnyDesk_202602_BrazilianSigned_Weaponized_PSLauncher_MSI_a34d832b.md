---
title: "Windows 2026-02 巴西葡语签名 AnyDesk 武器化 MSI（内置 PowerShellScriptLauncher.dll 提权执行脚本实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "Windows"
family: "AnyDesk-Weaponized-MSI"
sha256: "a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c"
first_seen: "2026-02-13"
source_pool: "live_malwarebazaar"
parent_event: "[APT] 朝鲜关联DeceptiveDevelopment针对自由职业开发者诱跑求职项目部署InvisibleFerret并静默下发正版AnyDesk远控Mac案.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a34d832b104926cc\a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c.msi"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c.zip"
attack_surface: ["Windows-Weaponized-RMM-MSI", "Windows-CustomAction-PowerShell"]
coercion_mechanisms: ["brazilian-portuguese-software-patch-wizard-lure", "valid-signature-trust-abuse"]
evasion_techniques: ["advanced-installer-powershellscriptlauncher-dll", "restart-elevated-uac-abuse", "commercial-anydesk-bundling"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# Windows 2026-02 巴西葡语签名 AnyDesk 武器化 MSI（内置 PowerShellScriptLauncher.dll 提权执行脚本实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c` |
| **原始交付文件名 / 归档** | `4cd54f.msi` |
| **归属家族 / 赛道** | `AnyDesk-Weaponized-MSI` / **高危权限诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-02-13`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `6,781,440` 字节 |
| **本地落盘路径（永久留存）** | [a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a34d832b104926cc/a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c.msi) |
| **本地归档路径** | [a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c.zip) |
| **父级事件档案** | [[[APT] 朝鲜关联DeceptiveDevelopment针对自由职业开发者诱跑求职项目部署InvisibleFerret并静默下发正版AnyDesk远控Mac案]] |

## 2. 核心发现摘要

2026-02-13 捕获的 **6.62 MB 巴西葡萄牙语带签名武器化 `AnyDesk` 安装包** `4cd54f.msi`（`a34d832b`，同日配对 `77d58900`）。不同于纯官方 `AnyDesk` 安装器，该样本借 Advanced Installer 重新封装打包，在安装界面以葡萄牙语提示 `Bem vindo ao [ProductName] Patch [Wizard]`，底层直接嵌入 **`PowerShellScriptLauncher.dll`**（PDB 路径 `C:\JobRelease\win\Release\custact\x86\PowerShellScriptLauncher.pdb`）并注册 **`RunPowerShellScript`、`RunPowerShellFileScript` 与 `RestartElevated`** 自定义动作，在安装正版 `AnyDesk` 的同时自动提权执行隐藏 PowerShell 脚本配置无人值守密码与回传 AnyDesk ID！

## 3. 逆向与静态结构实证

- 武器化 RMM 重打包铁证：MSI 同时包含 `AnyDesk` 主体、葡萄牙语补丁向导文案及 Advanced Installer 自定义动作 `PowerShellScriptLauncher.dll` / `RunPowerShellScript` / `RunPowerShellFileScript`（配对变种 `77d58900` 更显式含 `I_RestartElevated`），实证黑产将合法 RMM 改装为“一键静默设密并回传 ID”的自动化接管安装包。
- 携带有效数字签名（`signed` 标签），规避未签名警告。

## 4. 完整诱导与攻击链还原

以巴西税务/银行客服远程协助补丁向导诱骗运行 6.62 MB 签名 MSI -> 自动请求提权安装 `AnyDesk` -> `PowerShellScriptLauncher.dll` 后台执行自定义脚本设置固定无人值守口令并上报本机 AnyDesk 连接码 -> 攻击者随时免确认远程操控电脑盗转网银。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Windows-Weaponized-RMM-MSI`, `Windows-CustomAction-PowerShell`
- **诱导心理机制**：`brazilian-portuguese-software-patch-wizard-lure`, `valid-signature-trust-abuse`
- **对抗逃逸特征**：`advanced-installer-powershellscriptlauncher-dll`, `restart-elevated-uac-abuse`, `commercial-anydesk-bundling`
- **分层落地判定**：`SG` 针对重打包携带 `AnyDesk` 且同时嵌入 `PowerShellScriptLauncher.dll` / `RunPowerShellScript` 的非 AnyDesk 官方签名 MSI 100% 判黑；`HSDR` 在 `msiexec.exe` 安装 RMM 期间执行 PowerShell 写入 `service.conf` 或回传本机 ID 时立即阻断；`3B-Agent` 结合客服远程协助场景预警。
