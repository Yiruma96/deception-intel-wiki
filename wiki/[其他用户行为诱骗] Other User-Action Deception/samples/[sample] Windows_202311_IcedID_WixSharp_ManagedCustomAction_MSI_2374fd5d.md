---
title: "Windows 2023-11 IcedID WixSharp 托管自定义动作 MSI build-100.msi（wxWidgets 界面伪装 + 进程外 .NET CustomAction 实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "IcedID-WixSharp-MSI"
sha256: 2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399
first_seen: "2023-11-29"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2374fd5d049c1b8f\\2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-MSI-Installer-Lure", "Windows-Banking-Loader"]
coercion_mechanisms: ["software-build-installer-disguise"]
evasion_techniques: ["managed-customaction-abuse", "legitimate-gui-binary-blending"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2023-11 IcedID WixSharp 托管自定义动作 MSI build-100.msi（wxWidgets 界面伪装 + 进程外 .NET CustomAction 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399` |
| **归档 SHA-256（MalwareBazaar）** | `2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399` |
| **原始文件名 / 类型** | `build-100.msi` / `msi`（`2,134,016` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `IcedID-WixSharp-MSI` |
| **首次捕获日期 / 情报标签** | `2023-11-29` / `IcedID, msi` |
| **本地解包实样路径** | [2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2374fd5d049c1b8f/2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2374fd5d049c1b8f\2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399.msi`) |
| **本地原始加密归档路径** | [2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2023-11-29 捕获的 2.13 MB **`IcedID`（BokBot）银行木马/勒索前置加载器 MSI** `build-100.msi`。样本采用 **`WixSharp.dll`** 框架打包，借 **`Microsoft.Deployment.WindowsInstaller.dll`** 与进程外托管动作入口 **`zzzzInvokeManagedCustomActionOutOfProcW`** 隐藏恶意执行逻辑，并混入 `wxCalendarCtrl`（wxWidgets C++ GUI 库）合法界面组件混淆静态分析，补齐 `IcedID` 从 OneNote（第 41 波 `4cdab057`）到 WixSharp MSI 的多载体演进拼图。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`msi` / `2,134,016` 字节
- WixSharp .NET 托管 CustomAction 结构：静态提取 `WixSharp.dll`、`CustomAction.config`、`zzzzInvokeManagedCustomActionOutOfProcW` 与 `wxCalendarCtrl` 混合组件。
- 补齐 IcedID 载体演进对照：与本库已收录 `IcedID` OneNote 陷阱（`4cdab057`）并列，展示同一初始访问代理（IAB）在微软封禁宏后向 OneNote 与 WixSharp MSI 的快速迁移。

## 4. 真实诱导与攻击链还原

以软件更新/业务工具安装包诱骗双击 `build-100.msi` -> 借 `zzzzInvokeManagedCustomActionOutOfProcW` 触发托管 .NET 载荷 -> 释放并加载 `IcedID` 窃取银行凭据与企业域控信息。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 对未知来源 `WixSharp` MSI 的托管 `CustomAction` 载荷实施深度提取与启发式告警；`HSDR` 在 `msiexec.exe` 派生 `rundll32`/`regsvr32` 或异常外联时实时拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`low`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含可静态确认的 SG 证据：MSI 容器 printable_ratio=0.0，抽样仅见 <security> 标签，无行为串，按静态边界禁止盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = 2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2374fd5d049c1b8f/2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399.msi)

**实证复核摘要**：该 MSI 属不透明容器，仅元数据层（类型、体积、OLE2 签名）可验证；WixSharp 自定义动作与 IcedID 归因停留在 MD 主张，应在 opaque_binary_behavior_only 边界下改写并交由行为侧佐证。

**本地磁盘实测证据锚点**：
- 实测 OLE2/MSI 复合文档，2,134,016 字节，printable_ratio=0.0，字符串采样仅 5,573 条且以 <security> 标签为主，无可读外联或脚本片段。
- ground_truth 中 urls 为空、has_pwd_input=false，托管自定义动作与银行木马归因均无法静态复核。

**自查纠偏记录（较旧版报告修正项）**：
- MD 的 WixSharp/.NET CustomAction 与 IcedID 归因在 ground_truth 中无任何明文对应证据
- 样本归入 [高危权限诱导] 但实测未见诱导 UI、权限请求或凭证框
<!-- CLAUDE_AUDIT_END -->
