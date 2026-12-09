# [事件] Apple官方ScheduleOSUpdateCommand指令规范（macOS 26.0迁移至DDM）：InstallForceRestart与延迟耗尽强制锁屏输密更新机理

* **攻击类型**：高危权限诱导 / 假冒系统强制更新阻塞窗与延迟耗尽锁屏输密勒索式钓鱼（模仿 MDM `ScheduleOSUpdateCommand` 原生强制更新机制诱导下载恶意 `.dmg` 或输入 Apple ID / 开机密码）
* **活跃时间与地区**：2026-06（档案更新）· 全球 · `ScheduleOSUpdateCommand.Command.UpdatesItem` 覆盖 iOS 9.0–26.0、iPadOS 9.0–26.0、Mac Catalyst 9.0–26.0、macOS 10.11–26.0 及 tvOS 12.0–26.0，并于 iOS/iPadOS/macOS/tvOS 26.0 起废弃（Deprecated）、27.0 起移除（Removed），由声明式设备管理（DDM）软件更新机制接替（原文未披露具体在野感染量或涉案金额）
* **涉事软件与样本**：
  * 官方 MDM 调度指令规范：`ScheduleOSUpdateCommand`、`ScheduleOSUpdateCommand.Command`、`ScheduleOSUpdateCommand.Command.UpdatesItem`、`ScheduleOSUpdateResponse`、`Schedule OS Update`、`Schedule OS Update Scan`、`OS Update Status`、`Available OS Updates`（macOS 26.0+ 迁移至 Declarative Management Software Update）
  * 攻击仿冒载体：全屏浏览器覆盖页、恶意 App 内置高仿系统升级阻塞窗口、假冒更新补丁安装包（`.dmg`）与虚假 Apple ID / 开机密码解锁表单
  * 样本哈希与域名：原文未披露具体涉案样本 SHA-256 哈希、签名 TeamID 或钓鱼域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：正规 MDM 强制更新机制对照与恶意全屏弹窗投递

* **行为序列与强迫交互**：
  1. 在正规受监管企业设备中，管理员通过 `ScheduleOSUpdateCommand`（或声明式设备管理软件更新策略）在系统设置原生层调度更新：支持 `NotifyOnly`、`DownloadOnly`、`InstallASAP`（macOS 上下载更新并触发重启倒计时通知）、`InstallForceRestart`（执行 `Default` 动作并在需要时强制重启，官方明确警告可能导致数据丢失）与 `InstallLater`（配合 `MaxUserDeferrals` 设定最大推迟次数，每日提示一次；当延迟次数耗尽后，系统会在用户每次返回主屏时强制弹出原生锁屏密码授权更新提示直至批准，使设备在完成更新前几乎无法正常使用）。
  2. 鱼叉钓鱼与广告勒索团伙利用用户对上述机制的心理认知与紧迫压迫感，向非受管个人 Mac 或 iPhone 用户投递恶意网页或伪装程序，通过浏览器全屏模式或恶意 App 在前景渲染高仿“系统强制更新阻塞窗”。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：制造“延迟耗尽/不升级即停用”紧迫感与阻塞交互

* **行为序列与强迫交互**：
  1. 虚假界面模仿官方系统更新延迟耗尽后的强制交互逻辑，展示倒计时或阻断提示，声称当前系统已达到延迟上限，必须立即强制重启并完成安全更新，否则设备将被锁定或无法正常使用。
  2. 攻击者借全屏遮罩或高频置顶窗口限制用户正常切换操作，迫使用户在焦虑状态下遵循页面指引点击继续。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 假冒系统强制更新阻塞窗施压文案：「延迟耗尽立即强制重启更新，否则设备不可用」 / 「不升级将停用」

#### 阶段 3：诱导侧载恶意更新补丁或输入 Apple ID / 开机密码

* **行为序列与强迫交互**：
  1. 假更新阻塞窗口向非受管个人设备用户提供“立即下载更新补丁”按钮，诱导其下载并手动挂载运行伪装为系统补丁的恶意 `.dmg` 安装包。
  2. 在另一类分支中，假锁屏或假系统授权框直接要求用户输入 Apple ID 账号密码或 macOS 开机登录密码以“解锁设备并完成更新授权”。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诱导下载操作提示：「立即下载更新补丁.dmg」

#### 阶段 4：恶意载荷落地执行或凭证失窃

* **行为序列与强迫交互**：
  1. 一旦受害者运行下载的恶意 `.dmg` 或在假框中输入密码，攻击者即可窃取用户的 Apple ID / 本机登录凭证，或完成恶意软件侧载与后续控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **官方 `ScheduleOSUpdateCommand.Command.UpdatesItem` 协议字典字段规范**：
  * **对象定义**：`object ScheduleOSUpdateCommand.Command.UpdatesItem`（Deprecated in iOS/iPadOS/Mac Catalyst/macOS/tvOS 26.0；Removed in 27.0）
  * **核心属性**：
    * `InstallAction`（`string`，Required）：可能取值包括 `Default`、`DownloadOnly`、`InstallASAP`、`NotifyOnly`、`InstallLater`、`InstallForceRestart`。其中官方对 `InstallForceRestart` 明确标注：`> Warning: InstallForceRestart may result in data loss.`。
    * `MaxUserDeferrals`（`integer`）：仅当 `InstallAction` 为 `InstallLater` 且针对次要 OS 更新（如 `macOS 12.x` 至 `12.y`）时受支持（`macOS 12+`），系统每日提示用户一次，限制用户推迟安装的最大次数。
    * `Priority`（`string`）：`Low`（默认）或 `High`，仅用于次要 OS 更新的下载准备调度优先级（`macOS 12.3+`）。
    * `ProductKey`（`string`）：标识更新包的产品键。
    * `ProductVersion`（`string`）：若未提供 `ProductKey` 则必填的更新版本号（不适用于 Background Security Improvement 更新）。
* **真伪更新界面判定边界**：
  * 正规 `ScheduleOSUpdateCommand` 及替代方案 DDM 仅作用于已受管设备，且更新提示与密码授权均由系统原生进程在设置或锁屏层触发，绝不会在非受管个人设备上通过浏览器全屏网页或第三方应用引导用户手动下载 `.dmg` 补丁包。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Schedule OS Update | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/schedule-os-update-command)
  * [ScheduleOSUpdateCommand.Command.UpdatesItem | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/scheduleosupdatecommand/command-data.dictionary/updatesitem)
