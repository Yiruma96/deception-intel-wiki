# [事件] Apple官方ClearPasscodeCommand指令规范：流氓MDM远端清空锁屏密码并连带禁用硬件Data Protection保护

* **攻击类型**：高危设备管理权限滥用（恶意 MDM 移动设备管理描述文件诱导安装、`ClearPasscodeCommand` 远端清除设备锁屏密码与连带禁用硬件 `Data Protection` 加密保护）
* **活跃时间与地区**：2026 年 12 月 7 日（当前 Apple Developer 官方文档发布/页面时间戳，指令规范自 `iOS 4.0+`、`iPadOS 4.0+`、`Mac Catalyst 4.0+`、`visionOS 1.1+`、`watchOS 10.0+` 起持续生效） · 全球 Apple 受管终端 · 官方接口文档未披露在野具体发案数、感染量或涉案金额
* **涉事软件与样本**：涉及平台为 iOS（`4.0+`）、iPadOS（`4.0+`）、Mac Catalyst（`4.0+`）、visionOS（`1.1+`）与 watchOS（`10.0+`）；核心协议对象与指令原语为 Apple Device Management 中的 `ClearPasscodeCommand`（`ClearPasscodeCommand.Command` 字典、`CommandUUID` 字符串、`ClearPasscodeResponse` 响应对象，关联机制包括设备入网回传的 `UnlockToken`、*Managing passcodes* 规范、*Handling NotNow status responses* 状态处理及同属设备安全控制集的 `DeviceLock` / `EraseDevice` 指令）；官方文档未披露具体在野恶意 `.mobileconfig` 包名、开发者、TeamID、钓鱼域名或文件哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装高可信描述文件引流

* **行为序列与强迫交互**：
  1. 本条目依据 Apple Developer 官方设备管理文档 *ClearPasscodeCommand* 梳理 `ClearPasscodeCommand` 指令规范在流氓 MDM 诱导与物理设备窃密链条中的高危滥用面；Apple 官方文档为协议规范说明，未收录在野具体钓鱼网站、伪装话术原文或分发域名。
  2. 在流氓 MDM 诱导场景下，攻击者通常将包含设备锁屏与密码管理权限的恶意 MDM 注册描述文件伪装为企业合规认证、应用内测解锁、网络加速或安全认证证书，诱骗目标用户在个人或高敏设备上下载并进入系统设置确认安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导完成恶意 MDM 注册并收割 UnlockToken

* **行为序列与强迫交互**：
  1. 受害者在系统设置中多步点击安装并信任来路不明的 MDM 描述文件后，受控终端向攻击者控制的 MDM 服务端完成注册登记。
  2. 根据 Apple *Managing passcodes* 与设备管理协议机制，设备在入网及受管期间会向 MDM 服务端回传用于清除锁屏密码的关键凭据 `UnlockToken`；攻击者后台提前留存该 `UnlockToken`，为后续随时剥离设备锁屏防线保留远端控制口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：下发 ClearPasscodeCommand 剥离锁屏防线

* **行为序列与强迫交互**：
  1. 当攻击者进入物理接触目标设备或实施定向窃密的窗口期时，无需获知受害者设置的锁屏密码，也无需在设备端触发交互弹窗，即可直接由恶意 MDM 服务端构造并下发 `ClearPasscodeCommand` 指令（携带必需的 `Command` 字典即 `ClearPasscodeCommand.Command` 与唯一指令标识 `CommandUUID` 字符串，并结合前期留存的 `UnlockToken` 鉴权）。
  2. 依据 Apple Developer 官方规范，该指令在 `iOS 4.0+`、`iPadOS 4.0+`、`Mac Catalyst 4.0+`、`visionOS 1.1+` 及 `watchOS 10.0+` 上均受支持；设备执行完成后通过 `ClearPasscodeResponse` 向服务端回传处理结果（若处于特定锁定或忙状态则按 *Handling NotNow status responses* 机制延迟重试）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：硬件 Data Protection 失效与无密窃密收割

* **行为序列与强迫交互**：
  1. 根据 Apple 官方 *Managing passcodes* 的机制说明，一旦 `ClearPasscodeCommand` 生效并将设备锁屏密码（passcode）清空，设备不仅允许任何物理接触者无密码直接解锁进入系统，还会同步禁用依赖用户锁屏口令派生密钥保护的硬件 `Data Protection` 加密保护层。
  2. 至此，流氓 MDM 的危害从常规的远程锁定勒索进一步升级为物理侧无密解锁窃密跳板，攻击者可直接访问并导出本地敏感聊天记录、照片、备忘录及企业机密数据；因此在描述文件安装前识别并拦截非本人所属组织申请设备锁屏与密码清除权限的配置，是端侧阻断该链路的关键边界。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ClearPasscodeCommand | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/clearpasscodecommand)
