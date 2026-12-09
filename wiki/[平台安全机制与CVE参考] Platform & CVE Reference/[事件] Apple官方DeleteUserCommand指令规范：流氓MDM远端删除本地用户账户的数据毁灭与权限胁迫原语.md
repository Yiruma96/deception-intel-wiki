# [事件] Apple官方DeleteUserCommand指令规范：流氓MDM远端删除本地用户账户的数据毁灭与权限胁迫原语

* **攻击类型**：高危权限诱导 · 恶意 MDM 描述文件诱导注册与远端删除本地用户账户（数据毁灭与权限胁迫原语）
* **活跃时间与地区**：2026-06 归档（指令规范支持 iOS 9.3+ / iPadOS 9.3+ / Mac Catalyst 9.3+ / macOS 10.13+） · 全球 · 无具体发案量、感染量或涉案金额披露（属官方 MDM 指令安全风险解析）
* **涉事软件与样本**：Apple 官方 MDM 指令对象 `DeleteUserCommand`（必填属性：`Command` [`DeleteUserCommand.Command`]、`CommandUUID` [`string`]；关联响应对象 `DeleteUserResponse`）；关联 MDM 指令与机制：`User List`（`UserListCommand`）、`Handling NotNow status responses`（macOS 电池 Power Nap 睡眠态豁免立即执行机制）；无具体恶意样本包名、开发者、C2 或 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱导个人或企业设备注册流氓 MDM 描述文件

* **行为序列与强迫交互**：
  1. 攻击者以虚假软件授权激活、虚假远程办公接入配置等名义，诱导受害者在个人或受控 Mac（macOS 10.13+）或 iOS/iPadOS（9.3+）设备上下载并打开恶意 MDM 描述文件。
  2. 受害者在系统设置中批准安装该描述文件后，恶意 MDM 服务端即取得目标设备的远端设备管理控制权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：远端枚举本地用户账户信息

* **行为序列与强迫交互**：
  1. 设备接入恶意 MDM 控制后，攻击者可利用 MDM 用户管理查询能力（如 `User List` / `UserListCommand`）远程获取目标 Mac 上的本地管理员与普通用户账户列表。
  2. 通过排查本地账户结构，攻击者确定待胁迫或清理的目标用户账户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：睡眠态豁免下发 `DeleteUserCommand` 远程删号

* **行为序列与强迫交互**：
  1. 当受害者拒绝配合勒索要求或试图离线合盖自救时，恶意 MDM 服务端构造并下发 `DeleteUserCommand`（包含必填字段 `Command` 字典 `DeleteUserCommand.Command` 与 `CommandUUID` 唯一指令标识符）。
  2. 结合 Apple 官方《Handling NotNow status responses》规范中关于 macOS 电池 Power Nap 睡眠态的豁免机制，即便目标 Mac 处于电池睡眠状态，`DeleteUserCommand` 仍可获得豁免并立即执行，无需额外触碰用户文件目录访问权限即可直接删除设备上指定的本地用户账户及其关联个人数据。
  3. 执行完成后，设备向服务端回传 `DeleteUserResponse` 响应结果。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：端侧审批前强阻断与风险警示边界

* **行为序列与强迫交互**：
  1. 一旦未知来源的 MDM 描述文件在系统设置完成批准，设备账户及整机控制权即面临旁落风险，后续用户本地操作难以对抗 MDM 通道下发的特权指令。
  2. 端侧防线需在 MDM 描述文件落地及系统设置注册审批前对未知来源 MDM 载荷实施强阻断，并向用户明确提示远端删除本地账户、锁机与擦除数据等权限风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DeleteUserCommand | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/deleteusercommand)
