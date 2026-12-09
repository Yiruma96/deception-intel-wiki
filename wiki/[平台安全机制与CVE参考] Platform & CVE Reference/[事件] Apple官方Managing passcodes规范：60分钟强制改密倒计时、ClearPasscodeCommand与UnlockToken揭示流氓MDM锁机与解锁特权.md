# [事件] Apple官方Managing passcodes规范：60分钟强制改密倒计时、ClearPasscodeCommand与UnlockToken揭示流氓MDM锁机与解锁特权

* **攻击类型**：高危权限诱导（Permission Inducement） · MDM 锁屏密码策略强迫更改、远端密码清除与解锁令牌特权机制解析
* **活跃时间与地区**：2026-06（档案收录） · 全球 · Apple 官方设备管理规范（未披露具体发案量或涉案金额）
* **涉事软件与样本**：涉及 Apple 设备管理（Device Management / MDM）机制、密码策略描述文件（Passcode Policy Profile）、密码合规查询命令 `SecurityInfoCommand`、远端清密命令 `ClearPasscodeCommand`、令牌更新消息 `TokenUpdate` 与请求 `TokenUpdateRequest`、密码学解锁包 `UnlockToken` 及 MDM 载荷功能项 `Device Lock`（无具体恶意样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱骗安装含 `Device Lock` 特权的 MDM 描述文件

* **行为序列与强迫交互**：
  1. 在流氓 MDM 诱骗场景中，攻击者常以虚假企业福利、盗版应用签名或网络工具配置为幌子，诱导个人 iOS 或 macOS 设备用户下载并批准安装声明了 `Device Lock` 功能的 MDM 配置描述文件。
  2. 一旦个人设备完成该 MDM 描述文件安装，管理服务端即获得设备密码策略下发与锁屏密码管控的底层能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：`TokenUpdate` 回传等效主密码的 `UnlockToken`

* **行为序列与强迫交互**：
  1. 根据 Apple 官方《Managing passcodes》规范，若 MDM 载荷中指定了 `Device Lock` 功能，设备在安装描述文件后向管理服务发送的 `TokenUpdate` 消息中会自动包含一个 `UnlockToken` 数据值。
  2. `UnlockToken` 本质上是一个能够使设备得以解锁的密码学数据包（cryptographic package）；Apple 官方明确要求管理方将其视为等效于设备主密码（primary passcode）的高敏凭据加以保护，并规定服务端如需构造清除密码请求，可通过发送 `TokenUpdateRequest` 命令获取目标设备的 `UnlockToken`。
  3. 个人设备一旦误装包含 `Device Lock` 权限的流氓 MDM 描述文件，相当于在注册完成瞬间即将设备级解锁凭据交予攻击者服务端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：无交互推送苛刻密码策略与 60 分钟锁死全应用倒计时

* **行为序列与强迫交互**：
  1. 设备管理服务可在**无需用户交互**（without user interaction）的情况下，向受管设备推送包含密码策略或变更既有策略的描述文件（例如要求用户更改密码以满足更严苛的复杂度规则），并可通过 `SecurityInfoCommand` 查询用户是否已完成合规改密。
  2. 强改密策略生效后，系统立即启动 **60 分钟倒计时**（grace period）：在宽限期内，每当用户返回主屏幕（Home screen）时，系统都会弹出更改密码提示，但用户尚可关闭提示并继续正常操作。
  3. **60 分钟宽限期结束后，设备进入强制锁定执行状态——用户必须按要求更改密码，否则将无法启动设备上的任何应用程序，包括系统内置应用程序。** 在恶意 MDM 场景中，攻击者可借助这一无需确认的强制策略推送机制，直接制造整机应用无法启动的紧急状态以实施胁迫或勒索。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：构造 `ClearPasscodeCommand` 远端清密与禁用 Data Protection

* **行为序列与强迫交互**：
  1. 掌握 `UnlockToken` 后，MDM 服务端可随时向设备发送 `ClearPasscodeCommand` 以远端清除设备锁屏密码（官方原设用途包括用户遗忘密码、团队设备翻新或成员离职等场景）。
  2. Apple 官方明确警示：清除受管设备的锁屏密码会直接损害设备安全——一方面使任何人均可在无需密码的情况下访问设备，另一方面会**禁用数据保护（Data Protection）功能**；因此绝不可向丢失设备发送 `ClearPasscodeCommand`，且发送前必须确保设备已由组织成员物理持有。
  3. 在恶意流氓 MDM 接管场景中，攻击者握有 `ClearPasscodeCommand` 与高强度改密锁机双侧原语，既可配合物理窃取或同伙作案抹除锁屏密码与数据保护屏障，也可借强制改密或锁机手段实施远端敲诈。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Managing passcodes | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/managing-passcodes)
