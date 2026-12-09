# [事件] Apple官方Handling NotNow status responses规范：macOS电池Power Nap睡眠态仍立即放行删用户与锁机与抹盘与激活锁绕过指令

* **攻击类型**：高危权限诱导 · 流氓 MDM 远程指令调度豁免机制滥用（睡眠态锁机/抹盘/删账户）
* **活跃时间与地区**：2026-06（规范梳理归档） · 全球（适用于 macOS 与 iOS 设备管理协议）
* **涉事软件与样本**：Apple MDM `NotNow` 状态响应调度机制及 macOS 电池 Power Nap 睡眠态九类豁免指令：`DeleteUserCommand`、`DeviceLockCommand`、`EraseDeviceCommand`、`RestartDeviceCommand`、`ShutDownDeviceCommand`、`UserListCommand`、`ActivationLockBypassCodeCommand`、`ClearActivationLockBypassCodeCommand`、`UnlockUserAccountCommand`（另附受限延后指令示例 `InstallProfile`、`RemoveProfile`、`InstalledApplicationList`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱骗终端注册流氓 MDM 并进入休眠窗口

* **行为序列与强迫交互**：
  1. 受害者在日常使用期间受社会工程学诱导（如伪装为办公工具或网络加速器的配置描述文件），将个人 Mac 设备注册至攻击者控制的恶意 MDM 服务端。
  2. 当受害者结束工作、合上 MacBook 并使其脱离外接电源、仅依靠电池供电进入 macOS Power Nap 睡眠状态时，设备表面处于休眠待机状态，但仍可维持基础 MDM 推送唤醒与轮询通信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：规避常规 `NotNow` 暂缓策略，精准投递高危豁免指令

* **行为序列与强迫交互**：
  1. 依据 Apple 官方《Handling NotNow status responses》规范，在正常情况下当 macOS 设备处于特定受限状态（例如首次开机解锁前、用户钥匙串锁定期间接收用户通道的 `InstallProfile`/`RemoveProfile`、登录阻塞期间执行 `InstalledApplicationList` 等耗时请求，或处于电池供电的 Power Nap 睡眠态）时，设备会对常规管理指令返回 `NotNow` 状态并拒绝立即执行，待条件恢复后再自动向服务端轮询。
  2. 然而该规范在 macOS 电池供电 Power Nap 条件下明确划定了九类**不返回 `NotNow`、即刻放行执行**的豁免指令清单：`DeleteUserCommand`（删除本地用户）、`DeviceLockCommand`（远程锁定设备）、`EraseDeviceCommand`（远程抹除设备）、`RestartDeviceCommand`（重启设备）、`ShutDownDeviceCommand`（关机）、`UserListCommand`（枚举用户列表）、`ActivationLockBypassCodeCommand`（获取激活锁绕过码）、`ClearActivationLockBypassCodeCommand`（清除激活锁绕过码）及 `UnlockUserAccountCommand`（解锁用户账户）。
  3. 攻击者趁受害者夜间离线休息的时段，向处于 Power Nap 状态的受控 Mac 推送上述豁免指令（如先读取 `ActivationLockBypassCodeCommand` 或 `UserListCommand`，随后下发 `DeleteUserCommand`、`DeviceLockCommand` 或 `EraseDeviceCommand`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：睡眠态秒级执行破坏性指令，导致次日锁死或数据清空

* **行为序列与强迫交互**：
  1. 目标 Mac 在电池供电的 Power Nap 状态下无需等待用户唤醒或重新解锁，即刻执行流氓 MDM 下发的高危豁免指令。
  2. 此外，规范指明若服务端在收到 `NotNow` 后继续在同一连接上发送新指令并获得非 `NotNow` 响应，设备将不会自动发起后续轮询（需再次发送推送通知触发重连）；攻击者可直接串联执行高危豁免指令完成收割。
  3. 受害者次日开盖唤醒设备时，终端已被远程锁定、本地用户账户被删除、全盘数据被抹除或激活锁绕过码已被提取，沦为勒索或彻底丧失设备控制权的既成事实。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Handling NotNow status responses | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/handling-notnow-status-responses)
