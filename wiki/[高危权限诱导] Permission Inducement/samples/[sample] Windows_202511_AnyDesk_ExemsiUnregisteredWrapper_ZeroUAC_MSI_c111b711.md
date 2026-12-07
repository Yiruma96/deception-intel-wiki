---
title: "Windows 2025-11 AnyDesk 商业 RMM 无 UAC 二次封装 MSI 2.msi（exemsi.com 未注册打包器 + BZ.ELEVATE_EXECUTABLE=never 实样）"
type: sample-analysis
track: 高危权限诱导
platform: Windows
family: "AnyDesk-ExemsiWrapper-MSI"
sha256: c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc
first_seen: "2025-11-08"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c111b711e6e58fb9\\c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[APT] Scattered Spider (Octo Tempest UNC3944) IT服务台语音重置MFA与RMM勒索.md"
attack_surface: ["Windows-Commercial-RMM-Abuse", "Windows-MSI-Wrapper-Install"]
coercion_mechanisms: ["remote-support-anydesk-silent-install"]
evasion_techniques: ["exemsi-unregistered-trial-wrapper", "elevate-executable-never-no-uac-prompt"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[APT] Scattered Spider (Octo Tempest UNC3944) IT服务台语音重置MFA与RMM勒索.md"
deception_subtype: commercial_rmm_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`commercial_rmm_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — MSI 表内明文可见未注册 exemsi 封装器产品名与 BZ[.]ELEVATE_EXECUTABLE=never 等封装配置，属可静态定位的滥用特征，且实测无证书，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c111b711e6e58fb9/c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc.msi)

**实证复核摘要**：实样为未注册 exemsi MSI Wrapper 0.7.0.7 二次封装的 AnyDesk 安装包，MSI 属性表明文配置 BZ[.]ELEVATE_EXECUTABLE=never，可在不触发 UAC 提权请求的情况下以普通权限静默安装。封装器痕迹静态可证，但外层签名状态与内层 AnyDesk 载荷未解包实测，“ARP 隐藏安装”等原 MD 细节缺乏本地字节支撑。

**本地磁盘实测证据锚点**：
- 实测 SHA-256 = c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc，大小 4,063,232 字节，magic d0cf11e0a1b11ae1（OLE/MSI）；
- 字符串见“Anydesk - UNREGISTERED - Wrapped using MSI Wrapper from www[.]exemsi[.]com 0[.]7[.]0[.]7”，ProductName 亦为“Anydesk - UNREGIST[ERED]…”，证实 AnyDesk 被未注册 exemsi 封装器二次打包；
- 封装属性串含 BZ[.]WRAPPED_APPID=AnyDesk、BZ[.]COMPANYNAME=EXEMSI[.]COM、BZ[.]BASENAME=1[.]exe、BZ[.]ELEVATE_EXECUTABLE=never，并残留 C:\ss2\Projects\MsiWrapper\MsiCustomActions\Release\MsiCustomActions[.]pdb 调试路径。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的“arpnorepair-arpnomodify-hidden-install”在 ground_truth 的 bin_beh 中无对应字符串，无法证实；
- BZ[.]ELEVATE_EXECUTABLE=never 表示封装器不请求提权、以普通权限静默安装，并非 UAC 提权绕过，原 MD 的“UAC skip”表述需收敛；
- bin_certs 为空，外层 MSI 签名与内层 AnyDesk 载荷均未经实测验证，分析边界止于封装配置层。
<!-- CLAUDE_AUDIT_END -->
