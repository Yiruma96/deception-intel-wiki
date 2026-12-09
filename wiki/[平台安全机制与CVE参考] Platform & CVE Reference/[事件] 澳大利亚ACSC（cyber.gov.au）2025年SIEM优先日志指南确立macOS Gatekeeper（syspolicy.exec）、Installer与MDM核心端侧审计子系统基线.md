# [事件] 澳大利亚ACSC（cyber.gov.au）2025年SIEM优先日志指南确立macOS Gatekeeper（syspolicy.exec）、Installer与MDM核心端侧审计子系统基线

* **攻击类型**：防御审计基线与端侧遥测标准（面向 macOS 平台的未签名侧载、Gatekeeper 绕过、伪造安装器及恶意 MDM 配置下发等高危权限诱导风险）
* **活跃时间与地区**：2025年5月 · 澳大利亚（澳大利亚网络安全中心 ACSC / `cyber.gov.au` 发布，适用于企业级 macOS 终端与 SIEM/SOAR 安全运营架构）
* **涉事软件与样本**：本条目为国家级防御实践指南，无具体涉案恶意样本或 C2；指南第 14 章（Apple MacOS Endpoint Logs）与第 11 章（Mobile Device Management）明确的三类核心 macOS 端侧审计域为 Gatekeeper 执行评估（`Syspolicyd` 策略、`com.apple.syspolicy.exec`）、macOS 安装器与软件更新（`Softwareupdated` 策略、`com.apple.mac.install` 等更新子系统）以及 MDM 设备管理（`Mdmclient` / `com.apple.ManagedClient`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：端侧风险建模与攻击面界定

* **行为序列与强迫交互**：
  1. 本来源并非单起实网受害案例，而是 ACSC 面向安全运维与蓝队发布的《SIEM 优先日志接入实践指南》，用于应对针对企业终端（含 macOS）的恶意应用落地、特权滥用与配置篡改。
  2. 指南要求组织先基于自身威胁模型与风险画像筛选高价值日志源，避免无差别全量入库，并采用“端侧采集集中化 → 按风险优先级接入 SIEM/SOAR”的两阶段架构。
* **真实诱骗原话 / 界面文案**：原文为国家级防御日志基线指南，未披露具体施害方诱骗话术。

#### 阶段 2：安装器与软件更新通道的落地监测

* **行为序列与强迫交互**：
  1. 当攻击者尝试通过伪造安装包、第三方软件更新或异常介质在 macOS 端点投放载荷时，系统安装与更新子系统会产生安装、卸载及权限变更记录。
  2. 指南将 `macOS Installer and Software Update` 列为优先审计类别，要求采集 `com.apple.mac.install` 与 `Softwareupdated` 等核心子系统事件，以识别非预期软件安装与更新链异常。
* **真实诱骗原话 / 界面文案**：原文为国家级防御日志基线指南，未披露具体施害方诱骗话术。

#### 阶段 3：Gatekeeper 策略与 MDM 权限边界校验

* **行为序列与强迫交互**：
  1. 在终端用户遭遇诱导执行未公证二进制或安装受管描述文件时，Gatekeeper 与 MDM 管理代理负责执行代码评估与策略下发。
  2. 指南确立 `Gatekeeper`（`Syspolicyd` / `com.apple.syspolicy.exec`）与 `Mobile Device Management`（`Mdmclient` / `com.apple.ManagedClient`）作为高优先级遥测基线，同时结合证书有效性校验（OCSP）与敏感特权使用（如 `sudo`）审计，覆盖绕过校验与策略篡改行为。
* **真实诱骗原话 / 界面文案**：原文为国家级防御日志基线指南，未披露具体施害方诱骗话术。

#### 阶段 4：端侧威胁检测、溯源与持续响应

* **行为序列与强迫交互**：
  1. 端侧将进程启停、安全配置变更、XProtect 告警及钥匙串访问等关键事件持续上送至 SIEM/SOAR 平台。
  2. 安全团队依托既定正常业务基线关联异常执行、未授权权限跃升与日志清除行为，在窃密或持久化扩散前完成调查与处置。
* **真实诱骗原话 / 界面文案**：原文为国家级防御日志基线指南，未披露具体施害方诱骗话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Priority logs for SIEM ingestion: Practitioner guidance (Apple macOS Endpoint Logs) - ACSC (cyber.gov.au)](https://www.cyber.gov.au/publication/priority-logs-for-siem-ingestion-practitioner-guidance)
