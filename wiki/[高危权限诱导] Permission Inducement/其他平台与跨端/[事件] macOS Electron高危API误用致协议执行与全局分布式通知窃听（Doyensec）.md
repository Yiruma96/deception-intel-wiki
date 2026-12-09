# [事件] macOS Electron高危API误用致协议执行与全局分布式通知窃听（Doyensec）

* **攻击类型**：框架高危接口误用与端侧权限越界（本地协议/进程拉起、全局分布式通知窃听与偏好配置泄露）
* **活跃时间与地区**：2021-02-16（公开披露） · 全球桌面端 Electron 生态（重点剖析 macOS，同时覆盖 Linux 与 Windows 跨平台特性） · 源自 Doyensec 多次安全评估实战总结，涉及 Electron v11/v12 周期及 `remote` 模块废弃演进（Electron 12 废弃、Electron 14 移除），未披露具体实网发案量或涉案金额
* **涉事软件与样本**：Electron 框架核心接口 `shell.openExternal()`、`shell.openPath()`、`shell.showItemInFolder()`、`remote.app`（`app.relaunch`、`app.setAsDefaultProtocolClient`、`app.setLoginItemSettings` 等）与 `systemPreferences`（`subscribeNotification`、`subscribeWorkspaceNotification`、`getUserDefault`、`setUserDefault`）；底层关联 macOS `open` 命令、`NSDistributedNotificationCenter` / `CFNotificationCenterAddObserver`、`NSUserDefaults`（`NSNavRecentPlaces`、`com.apple.TimeZonePref.Last_Selected_City`），以及 Linux `xdg-open` 与 Windows `SHOpenFolderAndSelectItems` / `ShellExecute`；关联审计工具 `Electronegativity`；无恶意样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：渲染进程暴露原生高危接口

* **行为序列与强迫交互**：
  1. 桌面应用开发者通过不安全的 preload 脚本、宽松配置或已废弃的 `remote` 模块，将原本仅限于主进程的 Electron 原生模块（如 `shell`、`remote.app`、`systemPreferences`）暴露给渲染进程。
  2. 当攻击者借助渲染层脚本注入或恶意内容控制执行上下文后，即可直接调用上述框架原语，绕过 `nodeIntegration` 与常规沙箱隔离。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Doyensec 报告中 Electron 安全加固与接口边界主题配图](../../assets/report_screenshots/p1_perm/blog-doyensec-com-759e79d93a_691ed297.png)

#### 阶段 2：本地协议执行与应用生命周期劫持

* **行为序列与强迫交互**：
  1. **外部协议与文件拉起**：若应用将未经校验的外部 URI 或本地路径传入 `shell.openExternal()` 或 `shell.openPath()`，在 macOS 上其行为等效于系统 `open` 工具，会按 URI 协议与文件关联直接启动本地应用或处理器，引发非预期命令执行。
  2. **生命周期与启动项滥用**：当 `remote.app` 暴露给渲染层时，攻击者可滥用 `app.relaunch()` 指定自定义可执行路径与启动参数并配合应用退出重启，或调用 `app.setAsDefaultProtocolClient()`、`app.setLoginItemSettings()`（macOS/Windows）等接口影响协议接管与登录自启行为。
  3. **文件定位接口跨平台隐患**：看似无害的 `shell.showItemInFolder()` 在不同系统存在底层差异——Linux 端校验父目录存在后调用 `xdg-open` 存在 TOCTOU 竞态窗口（Chromium 后续已重构为使用 `dbus`）；Windows 端在 `SHOpenFolderAndSelectItems` 返回文件不存在错误时会回退调用 `ShellExecute` 的 `"open"` 动词，带来非预期执行面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Electron 调用 shell.showItemInFolder 定位 macOS 本地应用的演示截图](../../assets/report_screenshots/p1_perm/blog-doyensec-com-759e79d93a_53312116.png)

#### 阶段 3：免授权全局分布式通知嗅探与偏好数据窃取

* **行为序列与强迫交互**：
  1. **系统分布式通知窃听**：攻击者借暴露的 `systemPreferences.subscribeNotification` / `subscribeWorkspaceNotification` 接口订阅 macOS 底层 `NSDistributedNotificationCenter` 广播。在 macOS Catalina 之前可借通配监听收取全部通知；即使在 Catalina 与 Big Sur 的沙箱应用环境下，按名称注册仍可静默嗅探其他应用公开广播的系统状态，涵盖锁屏/解锁、屏保启停、蓝牙与 HID 设备活动、USB/卷挂载卸载、网络活动、文件下载、新装应用、打开的源码文件、正在使用的应用及已加载内核扩展等。
  2. **用户偏好与本地路径侧漏**：借助 `systemPreferences.getUserDefault` 读取 `NSUserDefaults`（Electron v8.3.0 之前限标准域），攻击者无需额外隐私弹窗即可获取用户近期访问的文件路径（`NSNavRecentPlaces`）与地理位置/时区设置（`com.apple.TimeZonePref.Last_Selected_City`），亦可借 `setUserDefault` 篡改目标应用偏好配置，为后续定向攻击提供情报。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键暴露面源码与模块清单**：
  * `shell` 模块：`shell.openExternal` / `shell.openPath` 缺乏严格协议白名单校验时可直接触发系统关联执行；`shell.showItemInFolder` 对应 Electron 源码 `/shell/common/platform_util_linux.cc`（`DirectoryExists` 与 `XDGOpen` 间的非原子检查）及 `/shell/common/platform_util_win.cc`（`ERROR_FILE_NOT_FOUND` 触发 `ShellExecute(..., L"open", ...)` 回退路径）。
  * `remote.app` 与 `systemPreferences`：分别控制进程重启/登录项/协议注册以及 `NSDistributedNotificationCenter` / `NSUserDefaults` 读写，一旦桥接至渲染层即放大 XSS 或恶意导航的端侧危害。
* **纵深防御与检测实践**：启用 Electron 12+ 默认上下文隔离（Context Isolation）并彻底停用 `remote` 模块；严禁向渲染进程裸露通用 `shell`、`app` 或 `systemPreferences` 句柄；对外部链接调用强制限定 `https://` 等安全协议白名单；在 CI/研发阶段引入 Doyensec 开源工具 `Electronegativity` 持续审计配置与接口暴露面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Doyensec (2021-02-16) — Electron APIs Misuse: An Attacker's First Choice](https://blog.doyensec.com/2021/02/16/electron-apis-misuse.html)
