# [事件] Apple官方InstalledApplicationListCommand指令规范：流氓MDM绕过沙盒静默枚举目标Mac全量金融与钱包与安全软件清单

* **攻击类型**：高危权限诱导 · 流氓 MDM（移动设备管理）静默应用清单枚举与定向投毒前哨侦察
* **活跃时间与地区**：2026-06（档案整理时间；对应指令支持 iOS 5.0+、iPadOS 5.0+、Mac Catalyst 5.0+、macOS 10.7+、tvOS 10.2+、visionOS 1.1+、watchOS 10.0+，其中 `Identifiers` 与 `ManagedAppsOnly` 支持 macOS 10.15+） · 全球 · 原文为 Apple 官方设备管理（MDM）协议规范文档，未披露具体在野发案数、感染量或涉案金额
* **涉事软件与样本**：涉事平台为 macOS / iOS 等 Apple 设备；涉事 MDM 指令与对象包括 `InstalledApplicationListCommand`、`InstalledApplicationListCommand.Command`（`RequestType: InstalledApplicationList`）及响应对象 `InstalledApplicationListResponse`（含 `InstalledApplicationListItem`）；关键查询参数包括 `Identifiers`（`[string]`）、`Items`（`[string]`，支持 `AdHocCodeSigned`、`AppStoreVendable`、`BetaApp`、`BundleSize`、`DeviceBasedVPP`、`DistributorIdentifier`、`DynamicSize`、`ExternalVersionIdentifier`、`HasUpdateAvailable`、`Identifier`、`Installing`、`IsAppClip`、`IsValidated`、`Name`、`ShortVersion`、`Version`）、`ManagedAppsOnly`（默认 `false`）、`RequestRequiresNetworkTether`（默认 `false`）；常见被定向侦察的目标应用类别包括加密货币桌面钱包（Ledger Live、Exodus、MetaMask）、网银助手、密码管理器（1Password、Bitwarden）、企业 VPN 客户端及 EDR 安全软件（无关联本地恶意样本或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装合法配置诱骗受害者注册流氓 MDM

* **行为序列与强迫交互**：
  1. 攻击者将包含设备信息与已安装应用查询权限（AccessRights）的流氓 MDM 描述文件伪装成“办公配置”或“网络加速器”，诱骗个人 Mac 受害者在系统设置中安装并完成 MDM 注册。
  2. 由于普通用户往往忽略 MDM 描述文件授权细节中关于“查询已安装应用与设备信息”的侦察权限，设备注册后即向攻击者开放静默 MDM 查询接口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：后台下发 `InstalledApplicationList` 指令静默拉取全量应用清单

* **行为序列与强迫交互**：
  1. 设备注册完成后，流氓 MDM 服务端立即在后台下发 `InstalledApplicationListCommand.Command`（`RequestType` 固定为 `InstalledApplicationList`，`RequestRequiresNetworkTether` 默认为 `false`）。
  2. 不同于受沙盒或隐私策略（TCC）限制的普通第三方应用无法随意探测其他应用的安装状态，MDM 服务端在保持 `ManagedAppsOnly` 为默认值 `false` 时（注：在 User Enrollment 用户注册模式下系统会强制将其视为 `true` 仅返回受管应用），可完全无界面提示、免触发 TCC 弹窗地获取目标 Mac 上全部已安装应用的 Bundle Identifier（`Identifier`）、名称（`Name`）、版本号（`ShortVersion`/`Version`）及包体积等信息（注：在 iOS 26 / macOS 26 等后续版本中，若未指定 `Items` 键，系统将省略计算开销较大的字段）。
  3. 攻击者也可通过传入 `Identifiers` 字符串数组，精准点名探测特定高价值软件的 Bundle Identifier 是否存在于目标机器（注：watchOS 独立表端应用需使用其 `watchBundleId`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：识别高价值目标坐标并筛选安全防线盲区

* **行为序列与强迫交互**：
  1. 攻击者解析设备回传的 `InstalledApplicationListResponse` 列表，快速摸清受害者 Mac 上是否安装有加密货币桌面钱包（如 Ledger Live、Exodus、MetaMask）、网银助手、密码管理器（如 1Password、Bitwarden）或企业 VPN 客户端。
  2. 同时，攻击者依据列表中的安全软件标识与版本信息，评估目标机器部署的 EDR/安全防护产品类型及其版本状态，规避已知强检测环境。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：按图索骥投递定制钓鱼弹窗与二阶段窃密载荷

* **行为序列与强迫交互**：
  1. 依托静默侦察所得的精确软件清单与版本号，攻击者针对目标机已安装的特定加密钱包、密码管理器或企业 VPN 客户端，定向推送高仿真的应用更新钓鱼弹窗或专用二阶段窃密载荷，大幅提升凭据与资产收割成功率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [InstalledApplicationListCommand.Command | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/installedapplicationlistcommand/command-data.dictionary)
