# [事件] Apple官方macOS App Sandbox文件访问与Security-Scoped Bookmarks规范：跨重启持久文件权传递与Full Disk Access（EPERM）边界

* **攻击类型**：高危权限诱导 · macOS 沙盒应用诱导授权用户主目录并借 `Security-Scoped Bookmarks` 持久化窃密 / 引导授予 `Full Disk Access`
* **活跃时间与地区**：2026 年 6 月整理归档 · 全球（适用平台：macOS） · 原文未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：涉及官方机制与系统边界：`App Sandbox`、`NSOpenPanel`（系统打开/保存面板）、`Security-Scoped Bookmarks`（安全作用域书签）、`LaunchAgent` / `XPC` 后台进程、`NSPOSIXErrorDomain` `EPERM`（错误码 1）及 `Full Disk Access`（完全磁盘访问）；伪装软件多为声称提供“全盘查重 / 加密备份 / AI 本地知识库”的沙盒化灰产或窃密工具；原文未披露具体恶意样本哈希、包名或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借正规沙盒化身份包装实用工具引流

* **行为序列与强迫交互**：
  1. 灰产或窃密工具将自身包装为“全盘查重”“加密备份”“AI 本地知识库”等常见桌面效率或系统清理工具，即使启用 `App Sandbox` 并通过 Mac App Store 审核上架，仍具备按官方规范拉起系统 `NSOpenPanel` 文件选择框的合法能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：以功能需求话术诱导用户在打开面板选中整个主目录

* **行为序列与强迫交互**：
  1. 根据 Apple Developer 官方《Accessing files from the macOS App Sandbox》规范，沙盒化 macOS 应用默认无法直接访问沙盒容器之外的用户文件，越权访问会触发 `NSPOSIXErrorDomain` `EPERM`（错误码 1）系统阻断，唯有通过系统打开/保存面板由用户显式选中授权，或引导用户授予 `Full Disk Access` 方可越过此边界。
  2. 利用这一机制，恶意或灰产应用在拉起 `NSOpenPanel` 系统文件选择框后，以扫描或索引全局文件为借口，精确诱导受害者在文件选择框中直接选中整个个人主目录（`/Users/<name>`，即 `~`）或 `Documents`、`Desktop` 根目录并点击确认授权。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 以“全盘查重/加密备份/AI本地知识库”及“一键扫描清理大文件/构建全局本地AI索引”为由，引导用户在系统文件选择框中选中整个个人主目录或 `Documents`/`Desktop` 根目录并点击“授予访问权限”。

#### 阶段 3：生成 `Security-Scoped Bookmark` 并传递至后台进程持久化

* **行为序列与强迫交互**：
  1. 受害者在系统面板中确认选中顶层目录后，应用随即遵循官方通道创建 `Security-Scoped Bookmark`（安全作用域书签），从而在应用退出甚至系统重启后依然持久保留对该目录的读写权限。
  2. 恶意应用进一步将该安全作用域书签传递给同组 `LaunchAgent` 或 `XPC` 后台进程，使后台服务无需再次触发用户授权即可接管目录访问能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨重启静默遍历敏感文档并批量加密外传

* **行为序列与强迫交互**：
  1. 在设备每次重启或后台任务触发后，已获得书签传递的 `XPC` 或 `LaunchAgent` 后台进程持续静默遍历用户主目录、`Documents` 及 `Desktop` 下的各类文档文件。
  2. 后台组件在用户无感知状态下短时批量读取敏感文档并加密外传，完成持久化文档窃密收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Accessing files from the macOS App Sandbox | Apple Developer Documentation](https://developer.apple.com/documentation/security/accessing-files-from-the-macos-app-sandbox)
