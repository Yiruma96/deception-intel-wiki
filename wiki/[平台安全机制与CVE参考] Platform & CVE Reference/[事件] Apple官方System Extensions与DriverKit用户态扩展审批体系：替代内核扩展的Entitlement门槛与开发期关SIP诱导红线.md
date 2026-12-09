# [事件] Apple官方System Extensions与DriverKit用户态扩展审批体系：替代内核扩展的Entitlement门槛与开发期关SIP诱导红线

* **攻击类型**：高危权限诱导 · 假驱动 / 假清理 / 假 VPN 安装包诱导批准未公证系统扩展及重启进入恢复模式关闭 SIP（`csrutil disable`）
* **活跃时间与地区**：2026-12（档案收录时间）；DriverKit 适用 `DriverKit 19.0+`、`iOS 16.0+`、`iPadOS 16.0+`、`Mac Catalyst 16.0+`、`macOS 10.15+`（含 Apple Silicon 与 Intel Mac 及搭载 M 系列芯片的 iPadOS 设备） · 全球；原文未披露具体在野发案数、感染量或涉案金额
* **涉事软件与样本**：正规体系为 Apple `System Extensions`（含 Network Extensions、Endpoint Security）与 `DriverKit` 用户态驱动框架（含 `USBDriverKit`、`HIDDriverKit`、`NetworkingDriverKit`、`PCIDriverKit`、`SerialDriverKit`、`AudioDriverKit`）及专属受限 Entitlement（`com.apple.developer.driverkit`、`com.apple.developer.driverkit.userclient-access`、`com.apple.developer.driverkit.allow-any-userclient-access`、`com.apple.developer.driverkit.communicates-with-drivers`、`com.apple.developer.driverkit.allow-third-party-userclients`）；恶意伪装载体为“外设增强驱动”“免费VPN底层加速引擎”“系统清理内核组件”macOS 假 DMG/PKG 安装包；原文未披露具体在野恶意样本哈希、签名证书/Team ID 或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方技术体系与假安装包投递接触

* **行为序列与强迫交互**：
  1. 根据 Apple 官方架构规范，macOS 将网络扩展（Network Extensions）、端点安全（Endpoint Security）及硬件驱动从高危内核扩展（KEXT）全面迁移至用户态的 `System Extensions` 与 `DriverKit`（以 App Extension 形式随宿主 App 分发），提升系统稳定性与安全性；扩展安装后作用于全系统所有用户，且正式分发必须获得 Apple 官方审批的专属受限 Entitlement。
  2. 攻击者利用普通消费者对硬件驱动与底层组件的认知盲区，在外部渠道投放伪装为“外设增强驱动”“免费VPN底层加速引擎”或“系统清理内核组件”的 macOS 假 DMG 或 PKG 安装包。
  3. 受害者下载并运行上述伪装安装包，触发假安装流程。
* **真实诱骗原话 / 界面文案**：

> **【伪装安装包名称 / 诱导定位文案】**
> * 「外设增强驱动」
> * 「免费VPN底层加速引擎」
> * 「系统清理内核组件」

#### 阶段 2：利用未获审批拦截触发高仿真故障指引页

* **行为序列与强迫交互**：
  1. 由于恶意扩展未获得 Apple 官方审批的 `System Extensions` / `DriverKit` 专属 Entitlement，在 macOS 正常安全检查下无法加载激活。
  2. 假 DMG/PKG 安装器顺势将“因缺乏官方 Entitlement 而被系统拦截”的正常安全阻断包装为技术兼容故障，在端内弹出高仿真的故障指引说明页。
* **真实诱骗原话 / 界面文案**：

> **【假安装器故障指引弹窗文案】**
> * 「由于系统限制，请先重启进入恢复模式执行`csrutil disable`关闭保护，再在系统设置中批准本扩展」

#### 阶段 3：诱导连续放行扩展并教唆进恢复模式关闭 SIP

* **行为序列与强迫交互**：
  1. Apple 官方《Debugging and testing system extensions》明确指出，仅当开发者在本地调试尚未获批的系统扩展时才允许临时关闭系统安全检查（即临时关闭 System Integrity Protection，SIP），面向终端消费者的正式分发软件绝不要求关闭 SIP。
  2. 攻击者反向利用该开发期调试机制，在故障指引页诱导普通用户前往“系统设置 > 隐私与安全性”反复点选允许加载未签名或异常扩展。
  3. 更进一步，安装器教唆用户在终端执行或重启进入 Recovery 恢复模式执行 `csrutil disable` 关闭 SIP，并以此伪称可“绕过系统驱动拦截”。
* **真实诱骗原话 / 界面文案**：

> **【假安装器系统操作诱导文案】**
> * 「关闭SIP」
> * 「csrutil disable」
> * 「强制允许未知系统扩展」
> * 「绕过系统驱动拦截」

#### 阶段 4：防护基线瓦解与全用户级持久化控制

* **行为序列与强迫交互**：
  1. 一旦受害者按引导关闭 SIP 并在“隐私与安全性”中批准恶意扩展，系统核心完整性防线被削弱。
  2. 由于 `System Extensions` 在 macOS 安装后对全系统所有用户生效，攻击者随即借此植入全用户生效的持久化网络劫持或监控组件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DriverKit 用户态架构与受限 Entitlement 体系（Apple 官方对照）**：
  * **核心基类与运行模式**：DriverKit 基于 C++ 框架构建用户态驱动（替代 KEXT），以 App Extension 形式内嵌于宿主 App，在 macOS 上通过 `System Extensions` 框架完成安装与升级，核心服务基类包括 `IOService`、`IODispatchQueue`、`IOUserClient`、`IOUserServer` 及注册表数据类型（`OSArray`、`OSDictionary`、`OSData`、`OSString` 等）。
  * **子框架家族**：`USBDriverKit`、`HIDDriverKit`、`NetworkingDriverKit`、`PCIDriverKit`、`SerialDriverKit`、`AudioDriverKit`。
  * **Apple 审批受限 Entitlement 列表**：
    * `com.apple.developer.driverkit`：允许扩展作为用户态驱动运行。
    * `com.apple.developer.driverkit.userclient-access`：指定允许与其他 DriverKit 服务通信的 macOS 驱动扩展数组。
    * `com.apple.developer.driverkit.allow-any-userclient-access`：决定 macOS 驱动是否接受来自任意应用的 user client 连接。
    * `com.apple.developer.driverkit.communicates-with-drivers`：允许 iPadOS 应用与驱动通信。
    * `com.apple.developer.driverkit.allow-third-party-userclients`：决定 iPadOS 驱动是否接受第三方 user client 调用。
  * **核心鉴真红线**：正式发布的驱动与系统扩展必须持有上述受限 Entitlement 并通过公证流程；任何消费级 DMG/PKG 安装包在安装向导中引导普通用户执行 `csrutil disable` 关闭 SIP，均直接违背 Apple 开发期调试边界。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [System Extensions and DriverKit - Apple Developer](https://developer.apple.com/system-extensions)
  * [DriverKit | Apple Developer Documentation](https://developer.apple.com/documentation/driverkit)
