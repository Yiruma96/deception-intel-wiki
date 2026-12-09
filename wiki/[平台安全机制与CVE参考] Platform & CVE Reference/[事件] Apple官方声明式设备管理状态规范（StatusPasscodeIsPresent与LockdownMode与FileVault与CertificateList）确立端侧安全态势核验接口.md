# [事件] Apple官方声明式设备管理状态规范（StatusPasscodeIsPresent与LockdownMode与FileVault与CertificateList）确立端侧安全态势核验接口

* **攻击类型**：高危权限诱导 / Apple 声明式设备管理（DDM）端侧安全态势核验与恶意证书/防护降级遥测接口规范
* **活跃时间与地区**：全球 · 2026-06 归档收录（Apple Developer 官方文档 `devicemanagement/statuspasscodeispresent`；支持平台版本：`iOS 16.0+`、`iPadOS 16.0+`、`Mac Catalyst 16.0+`、`visionOS 1.1+`、`watchOS 10.0+`）
* **涉事软件与样本**：Apple 官方声明式设备管理状态项规范（无在野恶意样本哈希）；核心安全状态对象包括 `StatusPasscodeIsPresent`（必填布尔属性 `passcode.is-present`）、`StatusPasscodeCompliance`（`passcode.is-compliant`）、`StatusDiskManagementFileVaultEnabled`、`StatusSecurityCertificateList`、`StatusSecurityLockdownMode`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：端侧安全基线削弱与声明式态势上报需求

* **行为序列与强迫交互**：
  1. 在面向 Apple 生态设备的社工诱导与权限降级场景中，攻击者常试图诱导设备用户清除锁屏密码、关闭 FileVault 全盘加密、退出锁定模式（Lockdown Mode）或安装非预期受管证书，以削弱系统防护基线并实施中间人拦截或数据访问。
  2. 为替代传统高延迟的被动轮询模型，Apple 声明式设备管理（Declarative Device Management, DDM）在 `Status items -> Passcode and security items` 分类下定义了标准化的安全状态项接口，使终端可在安全状态发生变更时向管理端同步报告当前安全态势。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：`StatusPasscodeIsPresent` 接口规范与关联安全状态项

* **行为序列与强迫交互**：
  1. **`StatusPasscodeIsPresent`（`object StatusPasscodeIsPresent`）**：适用于 `iOS 16.0+`、`iPadOS 16.0+`、`Mac Catalyst 16.0+`、`visionOS 1.1+` 与 `watchOS 10.0+`，用于上报设备是否已设置密码。其唯一必填属性为布尔型字段 `passcode.is-present`：`true` 表示设备存在密码，`false` 表示未设置密码。
  2. 官方规范明确界定了该字段的信息边界：当设备存在密码时，该状态项**不会**上报密码的具体属性（如密码长度或复杂字符数）；如需核验密码是否满足设备上配置的全部密码策略，管理端必须改用 `StatusPasscodeCompliance`（`passcode.is-compliant`）状态项。
  3. **`StatusPasscodeIsPresent` 注册类型与作用域可用性（Status item availability）**：
     - 受监督注册（Supervised enrollment）：iOS、Shared iPad、visionOS、watchOS；
     - 设备注册（Device enrollment）：iOS、Shared iPad、visionOS；
     - 用户注册（User enrollment）：iOS、Shared iPad、visionOS；
     - 本地注册（Local enrollment）：iOS、Shared iPad、visionOS、watchOS；
     - 系统作用域（System scope）：iOS、Shared iPad、visionOS、watchOS；
     - 用户作用域（User scope）：Shared iPad。
  4. **同组安全态势核验接口（Passcode and security items）**：
     - `object StatusPasscodeCompliance`：上报设备密码是否符合既定安全策略；
     - `object StatusDiskManagementFileVaultEnabled`：上报 macOS FileVault 全盘加密是否处于启用状态；
     - `object StatusSecurityCertificateList`：列出设备当前安装的受管证书清单，用于核验是否存在非预期或未授权受管证书；
     - `object StatusSecurityLockdownMode`：上报设备锁定模式（Lockdown Mode）的启用/关闭状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：状态变更遥测捕获与安全基线核验闭环

* **行为序列与强迫交互**：
  1. 当终端密码状态、密码合规性、FileVault 开关、受管证书列表或 Lockdown Mode 发生变更时，受管设备通过 DDM 状态通道上报对应 JSON 状态对象。
  2. 端侧审计与安全监控平台将 `StatusSecurityCertificateList` 新增未知证书、`StatusDiskManagementFileVaultEnabled` 异常关闭、`StatusSecurityLockdownMode` 降级退出以及 `passcode.is-present` 变为 `false` 作为关键安全基线告警锚点，可在后续窃密或控制环节展开前触发合规核查与风险拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **声明式设备管理状态上报对象与 JSON 载荷结构**：
  * 对象定义：`object StatusPasscodeIsPresent`
  * 必填字段：`passcode.is-present`（`boolean`, Required）
  * 关联安全状态对象：`StatusPasscodeCompliance`、`StatusDiskManagementFileVaultEnabled`、`StatusSecurityCertificateList`、`StatusSecurityLockdownMode`
* **官方 `StatusPasscodeIsPresent` 状态上报 JSON 示例**：
```json
{
    "passcode": {
        "is-present": true
    }
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [StatusPasscodeIsPresent & Security Status Items | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/statuspasscodeispresent)
