---
type: sample-analysis
title: "Windows 2025-09 Latrodectus 伪装 adobe conceptor 安装包 3009_.msi（SSL.com 时间戳 + Intel igfxSDK.exe 侧载 wtsapi32/version.dll + 伪装 Run\onedrive + 域控探测实样）"
track: "高危权限诱导"
platform: "Windows"
family: "Latrodectus-IgfxSideload-MSI"
sha256: "dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701"
sample_date: "2025-09-30"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/dd62428e997903e9/dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701.msi"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701.zip"
parent_page: "[事件] Latrodectus加载器借版权投诉云链接投递初始访问木马.md"
attack_surface: ["Windows-MSI-Signed-Loader", "Windows-DLL-Sideloading"]
coercion_mechanisms: ["forged-adobe-conceptor-copyright-or-doc-installer-lure"]
evasion_techniques: ["sslcom-timestamped-advanced-installer-msi", "intel-igfxsdk-wtsapi32-version-dll-sideloading", "fake-onedrive-run-key-persistence", "ad-getdomaincontrollername-recon"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2025-09 Latrodectus 伪装 adobe conceptor 安装包 3009_.msi（SSL.com 时间戳 + Intel igfxSDK.exe 侧载 wtsapi32/version.dll + 伪装 Run\onedrive + 域控探测实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`Latrodectus-IgfxSideload-MSI` | 关联事件页：[[[事件] Latrodectus加载器借版权投诉云链接投递初始访问木马]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701` |
| **归档 SHA-256（MalwareBazaar）** | `dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701` |
| **原始样本名 / 格式 / 体积** | `3009_.msi` / `msi` / `2,257,920` bytes |
| **捕获时间 / 家族标签** | `2025-09-30` / `Latrodectus` |
| **本地解压样本路径（永久留存）** | [dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/dd62428e997903e9/dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701.msi) |
| **本地原始加密归档（永久留存）** | [dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-09-30 捕获的 `IcedID` 继任顶流勒索初始访问加载器 **`Latrodectus`** 武器化 MSI `3009_.msi`（2.25 MB，采用 `Advanced Installer` 构建并附 `SSL.com-timeStamping-I-RSA-R1` 时间戳）。深度拆解 MSI 表项揭示其高度成熟的企业级潜伏设计：（1）伪造厂商 **`Manufacturer=INCOMMMON`** 与产品名 **`ProductName=adobe conceptor`** 蹭 Adobe 品牌信任；（2）静默提取白签名 Intel 显卡组件 **`igfxSDK.exe`** 并排投放恶意 **`wtsapi32.dll` / `version.dll`** 实施经典白加黑 DLL 侧载；（3）将启动项伪装为微软网盘 **`SOFTWARE\Microsoft\Windows\CurrentVersion\Run\onedrive -> [AppDataFolder]instance\igfx.exe`**；（4）内置 `GetDomainControllerName` 主动侦测主机是否处于高价值企业 Active Directory 域环境！

### 实测字节级取证证据
- MSI 数据库全链铁证：`Manufacturer=INCOMMMON`、`ProductName=adobe conceptor`、`igfxSDK[.]exe` + `wtsapi32[.]dll` + `version[.]dll`、`Run\onedrive -> [AppDataFolder]instance\igfx[.]exe`、`GetDomainControllerName`、`SSL[.]com-timeStamping-I-RSA-R1`。

## 3. 端到端诱骗与执行链条

借版权投诉/发票邮件链接诱骗下载安装 `3009_.msi` -> 落地 Intel `igfxSDK.exe` 与恶意 `wtsapi32.dll`/`version.dll` 并写入伪 `Run\onedrive` 启动项 -> 探测企业 AD 域控并建立 `Latrodectus` 持久化远控。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 MSI 同时包含非 Adobe 厂商的 `adobe*` 产品名 + `igfxSDK.exe` 捆绑 `wtsapi32.dll`/`version.dll` + 写伪 `Run\onedrive` 100% 静态判黑；`HSDR` 拦截 `%AppData%\instance\igfx.exe` 加载同目录未签名系统同名 DLL。
