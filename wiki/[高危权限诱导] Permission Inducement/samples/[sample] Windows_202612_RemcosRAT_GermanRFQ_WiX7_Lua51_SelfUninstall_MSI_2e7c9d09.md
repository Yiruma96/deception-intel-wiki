---
title: "Windows 2026-12 RemcosRAT 德企询价单 WiX 7.0 MSI（Lua51 侧载 + 隐藏卸载项 + 运行后 msiexec 自我卸载毁迹实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "RemcosRAT-WiX-MSI"
sha256: "2e7c9d094310e14df92a78251b5f1b6adac0ccb6831ef94dfc2a9acd06c8e42f"
first_seen: "2026-12-04"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2e7c9d094310e14d\2e7c9d094310e14df92a78251b5f1b6adac0ccb6831ef94dfc2a9acd06c8e42f.msi"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2e7c9d094310e14df92a78251b5f1b6adac0ccb6831ef94dfc2a9acd06c8e42f.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-MSI-CustomAction-Abuse", "Windows-Lua-Runtime-Sideloading"]
coercion_mechanisms: ["german-b2b-rfq-machinery-pretext", "arpsystemcomponent-invisible-install"]
evasion_techniques: ["wix-toolset-v7-msi-packaging", "arpsystemcomponent-uninstall-hiding", "lua51-dll-script-loader", "self-uninstall-msiexec-x-cleanup"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-12 RemcosRAT 德企询价单 WiX 7.0 MSI（Lua51 侧载 + 隐藏卸载项 + 运行后 msiexec 自我卸载毁迹实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `2e7c9d094310e14df92a78251b5f1b6adac0ccb6831ef94dfc2a9acd06c8e42f` |
| **归档 SHA-256（MalwareBazaar）** | `2e7c9d094310e14df92a78251b5f1b6adac0ccb6831ef94dfc2a9acd06c8e42f` |
| **原始文件名 / 类型** | `Walter Maschinenbau GmbH - Preisanfrage und Mengenliste - 21000053.MSI` / `msi`（`1,085,440` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `RemcosRAT-WiX-MSI` |
| **首次捕获日期 / 情报标签** | `2026-12-04` / `msi, RemcosRAT` |
| **本地解包实样路径** | [2e7c9d094310e14df92a78251b5f1b6adac0ccb6831ef94dfc2a9acd06c8e42f.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2e7c9d094310e14d/2e7c9d094310e14df92a78251b5f1b6adac0ccb6831ef94dfc2a9acd06c8e42f.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2e7c9d094310e14d\2e7c9d094310e14df92a78251b5f1b6adac0ccb6831ef94dfc2a9acd06c8e42f.msi`) |
| **本地原始加密归档路径** | [2e7c9d094310e14df92a78251b5f1b6adac0ccb6831ef94dfc2a9acd06c8e42f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2e7c9d094310e14df92a78251b5f1b6adac0ccb6831ef94dfc2a9acd06c8e42f.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2e7c9d094310e14df92a78251b5f1b6adac0ccb6831ef94dfc2a9acd06c8e42f.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-12-04 实时捕获的针对德国机械制造企业的 B2B 询价单武器化 MSI `Walter Maschinenbau GmbH - Preisanfrage und Mengenliste - 21000053.MSI`（1.08 MB，`RemcosRAT`）。样本采用最新 **`WiX Toolset (7.0.0.0)`** 构建，集中展示三项隐匿对抗手法：（1）设置 **`ARPSYSTEMCOMPONENT`** 令安装记录彻底从 Windows“应用和功能”列表消失；（2）内置 **`lua51.dll`** + 随机白宿主 `hNdwXSZzkS.exe` 侧载加密脚本，并用 CustomAction **`CreateYakuzaFile`** 动态生成随机噪声 `.mui` 文件；（3）在 **`RunApp`** 拉起木马后立刻触发 **`SelfUninstall`（`msiexec.exe /x [ProductCode] /qn /norestart`）** 自我静默卸载 MSI 数据库痕迹！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`msi` / `1,085,440` 字节
- MSI 自我毁迹 CustomAction：`CustomAction` 表实测检出 `CreateYakuzaFile`（`cmd.exe /c ... echo %RANDOM%... > hNdwXSZzkS.mui`）、`RunApp`（`[INSTALLFOLDER]hNdwXSZzkS.EXE [#ScriptFile]`）与 `SelfUninstall`（`msiexec.exe /x [ProductCode] /qn /norestart`）。
- WiX 7.0 + `ARPSYSTEMCOMPONENT` + `ProductName=AZUKAY` + `lua51.dll` 脚本宿主侧载，彻底规避无文件/裸 PE 查杀。

## 4. 真实诱导与攻击链还原

向德企采购人员发送“报价询价单”伪装 MSI -> 诱导双击安装 -> 释放 `lua51.dll` 与脚本宿主至个人文档目录并拉起 RemcosRAT -> 立刻调用 `msiexec /x /qn` 自我卸载以清除安装审计记录。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 解析 MSI `CustomAction` 表即可静态捕获 `cmd.exe` + `ARPSYSTEMCOMPONENT` + `msiexec /x` 自卸载异常组合；`HSDR` 在 `msiexec.exe` 子进程派生 `cmd.exe` 与未知用户目录 EXE 时阻断。
