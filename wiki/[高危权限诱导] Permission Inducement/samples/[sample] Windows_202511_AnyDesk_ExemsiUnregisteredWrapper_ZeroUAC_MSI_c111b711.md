---
title: "Windows 2025-11 AnyDesk 商业 RMM 无 UAC 二次封装 MSI 2.msi（exemsi.com 未注册打包器 + BZ.ELEVATE_EXECUTABLE=never 实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "AnyDesk-ExemsiWrapper-MSI"
sha256: "c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc"
first_seen: "2025-11-08"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c111b711e6e58fb9\c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc.msi"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc.zip"
parent_page: "[APT] Scattered Spider (Octo Tempest UNC3944) IT服务台语音重置MFA与RMM勒索.md"
attack_surface: ["Windows-Commercial-RMM-Abuse", "Windows-MSI-Wrapper-NoUAC"]
coercion_mechanisms: ["remote-support-anydesk-silent-wrapper"]
evasion_techniques: ["exemsi-unregistered-trial-msi-wrapper", "bz-elevate-executable-never-uac-skip", "arpnorepair-arpnomodify-hidden-install"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2025-11 AnyDesk 商业 RMM 无 UAC 二次封装 MSI 2.msi（exemsi.com 未注册打包器 + BZ.ELEVATE_EXECUTABLE=never 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc` |
| **归档 SHA-256（MalwareBazaar）** | `c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc` |
| **原始文件名 / 类型** | `2.msi` / `msi`（`4,063,232` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `AnyDesk-ExemsiWrapper-MSI` |
| **首次捕获日期 / 情报标签** | `2025-11-08` / `AnyDesk, msi` |
| **本地解包实样路径** | [c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c111b711e6e58fb9/c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c111b711e6e58fb9\c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc.msi`) |
| **本地原始加密归档路径** | [c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc.zip`) |
| **挂载父页面** | [[[APT] Scattered Spider (Octo Tempest UNC3944) IT服务台语音重置MFA与RMM勒索]] |

## 2. 实样深度逆向摘要

2025-11-08 捕获的另一类武器化 **`AnyDesk` 商业 RMM 安装包 `2.msi`**。与第 42 波巴西葡语 `PowerShellScriptLauncher` 型 AnyDesk MSI 不同，本样本直接采用第三方免费试用版 EXE-to-MSI 转换器 **`MSI Wrapper from www.exemsi.com 0.7.0.7`（`Anydesk - UNREGISTERED`）** 包装内置 `BZ.BASENAME=1.exe`，并显式配置 **`BZ.ELEVATE_EXECUTABLE=never`**（跳过提权弹窗）、`ARPNOREPAIR`、`ARPNOMODIFY` 与 `Hidden`，以零门槛低成本方式绕过仅拦截 `.exe` 附件的企业邮件策略。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`msi` / `4,063,232` 字节
- 商业转换器未注册指纹 + 禁用 UAC 参数：`ProductName = Anydesk - UNREGISTERED - Wrapped using MSI Wrapper from www[.]exemsi[.]com`、`BZ.WRAPPED_APPID = AnyDesk`、`BZ.ELEVATE_EXECUTABLE = never`、`BZ.BASENAME = 1.exe`。

## 4. 真实诱导与攻击链还原

绕过企业邮件/浏览器对裸 `AnyDesk.exe` 的限制 -> 投递经 `exemsi.com` 封装的 `2.msi` -> 免 UAC 静默拉起内嵌 `1.exe` 部署 AnyDesk 无人值守远控。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `exemsi.com` 未注册包装器封装 AnyDesk 且配置 `BZ.ELEVATE_EXECUTABLE=never` + `Hidden` 静态标黑；`HSDR` 对非企业官方渠道安装任何 RMM 代理触发强告警。
