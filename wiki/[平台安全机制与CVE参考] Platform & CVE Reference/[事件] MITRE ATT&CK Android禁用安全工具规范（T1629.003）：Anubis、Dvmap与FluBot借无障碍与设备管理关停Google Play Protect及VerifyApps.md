# [事件] MITRE ATT&CK Android禁用安全工具规范（T1629.003）：Anubis、Dvmap与FluBot借无障碍与设备管理关停Google Play Protect及VerifyApps

* **攻击类型**：防御削弱——禁用或修改安全工具（MITRE ATT&CK Mobile `T1629.003`：`Impair Defenses: Disable or Modify Tools`，所属战术 `Defense Evasion`，母技术 `T1629`，战术类型 `Post-Adversary Device Access`）——在 Android 设备获取设备管理器权限、无障碍服务权限或系统漏洞 Root 提权后，关停 `Google Play Protect`（`VerifyApps`）、移除已安装杀毒软件、探测反垃圾来电应用、禁用 `SecurityLogAgent` 或篡改 SELinux 强制模式，干扰安全工具的扫描与上报能力
* **活跃时间与地区**：MITRE ATT&CK `T1629.003` 条目创建于 2022 年 4 月 1 日，最后修订于 2025 年 10 月 24 日（版本 `1.1`） · 全球 Android 终端（参考文献涉及美国、西班牙、澳大利亚、波兰、印度、日本、韩国及欧洲多国通报行动，含 2022 年 6 月欧洲刑警组织对 `FluBot` 的执法打击行动） · 共收录 **13 个在野恶意软件与战役实例（Procedure Examples）**
* **涉事软件与样本**：
  * **涉事恶意家族与威胁战役（共 13 项）**：
    * `AbstractEmu`（`S1061`，可禁用 Play Protect）
    * `Android/SpyAgent`（`S1214`，尝试探测反垃圾来电拦截应用）
    * `Anubis`（`S0422`，可修改管理员设置并禁用 Play Protect）
    * `BRATA`（`S1094`，可移除已安装杀毒应用并禁用 Google Play Protect）
    * `C0033` 战役（`PROMETHIUM` 使用 `StrongPity` 在 Root 设备上修改权限并尝试禁用 `SecurityLogAgent` 应用）
    * `Cerberus`（`S0480`，禁用 Google Play Protect 以免日后被发现与删除）
    * `Chameleon`（`S1083`，具备禁用 Google Play Protect 的能力）
    * `Drinik`（`S1054`，可利用无障碍服务禁用 Google Play Protect）
    * `Dvmap`（`S0420`，可关闭 `VerifyApps`，且仅通过命令而非界面授予设备管理员权限）
    * `FluBot`（`S1067`，可禁用 Google Play Protect 以规避检测）
    * `Mandrake`（`S0485`，可禁用 Play Protect）
    * `SpyC23`（`S1195`，已实测禁用 Play Protect）
    * `Zen`（`S0494`，可修改 SELinux 强制执行模式）
  * **受攻击安全机制与系统组件**：`Google Play Protect`、`VerifyApps`、设备已安装杀毒软件（antivirus applications）、反垃圾/防骚扰来电应用（anti-spam call applications）、`SecurityLogAgent`、Android 设备管理员配置（Device Administrator）、Android 无障碍服务（Accessibility Services）、`SELinux` 强制策略、受保护系统文件与安全工具本地控制结构
  * **具体包名、哈希与 C2 指标**：本条目为 MITRE ATT&CK 技术规范，原文未逐一列出各样本独立包名、C2 域名或文件哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：设备落地并获取设备管理、无障碍或 Root 提权控制面

* **行为序列与强迫交互**：
  1. 恶意 Android 应用在设备上获得初始执行环境后，为避免其恶意工具及后续活动遭到端侧扫描与上报检测，着手建立用于破坏安全防护的权限基础。
  2. 根据 MITRE `T1629.003` 规范，攻击者通常依赖三类高危控制路径：
     * **滥用设备管理员权限（Device Administrator Permissions）**：如 `Anubis`（`S0422`）获取并修改管理员设置；`Dvmap`（`S0420`）则更进一步，直接仅通过后台命令（via commands only）而非用户界面弹窗完成设备管理员授权；
     * **滥用无障碍服务（Accessibility Services）**：如 `Drinik`（`S1054`）借已授予的无障碍权限接管界面交互以操作安全设置；
     * **利用系统漏洞获取 Root 权限**：如 `PROMETHIUM` 在 `C0033` 战役中借助 `StrongPity` 在已 Root 设备上直接修改系统级权限，而 `Zen`（`S0494`）借助高权限干预内核安全策略。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：识别本机在运安全防护与反骚扰软件

* **行为序列与强迫交互**：
  1. 在直接发起关停或卸载操作前，部分恶意软件会先对设备内已部署的安全工具与反制应用进行探测识别，评估拦截风险：
     * `Android/SpyAgent`（`S1214`）会主动尝试探测设备上是否存在**反垃圾来电拦截应用（anti-spam call applications）**；
     * 其余具备防御削弱能力的银行木马亦会锁定系统内置安全组件（`Google Play Protect` / `VerifyApps`）及第三方已安装杀毒应用包名列表（对应检测规范 `$SecurityToolPackageList$`）作为后续清理或停用目标。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：停用 Google Play Protect（VerifyApps）与卸载本机杀毒软件

* **行为序列与强迫交互**：
  1. 恶意程序随后对 Android 原生应用安全查杀防线 `Google Play Protect`（底层组件名 `VerifyApps`）以及第三方杀毒工具执行停用、改配置或卸载清理：
     * **无障碍/界面与权限协同关停 Play Protect**：`AbstractEmu`（`S1061`）、`Anubis`（`S0422`）、`Cerberus`（`S0480`）、`Chameleon`（`S1083`）、`Drinik`（`S1054`，明确使用无障碍服务）、`FluBot`（`S1067`）、`Mandrake`（`S0485`）与 `SpyC23`（`S1195`）均具备禁用 `Google Play Protect` 的能力，借此防止木马在未来运行期间被云端或端侧查杀发现与删除；
     * **命令行直接关停 `VerifyApps`**：`Dvmap`（`S0420`）可直接关闭 `VerifyApps` 校验机制；
     * **强制移除第三方杀软**：`BRATA`（`S1094`）不仅禁用 `Google Play Protect`，还会直接**卸载移除设备上已安装的杀毒应用程序**（remove installed antivirus applications）。
  2. 在通用实现层面，恶意应用可通过调用包管理器操作（禁用组件、清除应用数据、发起卸载请求）或篡改系统设置，定向瘫痪安全工具包的正常运转。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：篡改系统安全策略（SELinux）、安全日志组件与防护配置文件

* **行为序列与强迫交互**：
  1. 对于已取得 Root 或系统级修改能力的恶意软件，攻击面进一步延伸至保护系统文件与安全工具本地控制结构：
     * **禁用安全日志代理**：在 `C0033` 行动中，`PROMETHIUM` 使用 `StrongPity` 在 Root 设备上修改权限并尝试禁用 `SecurityLogAgent` 应用，切断系统安全审计与异常上报通道；
     * **削弱强制访问控制**：`Zen`（`S0494`）直接修改设备的 `SELinux` 强制执行模式（SELinux enforcement mode），从内核策略层放宽对恶意进程的约束；
     * **篡改本地配置与控制结构**：向已部署安全工具的受保护配置文件或本地控制结构执行写入与修改，从持久层干扰其扫描或报告功能。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **MITRE 规范检测策略（`DET0693` / `AN1806`：Detection of Disable or Modify Tools）**：
  * **证据采集原则**：针对 Android 平台，应结合已记录的管理状态、网络与审查证据进行检测；将状态查询视为周期性观测而非纯实时事件，严禁仅凭管理状态单独推断未观测到的 API 调用、文件/进程活动或载荷内容。
  * **三类核心关联检测面**：
    1. **应用权限状态审查（Android Enterprise DPC / Application Vetting）**：调用 `DevicePolicyManager.getPermissionGrantState()` 并对 `PackageManager` 清单及申请权限开展审计；
    2. **文件系统写与篡改轨迹（Application Vetting / Forensic Acquisition）**：通过动态文件系统追踪或采集应用容器/文件系统取证产物，捕获应用向已部署安全工具的**受保护配置文件或本地控制结构**写入或修改的动作；
    3. **系统包管理与设置 API 执行（Application Vetting / Instrumented Dynamic Analysis）**：通过动态 API 与运行时追踪，识别应用针对安全工具包列表（`IN $SecurityToolPackageList$`）发起的**包管理器操作（禁用组件 `disable component`、清除数据 `clear data`、请求卸载 `request uninstall`）**或系统设置修改行为。
  * **告警判定**：当观测序列或状态变更与设备/应用基线、已批准管理策略或预期用户工作流不一致时触发告警。
* **官方缓解措施矩阵（MITRE ATT&CK Mitigations）**：
  * `M1010`（Deploy Compromised Device Detection Method）：部署受损设备检测机制，移动安全软件通常可识别设备是否已 Root 或越狱并提示用户采取处置措施；
  * `M1001`（Security Updates）：及时安装安全更新，修补可能被恶意软件利用以获取 Root 权限的系统漏洞；
  * `M1004`（System Partition Integrity）：启用系统分区完整性保护机制（如 `Verified Boot`），检测针对受保护系统文件的未授权篡改；
  * `M1011`（User Guidance）：开展用户安全教育，向用户普及设备 Root 或越狱带来的安全风险。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Impair Defenses: Disable or Modify Tools, Sub-technique T1629.003 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1629/003)
