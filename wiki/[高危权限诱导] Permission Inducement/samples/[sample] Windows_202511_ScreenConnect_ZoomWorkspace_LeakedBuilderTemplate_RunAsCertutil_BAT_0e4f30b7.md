---
type: sample-analysis
title: "Windows 2025-11 ConnectWise ScreenConnect 假 Zoom 会议客户端 ZoomWorkspace.ClientSetup.bat（残留攻击者构建模板 :: EDIT THIS + RunAs 提权 + IWR/certutil 双通道下载实样）"
track: "高危权限诱导"
platform: "Windows"
family: "ScreenConnect-ZoomTemplate-BAT"
sha256: "0e4f30b737ba230c6f2068edc47e7da75f8814fd63e8674f150b1bf1ff70984e"
sample_date: "2025-11-19"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0e4f30b737ba230c/0e4f30b737ba230c6f2068edc47e7da75f8814fd63e8674f150b1bf1ff70984e.bat"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/0e4f30b737ba230c6f2068edc47e7da75f8814fd63e8674f150b1bf1ff70984e.zip"
parent_page: "[事件] 报税季假冒IRS税务文档预览页诱导点击下载运行预配置ScreenConnect远控.md"
attack_surface: ["Windows-Commercial-RMM-Abuse", "Windows-UAC-Runas-Elevation"]
coercion_mechanisms: ["fake-zoom-workplace-meeting-client-installer-lure"]
evasion_techniques: ["powershell-start-process-runas-self-elevation", "iwr-to-certutil-dual-download-fallback", "silent-msiexec-qn-norestart-rmm-install"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2025-11 ConnectWise ScreenConnect 假 Zoom 会议客户端 ZoomWorkspace.ClientSetup.bat（残留攻击者构建模板 :: EDIT THIS + RunAs 提权 + IWR/certutil 双通道下载实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`ScreenConnect-ZoomTemplate-BAT` | 关联事件页：[[[事件] 报税季假冒IRS税务文档预览页诱导点击下载运行预配置ScreenConnect远控]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `0e4f30b737ba230c6f2068edc47e7da75f8814fd63e8674f150b1bf1ff70984e` |
| **归档 SHA-256（MalwareBazaar）** | `0e4f30b737ba230c6f2068edc47e7da75f8814fd63e8674f150b1bf1ff70984e` |
| **原始样本名 / 格式 / 体积** | `ZoomWorkspace.ClientSetup.bat` / `bat` / `1,787` bytes |
| **捕获时间 / 家族标签** | `2025-11-19` / `ScreenConnect` |
| **本地解压样本路径（永久留存）** | [0e4f30b737ba230c6f2068edc47e7da75f8814fd63e8674f150b1bf1ff70984e.bat](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/0e4f30b737ba230c/0e4f30b737ba230c6f2068edc47e7da75f8814fd63e8674f150b1bf1ff70984e.bat) |
| **本地原始加密归档（永久留存）** | [0e4f30b737ba230c6f2068edc47e7da75f8814fd63e8674f150b1bf1ff70984e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/0e4f30b737ba230c6f2068edc47e7da75f8814fd63e8674f150b1bf1ff70984e.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-11-19 捕获的极具情报价值的 **商业 RMM 武器化黑产模板原件 `ZoomWorkspace.ClientSetup.bat`**（1,787 字节）。脚本甚至原样保留了地下黑产 RMM 工具箱作者写给下游买家的操作指南注释——**`:: ====== EDIT THIS: paste the MSI URL you built in ScreenConnect/Control ======`**！执行时先以 `Start-Process '%~f0' -Verb RunAs` 借“安装 Zoom 会议客户端”话术骗取管理员 UAC 放行，前台打印安抚提示 `Downloading Zoomworkplace...`，后台按 **`Invoke-WebRequest -> certutil` 双通道兜底**从 **`hxxps://eazmilez[.]top/Bin/ScreenConnect[.]ClientSetup[.]msi?e=Access&y=Guest`** 拉取并执行 `msiexec.exe /i ... /qn /norestart`，100% 实证 RMM 武器化已彻底傻瓜化与商品化！

### 实测字节级取证证据
- 黑产傻瓜模板注释 + 伪 Zoom 提示 + 静默装 ScreenConnect 铁证：`:: ====== EDIT THIS: paste the MSI URL you built in ScreenConnect/Control ======`、`SC_MSI_URL=hxxps://eazmilez[.]top/Bin/ScreenConnect[.]ClientSetup[.]msi?e=Access&y=Guest`、`echo Downloading Zoomworkplace...`、`msiexec.exe /i '%MSI%' /qn /norestart`。

## 3. 端到端诱骗与执行链条

以 Zoom 会议客户端异常/升级名义投递 `ZoomWorkspace.ClientSetup.bat` -> 骗取 UAC 管理员提权 -> 双通道下载并全静默安装预配置 `ScreenConnect` 代理 -> 攻击者获得 SYSTEM 级持久远控。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对批处理含 `ScreenConnect.ClientSetup.msi?e=Access` + 伪装 `Zoomworkplace` + `msiexec /qn` 100% 静态判黑；`HSDR` 阻断非企业授权的 `ScreenConnect` MSI 静默安装。
