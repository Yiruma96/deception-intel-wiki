# [事件] Apple官方RestartDeviceCommand指令规范：流氓MDM远端强制重启触发明文密码登录态与未生效配置强制落地

* **攻击类型**：高危权限诱导 · 流氓 MDM 远端强制重启与未生效配置强制落地
* **活跃时间与地区**：2026-06 收录分析（指令适用 iOS 10.3+、iPadOS 10.3+、Mac Catalyst 10.3+、macOS 10.13+、tvOS 10.2+；部分内核缓存与通知控制键适用 macOS 11+ / macOS 11.4+） · 全球 · 官方指令规范分析（原文未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：涉事 MDM 指令对象为 `RestartDeviceCommand.Command`（`RequestType` 为 `RestartDevice`），关联配置与系统机制涉及 `InstallProfileCommand`、`FDEFileVault`、`LoginWindowScripts`、`LoginHook`、`RebuildKernelCache`、`KextPaths` 及 `SecurityInfoResponse.SecurityInfo`（`BootstrapTokenAllowedForAuthentication`）；原文未披露具体在野恶意 MDM 域名、样本哈希或签名证书

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：后台静默推送需重启生效的高危配置

* **行为序列与强迫交互**：
  1. 流氓 MDM 通过 `InstallProfileCommand` 在后台向受骗注册的 macOS 设备静默推送需要系统重启才能彻底生效的高危配置描述文件。
  2. 此类配置包括强制下次登录启用 FileVault（`FDEFileVault`）、`LoginWindowScripts` 或特定系统扩展/内核扩展（`KextPaths`）驱动配置等。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：下发远端强制重启指令跳过用户等待

* **行为序列与强迫交互**：
  1. 攻击者不等待受害者自然重启设备，而是紧接向受管设备下发 `RestartDeviceCommand.Command`（`RequestType: RestartDevice`）。
  2. 在默认 `NotifyUser` 为 `false` 时，系统立即执行远端强制重启（且设备在 Power Nap 睡眠态下仍会放行执行）；即便设置 `NotifyUser` 为 `true`，当设备停留在 `loginwindow` 且无已登录用户时，系统仍会触发强制重启。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：强制落地恶意策略并退出快捷解锁状态

* **行为序列与强迫交互**：
  1. 若指令同时开启 `RebuildKernelCache: true`（macOS 11+），系统会在重启过程中重建内核缓存并将指定 `KextPaths` 或已发现的内核扩展加入辅助内核缓存；当 `BootstrapTokenAllowedForAuthentication` 为 `true` 时，设备在执行该命令前会向 MDM 服务端请求 Bootstrap Token。
  2. 重启完成后，`LoginHook`、强制加密策略等未生效配置即刻激活，同时 macOS 强制退出 Touch ID 自动解锁快捷态，要求用户必须手动输入明文开机登录密码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：明文密码敏感窗口与底层控制收割

* **行为序列与强迫交互**：
  1. 攻击者借由非用户主动发起、非系统更新触发的突发重启，在端侧人为制造“重启后必须明文输入开机登录密码”的敏感交互窗口。
  2. 结合已强制落地的系统扩展、登录脚本或强制加密策略，流氓 MDM 得以完成对目标设备的持久化控制与凭据收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **指令字典属性与系统版本约束（Apple 官方 `RestartDeviceCommand.Command` 规范）**：
  * 支持系统：`iOS 10.3+`、`iPadOS 10.3+`、`Mac Catalyst 10.3+`、`macOS 10.13+`、`tvOS 10.2+`。
  * `RequestType`（`string`，必填）：固定值 `RestartDevice`。
  * `NotifyUser`（`boolean`，macOS 11.4+，默认 `false`）：设为 `true` 时仅通知用户自行选择时间重启（用户可忽略，且不重发指令不再提示）；仅当设备处于 `loginwindow` 且无登录用户时才会强制重启。设为 `false` 则直接强制立即重启。
  * `RebuildKernelCache`（`boolean`，macOS 11+，默认 `false`）：设为 `true` 时在重启期间重建内核缓存；若 `SecurityInfoResponse.SecurityInfo` 中 `BootstrapTokenAllowedForAuthentication` 为 `true`，设备执行前向 MDM 服务器请求 Bootstrap Token。
  * `KextPaths`（`[string]`，macOS 11+）：当 `RebuildKernelCache` 为 `true` 时，指定自上次内核缓存重建后需加入辅助内核缓存的 kext 路径列表；缺省时仅纳入此前已发现的 kexts。
  * `RequestRequiresNetworkTether`（`boolean`，默认 `false`）：设为 `true` 时要求设备处于网络共享绑定状态方可执行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [RestartDeviceCommand.Command | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/restartdevicecommand/command-data.dictionary)
