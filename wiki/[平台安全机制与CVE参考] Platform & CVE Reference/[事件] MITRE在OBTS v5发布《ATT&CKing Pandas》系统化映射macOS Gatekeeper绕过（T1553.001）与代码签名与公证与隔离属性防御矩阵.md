# [事件] MITRE 在 OBTS v5 发布《ATT&CKing Pandas》系统化映射 macOS Gatekeeper 绕过（T1553.001）与代码签名、公证及隔离属性防御矩阵

* **攻击类型**：Discovery（发现）与 Defense Evasion（防御规避）——macOS Gatekeeper 绕过（`T1553.001`）、代码签名（`T1553.002`）、File Quarantine 文件隔离机制规避、资源分叉隐藏工件（`T1564.009`）与应用程序包/安装器操控（`T1546.008`、`T1546.009`、`T1027.009`）
* **活跃时间与地区**：2022 年 Objective by the Sea v5（OBTS v5 2022，MITRE 公开批准文号 `PR_22-00490-7`，由 MITRE macOS & Linux ATT&CK 负责人 Cat Self 主讲） · 全球 macOS 终端防御与在野攻击映射体系 · 原演讲未披露单一汇总发案数或涉案金额
* **涉事软件与样本**：
  * **受映射系统安全防线与组件**：macOS Gatekeeper、Apple 公证（Notarization）、文件隔离（File Quarantine，含 `com.apple.quarantine` 扩展属性及隔离数据库与关联可执行组件）、代码签名（`T1553.002` Code Signing）、XProtect 恶意软件防御机制，以及系统工具 `dns-sd`、`mdfind`
  * **原文映射的在野恶意家族**：`XCSSET`（`S0658`）、`OSX/Shlayer`（`SS0402`）、`OSX_OCEANLOTUS.D`（`S0352`）、`AppleJeus`（`S0584`，引自 CISA 报告）与 `macOS.OSAMiner`（`S1048`，引自 SentinelLABS FADE DEAD 报告）（原演讲幻灯片未披露具体样本包名、签名证书或 SHA-256/MD5 哈希，无关联本地下载样本）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网络服务与屏幕共享权限应用枚举（Discovery）

* **行为序列与强迫交互**：
  1. 在面向 macOS 终端与局域网环境的发现阶段，攻击者执行 mDNS 查询命令 `dns-sd -B _ssh._tcp .`，探测同一网络中对外广播 SSH 服务的其他目标主机（对应 `T1046` Network Service Discovery）。
  2. 在本机信息收集阶段，在野恶意家族如 `XCSSET` 调用 macOS 元数据检索命令 `mdfind`，枚举本机已安装且已知可授予屏幕共享（screen sharing）权限的应用程序列表，以便为后续跨应用权限利用或环境侦察提供目标清单（对应 `T1083` File and Directory Discovery；注：演讲幻灯片注明部分当时处于面向 2022 年 10 月 ATT&CK 版本的草案状态）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：安装器包、内嵌载荷与编译剥离脚本隐藏投递

* **行为序列与强迫交互**：
  1. 在演讲“Application Bundle Manipulation / Evading Pandas in the Wild”专题中，MITRE 结合美国网络安全和基础设施安全局（CISA）报告及 SentinelLABS“FADE DEAD”分析，梳理了针对应用程序包与安装载体的防线绕过技术。
  2. 在野攻击者主要通过三类路径投递与隐蔽执行恶意载荷：依托安装包触发执行（`T1546.008` Installer Packages，代表家族 `AppleJeus` `S0584`）、将恶意组件隐藏打包为内嵌载荷（`T1027.009` Embedded Payloads），以及利用经剥离处理的仅运行态载荷规避常规静态审查（`T1546.009` Stripped Payloads，代表家族 `macOS.OSAMiner` `S1048`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：突破文件隔离、`com.apple.quarantine` 与 Gatekeeper 执行前审查链

* **行为序列与强迫交互**：
  1. 演讲系统刻画了苹果官方预期执行的防御拦截链条（From Gatekeeper to XProtect）：外部来源载荷应依次受控于文件隔离（File Quarantine）、代码签名核验（`T1553.002` Code Signing）、Apple 公证（Notarization）与 XProtect 检测，每一环节均对应特定的系统处理进程与数据存储位置。
  2. 为规避该多级静态与准入审查，在野攻击者围绕 `T1553.001`（Gatekeeper Bypass）针对 File Quarantine 数据库、相关可执行程序与 `com.apple.quarantine` 扩展属性实施规避，演讲直接将 `XCSSET`（`S0658`）、`OSX/Shlayer`（`SS0402`）与 `OSX_OCEANLOTUS.D`（`S0352`）列为突破隔离拦截的在野家族例证，并同步映射 `T1564.009`（Hide Artifacts: Resource Forking）利用资源分叉隐藏恶意工件，从而跳过 Gatekeeper、公证与 XProtect 检查直接落地执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：行为与防御层精确映射及跨平台演进基线梳理

* **行为序列与强迫交互**：
  1. 演讲在收尾阶段重申 ATT&CK 属于社区驱动（Community Driven）的在野对抗知识库，强调“未收录于 ATT&CK 不等于未在野存在（not in ATT&CK != not in the wild）”，并指出在野 macOS 恶意程序呈现出采用跨平台语言编写的明显趋势（Pattern of cross-platform languages）。
  2. 通过把 Apple 预期执行的 Gatekeeper、Notarization、Code Signing、File Quarantine 与 XProtect 各组件的进程和数据位置与在野规避手法逐一对照，为防御方建立可审计的 macOS 端侧检测基线与 Gatekeeper 防线演进参考。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OBTS v5 披露的在野命令行原语与技术映射点**：
  * **发现与枚举命令（`T1046` / `T1083`）**：
    ```bash
    # mDNS 查询广播 SSH 服务的局域网主机（T1046）
    dns-sd -B _ssh._tcp .
    ```
    * `XCSSET` 使用 `mdfind` 枚举本机已知可授予屏幕共享权限的应用程序清单（`T1083`）。
  * **Gatekeeper 与文件隔离对抗面（`T1553.001` / `T1553.002` / `T1564.009`）**：
    * 聚焦 `com.apple.quarantine` 扩展属性、File Quarantine 数据库位置与关联可执行文件，对照 `XCSSET`（`S0658`）、`OSX/Shlayer`（`SS0402`）及 `OSX_OCEANLOTUS.D`（`S0352`）对隔离机制与资源分叉（`T1564.009`）的滥用。
  * **应用程序包与载荷封装映射（`T1546.008` / `T1027.009` / `T1546.009`）**：
    * `AppleJeus`（`S0584`）对应 `T1546.008`（Installer Packages），`macOS.OSAMiner`（`S1048`）对应 `T1546.009`（Stripped Payloads），并与 `T1027.009`（Embedded Payloads）共同构成 macOS 应用包操纵规避视图。（原演讲幻灯片未附样本反汇编源码或文件哈希。）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ATT&CKing Pandas (MITRE ATT&CK macOS Gatekeeper & Quarantine Matrix) - OBTS v5](https://objectivebythesea.org/v5/talks/OBTS_v5_cSelf.pdf)
