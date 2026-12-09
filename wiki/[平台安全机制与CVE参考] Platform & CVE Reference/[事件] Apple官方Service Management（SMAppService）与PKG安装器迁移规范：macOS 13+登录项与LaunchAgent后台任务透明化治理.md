# [事件] Apple官方Service Management（SMAppService）与PKG安装器迁移规范：macOS 13+登录项与LaunchAgent后台任务透明化治理

* **攻击类型**：高危权限诱导 · 假 PKG/DMG 安装器挂载引导诱导用户放行「未知开发者后台项目」以持久化 `LaunchAgent` / 登录项
* **活跃时间与地区**：2026-12（归档披露时间，Apple `SMAppService` 与相关 PKG 迁移规范适用于 `macOS 13.0+` / `Xcode 15.0+`） · 全球 · 权威来源为 Apple 官方 API 与示例代码文档（并结合原有归档中提及的在野窃密木马对抗场景），未披露具体涉案发案数、感染量或涉案金额
* **涉事软件与样本**：涉事官方框架与示例工程包括 `Service Management`（`SMAppService`）、`SMAppService.agent(plistName:)`、`SMAppService.daemon(plistName:)`、`SMAppServiceSampleCode`、`SampleLaunchAgent`、`SMAppServiceSamplePackage`（`SMAppServiceSample.pkg`）、`com.xpc.example.agent.plist` 及系统工具 `sfltool`；原有归档提及在野对抗涉及 `AMOS`、`Poseidon` 变种等 macOS 窃密木马与假 PKG/DMG 安装器（未披露具体包名、签名证书/TeamID、域名、C2 或样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装生产力插件或工具的假 PKG/DMG 安装器投递

* **行为序列与强迫交互**：
  1. 受害者接触并运行伪装为生产力插件、浏览器升级组件、网络插件、VPN 客户端或破解工具的恶意 macOS PKG/DMG 安装器（原有归档记录涵盖 `AMOS`、`Poseidon` 变种等在野 macOS 窃密木马的典型投递载体）。
  2. 依据 Apple 官方自 macOS 13 Ventura 起推行的 `Service Management` 规范，正规应用与 PKG 安装器应放弃将属性列表散落写入 `/Library/LaunchAgents` 或 `/Library/LaunchDaemons` 的旧式做法，转而将辅助可执行文件及 `launchd` 属性列表内嵌于已完成完整代码签名的应用包内（如示例中安装至 `/Library/Application Support/YOURDEVELOPERNAME` 的无界面宿主应用 `SMAppServiceSampleCode.app`），并在安装时调用 `SMAppService.agent(plistName:)` 注册 `LaunchAgent`。
  3. 恶意假安装器在执行阶段向系统注册内嵌或外置 `LaunchAgent` / 后台持久化项，准备建立开机自启与后台驻留通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：macOS 13+ 后台任务管理（BTM）弹出系统透明化告警

* **行为序列与强迫交互**：
  1. 无论应用采用新式 `SMAppService` 注册还是旧式守护进程注册方式，macOS 13+ 的后台任务管理机制（Background Task Management, BTM）都会在「系统设置 > 通用 > 登录项（System Settings > General > Login Items）」中透明呈现该 `LaunchAgent` / `LaunchDaemon` 及其所属应用来源，允许用户随时查看并关闭开关。
  2. 当假安装器触发后台持久化注册后，macOS 系统立即在屏幕右上角弹出系统级提示通知，告知用户系统已添加可在后台运行的项目（且针对未签名或未受信任开发者标识为来自未识别的开发者）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：前景伪安装向导叠加图文话术诱导手动放行后台项

* **行为序列与强迫交互**：
  1. 面对 BTM 机制将隐蔽持久化显性化的安全防线，在野假 PKG 安装器在安装步骤中专门设计高亮前景图文引导页，抢在用户点击关闭或拒绝前进行话术干预。
  2. 假安装器利用“驱动/插件运行必需”或“系统误报、关闭即闪退失效”等借口，强迫或引导受害者在右上角系统通知中点击允许，或在「系统设置 > 通用 > 登录项」中保持开启未知开发者后台进程。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（据原有归档记录）】**
> * 安装器图文引导页向受害者声称：「为确保驱动/插件正常运行，请在右上角弹出的‘已添加后台项目’提示中点击允许，切勿在登录项中关闭未知开发者进程」。
> * 同步弹窗谎称：「系统误报为未知开发者，请在登录项中保持开启否则软件将闪退失效」。

#### 阶段 4：后台代理持久化驻留与重启后持续窃密

* **行为序列与强迫交互**：
  1. 受害者按伪装安装向导的指引忽略 BTM 未知开发者告警，甚至在「登录项」中手动开启或保留恶意后台任务开关。
  2. 恶意 `LaunchAgent` 后台守护进程由此获得合法持久化驻留状态，在设备每次重启后自动唤醒，持续窃取受害者的浏览器 Cookie、系统钥匙串凭据以及加密货币钱包资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Apple 官方 `SMAppService` 代理注册、状态查询与注销代码（源自 `Updating your app package installer to use the new Service Management API` 官方示例）**：
  * **注册 LaunchAgent（`register()`）**：
    ```swift
    let service = SMAppService.agent(plistName: "com.xpc.example.agent.plist")

    do {
    	try service.register()
    	print("Successfully registered \(service)")
    } catch {
    	print("Unable to register \(error)")
    	exit(1)
    }
    ```
  * **注销 LaunchAgent（`unregister()`）**：
    ```swift
    let service = SMAppService.agent(plistName: "com.xpc.example.agent.plist")

    do {
    	try service.unregister()
    	print("Successfully unregistered \(service)")
    } catch {
    	print("Unable to unregister \(error)")
    	exit(1)
    }
    ```
  * **授权状态检查（`status`）**：
    ```swift
    let service = SMAppService.agent(plistName: "com.xpc.example.agent.plist")

    print("\(service) has status \(service.status)")
    ```
* **官方示例命令行运行与 BTM 状态表现**：
  * 安装器将宿主应用安装至 `/Library/Application Support/YOURDEVELOPERNAME/SMAppServiceSampleCode.app/Contents/MacOS/SMAppServiceSampleCode`，支持 `register`、`unregister`、`status`、`test`（通过 `xpc_session` 向 `SampleLaunchAgent` 发送消息，未注册时返回错误 `Reason: failed at lookup with error 3 - No such process`）。
  * 官方同时明确：已注册的登录项在通过 `sudo rm -rf /Library/Application Support/YOURDEVELOPERNAME` 删除文件后仍可能在「系统设置 > 通用 > 登录项」中保留一段时间（等待系统夜间例行维护清理），开发测试阶段需通过 `sudo sfltool resetbtm` 重置所有第三方登录项与 BTM 数据库状态。
  * **弃用旧接口对照**：文档中标注旧式 `SMLoginItemSetEnabled(_:_:)` 与 `SMJobBless(_:_:_:_:)` 已被标记为 `Deprecated`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SMAppService | Apple Developer Documentation](https://developer.apple.com/documentation/servicemanagement/smappservice)
  * [Updating your app package installer to use the new Service Management API | Apple Developer Documentation](https://developer.apple.com/documentation/servicemanagement/updating-your-app-package-installer-to-use-the-new-service-management-api)
