---
type: sample-analysis
title: "Windows 2026-11 Babadeda（首次入库加密器家族）伪微软 Edge 更新核心 payload.msi（DigiCert G4 2025 时间戳 + ARPSYSTEMCOMPONENT 隐身 + IntelUpdate/WC1.dll 侧载实样）"
track: "高危权限诱导"
platform: "Windows"
family: "Babadeda-FakeEdgeUpdate-MSI"
sha256: "18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395"
sample_date: "2026-11-27"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/18b133ab89c71922/18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395.msi"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-MSI-Signed-Crypter", "Windows-DLL-Sideloading"]
coercion_mechanisms: ["forged-microsoft-edge-update-core-installer-lure"]
evasion_techniques: ["digicert-trusted-root-g4-2025-timestamping", "arpsystemcomponent-1-uninstall-hiding", "intelupdate-wc1-dll-sideloading"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-11 Babadeda（首次入库加密器家族）伪微软 Edge 更新核心 payload.msi（DigiCert G4 2025 时间戳 + ARPSYSTEMCOMPONENT 隐身 + IntelUpdate/WC1.dll 侧载实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`Babadeda-FakeEdgeUpdate-MSI` | 关联事件页：[[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395` |
| **归档 SHA-256（MalwareBazaar）** | `18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395` |
| **原始样本名 / 格式 / 体积** | `payload.msi` / `msi` / `1,646,592` bytes |
| **捕获时间 / 家族标签** | `2026-11-27` / `Babadeda` |
| **本地解压样本路径（永久留存）** | [18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/18b133ab89c71922/18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395.msi) |
| **本地原始加密归档（永久留存）** | [18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-27 实时捕获的 **全库首例知名 Web3/链游/多家族商业加密器 `Babadeda` 武器化安装包 `payload.msi`**（1.64 MB）。该 MSI 极具迷惑性：附带 **`DigiCert Trusted Root G4 TimeStamping RSA4096 SHA256 2025 CA1`** 完整时间戳链，将产品名称伪装为 **`Microsoft Edge Update Core`** 并强制写入 **`ARPSYSTEMCOMPONENT=1`** 使自身彻底消失在 Windows“添加或删除程序”控制面板列表中；静默将 **`IntelUpdate.exe`、`IntelMaintenance.dll`、`WC1.dll`、`IR1.exe`** 解压至 `%LocalAppData%\Microsoft\EdgeUpdate` 后，触发自定义动作 `LaunchBot` / `LaunchVbs` / `LaunchEdgeCA`（`sh.Run """" & d & "IntelUpdate.exe"""", 0, False`）完成无窗驻留与远控/窃密加载！

### 实测字节级取证证据
- 伪 Edge 核心 + 控制面板隐身 + DigiCert 2025 时间戳铁证：`ProductName=Microsoft Edge Update Core`、`ARPSYSTEMCOMPONENT=1`、`IntelUpdate[.]exe` + `IntelMaintenance[.]dll` + `WC1[.]dll`、`LaunchBot` / `LaunchVbs`、`DigiCert Trusted G4 TimeStamping RSA4096 SHA256 2025 CA1`。

## 3. 端到端诱骗与执行链条

以浏览器/加密工具更新诱骗安装 `payload.msi` -> 借 DigiCert 时间戳与伪 Edge 元数据绕过初审并隐身于控制面板 -> 释放 `IntelUpdate.exe`+`WC1.dll` 并经 `LaunchBot` 静默执行 `Babadeda` 加密载荷。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 MSI 含 `ARPSYSTEMCOMPONENT=1` + 伪 `Microsoft Edge Update Core` + 自定义动作 `LaunchBot` 100% 静态判黑；`HSDR` 阻断 `msiexec.exe` 释放至 `%LocalAppData%\Microsoft\EdgeUpdate` 后由 VBS 静默拉起未知可执行体。
