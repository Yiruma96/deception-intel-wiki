# [事件] OSX.FakeFileOpener借虚假安全扫描诱装并注册全文件类型关联弹窗导流清理软件案

* **攻击类型**：高危权限诱导与流氓软件捆绑分发（虚假安全扫描恐吓诱骗 · 滥用 LaunchServices 文档处理器持久化）
* **活跃时间与地区**：2016 年 8 月 · 欧美与全球 macOS 用户
* **涉事软件与样本**：
  * 伪装/捆绑载体：`Advanced Mac Cleaner`（安装包 `amc_rb_mfm1.pkg`）、`Mac File Opener.app`（家族：`OSX.FakeFileOpener`）
  * 关联推广流氓软件（PUP）：`Mac Adware Cleaner` / `Mac Adware Remover`、`Mac Space Reviver`、`Disk Reviver`、`Disk Cleanup Pro`、`Mac Optimizer`
  * 涉事域名：`www.advancedmaccleaner.com`、`macfileopener.com`（`www.macfileopener.org`）
  * 签名证书：`PCVARK software Private Limited`（签署 `Advanced Mac Cleaner` 等）、`Techyutils Software Private Limited`（签署 `Mac File Opener`、`Mac Optimizer` 等；代码复用比对证实二者实为同一运营实体）
  * 样本 SHA-256：`e7af2bd1ea722a1fc6f8012a7472c8e6583406166509135b35ef001827fd55b3`（`Mac File Opener.app`）

---

### 攻击链路完整还原

#### 阶段 1：接触与引流（虚假中毒恐吓落地页）

* **行为序列与强迫交互**：
  1. 攻击者通过跳转或恶意广告将 Mac 用户引导至托管在 `www.advancedmaccleaner.com/mobf/` 下的虚假病毒告警页，页面背景虚化并居中弹出高对比度深色告警框，利用高风险百分比与倒计时制造紧迫感，诱导用户点击绿色按钮安装所谓“安全更新”。
* **真实诱骗原话 / 界面文案**：

> **【虚假安全告警弹窗文案（`www.advancedmaccleaner.com`）】**
> * `"Warning: The last site you visited might have infected your Desktop with virus"`（警告：您上次访问的网站可能已使您的桌面感染病毒）
> * `"Current virus risk: 93%"`（当前病毒风险：93%）
> * `"Click on the button below to install the latest Mac security to remove all the viruses"`（点击下方按钮安装最新 Mac 安全更新以清除所有病毒）
> * `"Your Mac would have critical errors, if you do not remove the viruses within. 4 minutes 07 seconds"`（若未在 4 分 07 秒内清除病毒，您的 Mac 将出现严重错误）
> * `"Install Security Update Now"`（立即安装安全更新）

![阶段 1 实景（报告原图）：Advanced Mac Cleaner 网页端虚假病毒告警弹窗](../../assets/report_screenshots/p1_perm/www-malwarebytes-com-e949ff8939_bd8cb43e.png)

#### 阶段 2：诱导下载与捆绑静默落地

* **行为序列与强迫交互**：
  1. 用户点击绿色按钮后下载安装包 `amc_rb_mfm1.pkg`，界面外观与常规 `Advanced Mac Cleaner` 安装器无异，诱导用户一路点击完成安装。
  2. 安装包除安装主清理软件外，还在用户不易察觉的路径下静默释放 `Mac File Opener.app`。由于该应用携带苹果有效开发者签名（`Techyutils Software Private Limited`），默认 Gatekeeper 策略允许其直接运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：无守护进程驻留与全文件类型关联劫持

* **行为序列与强迫交互**：
  1. `Mac File Opener.app` 不创建登录项（Login Items）、`LaunchAgents` 或 `LaunchDaemons`，从而规避专盯传统自启动持久化的安全监控工具（如 BlockBlock）。
  2. 该应用在自身 `Info.plist` 中声明了 232 种文件扩展名（涵盖常见及冷门格式），将自身注册为 LaunchServices 文档处理器。当系统内缺少对应软件（例如用户双击朋友发来的 `.skp` SketchUp 模型文件）时，macOS 自动将其作为兜底默认程序拉起。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：仿原生错误弹窗诱导跳转与二次流氓软件推销

* **行为序列与强迫交互**：
  1. 用户日后双击无关联程序打开的文件时，`Mac File Opener.app` 被动触发并弹出仿照 macOS 原生“无可用应用程序”样式的对话框，但刻意禁用“选择应用程序”入口，并将原生的“在 App Store 中搜索（Search App Store）”替换为 `Search Web` 按钮。
  2. 用户点击 `Search Web` 后，程序调用系统浏览器打开 `macfileopener.com` 恐吓推广页，宣称文件无法打开系恶意软件导致，诱导用户下载安装 `Mac Adware Remover`、`Mac Space Reviver` 等其他 PCVARK 系流氓清理软件。
* **真实诱骗原话 / 界面文案**：

> **【仿系统文件关联错误弹窗与二次导流话术】**
> * 原生按钮篡改：`Search Web`（替换原系统“Search App Store”按钮，禁用选择本地应用）
> * **【原文转述话术】**：跳转后的 `macfileopener.com` 页面声称该打开错误可能由恶意软件引起，并提供工具诱导用户“run a free scan（运行免费扫描）”，进而捆绑下载更多 PCVARK 清理类软件。

---

### 真实样本静态逆向与代码对抗特征

* **基于 LaunchServices 的被动持久化机制**：样本未配置常驻后台守护进程，而是利用 `Info.plist` 中的 `CFBundleDocumentTypes` 数组批量声明 232 类文件扩展名（如 `7z`、`CFBundleTypeOSTypes: ????`、`CFBundleTypeRole: Viewer`、`LSHandlerRank: Alternate`），以低权限替代处理器身份接管系统未绑定软件的文档打开请求；卸载应用本身即可触发 `lsd` 自动刷新 `LaunchServices` 数据库移除关联。
* **导流分发接口与证书关联归因**：逆向 `-[AppDelegate searchWeb:]` 逻辑可见其拼接多款关联软件名称参数（`Advanced Mac Cleaner`、`Mac Adware Cleaner`、`Mac Space Reviver`、`Disk Reviver`、`Disk Cleanup Pro`）并调用 `NSWorkspace` 打开 `macfileopener.com` 对应扩展名推广路径。跨样本代码比对显示，由 `Techyutils` 签名的 `Mac Optimizer` 与 `PCVARK` 签名的 `Advanced Mac Cleaner` 在代码结构与界面上高度同源，揭示二者实为同一多马甲流氓软件分发生态。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [PCVARK Plays Dirty: Mac File Opener Abuses Document Handlers for Scareware Popups - Malwarebytes Labs](https://www.malwarebytes.com/blog/news/2016/08/pcvark-plays-dirty)
  * [Mac Malware of 2016: OSX/FakeFileOpener LaunchServices Persistence & Fake Popup Analysis - Objective-See](https://objective-see.org/blog/blog_0x16.html)
