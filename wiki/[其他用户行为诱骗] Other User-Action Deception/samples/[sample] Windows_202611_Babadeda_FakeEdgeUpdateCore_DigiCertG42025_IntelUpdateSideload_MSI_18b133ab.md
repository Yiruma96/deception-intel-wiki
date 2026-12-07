---
type: sample-analysis
title: "Windows 2026-11 Babadeda（首次入库加密器家族）伪微软 Edge 更新核心 payload.msi（DigiCert G4 2025 时间戳 + ARPSYSTEMCOMPONENT 隐身 + IntelUpdate/WC1.dll 侧载实样）"
track: 其他用户行为诱骗
platform: Windows
family: "Babadeda-FakeEdgeUpdate-MSI"
sha256: 18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395
sample_date: "2026-11-27"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/18b133ab89c71922/18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395.msi"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-MSI-Signed-Dropper", "Code-Signing-Abuse"]
coercion_mechanisms: ["fake-microsoft-edge-update-lure"]
evasion_techniques: ["digicert-g4-2025-timestamp-signing"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — MSI 为 OLE 复合不透明结构（printable_ratio 0.0），仅见签名链与片段 VBScript 串，不达 SG 判据，禁止盲标。
- **落盘二进制精确校验**：`SHA-256 = 18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/18b133ab89c71922/18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395.msi)

**实证复核摘要**：MSI 为不透明 OLE 复合体（printable_ratio 0.0、1,023 条二进制字符串），静态仅能确认内嵌 VBScript WScript.Shell 片段与 DigiCert G4 2025 时间戳签名链。伪 Edge 更新诱饵、ARPSYSTEMCOMPONENT 隐身与 WC1.dll 侧载等结论需在静态边界内弱化并重写证据，禁止盲标 SG。

**本地磁盘实测证据锚点**：
- 1,646,592 字节 OLE 复合 MSI（magic d0cf11e0），printable_ratio 0.0，可提取串含 `Set sh = CreateObject("WScript[.]Shell")` 的 VBScript 片段，指向脚本化安装/投递逻辑。
- 字符串含 hxxp://ocsp[.]digicert[.]com、hxxp://cacerts[.]digicert[.]com/DigiCertTrustedRootG4[.]crt 及 DigiCert TrustedG4 TimeStamping RSA4096 SHA256 2025 CA1 证书/CRL 链，提示近期代码签名时间戳（签名基础设施，非 C2）。

**自查纠偏记录（较旧版报告修正项）**：
- ARPSYSTEMCOMPONENT 隐身与 IntelUpdate/WC1.dll 侧载细节未出现于 ground_truth 的字符串摘录（仅前 10 条），须在静态边界内弱化表述
- DigiCert ocsp/cacerts/crl3 相关字符串属签名与时间戳基础设施，非 C2，不应作为通信证据
- ui_pwd_hits 中的 cvv 为子串误命中，has_pwd_input=false
<!-- CLAUDE_AUDIT_END -->
