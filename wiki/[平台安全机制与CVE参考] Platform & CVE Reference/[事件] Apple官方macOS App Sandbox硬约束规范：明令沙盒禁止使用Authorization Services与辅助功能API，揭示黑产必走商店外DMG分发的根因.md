# [事件] Apple官方macOS App Sandbox硬约束规范：明令沙盒禁止使用Authorization Services与辅助功能API，揭示黑产必走商店外DMG分发的根因

* **攻击类型**：高危权限诱导 · 规避 Mac App Store `App Sandbox` 架构限制的商店外 DMG/PKG 及终端侧载分发对抗
* **活跃时间与地区**：2026 年 6 月整理归档 · 全球（适用平台：macOS） · 原文未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：涉及官方安全架构与权限标识：`App Sandbox`（`com.apple.security.app-sandbox`）、`Authorization Services` API、Accessibility（辅助功能）API、`Apple Events`、`FileManager.url(for:in:appropriateFor:create:)`；涉及商店外分发载体：搜索引擎恶意广告 DMG、假冒官网 DMG/PKG 安装器、假 GitHub 发行版及 ClickFix 终端粘贴脚本；原文未披露具体恶意样本哈希、包名或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：`App Sandbox` 架构级封禁高危 API 阻断官方商店分发路径

* **行为序列与强迫交互**：
  1. 依据 Apple Developer 官方《App Sandbox》与《Protecting user data with App Sandbox》规范，所有通过 Mac App Store 分发的 macOS 应用均强制启用 `App Sandbox`（配置 `com.apple.security.app-sandbox` 权限声明），将文件、网络、相机、麦克风、通讯录与日历严格限制在声明权限与系统分配的应用容器目录内；若应用内嵌命令行工具，该工具亦必须强制继承宿主应用的沙盒配置。
  2. 官方文档明文列出了 **9 类被操作系统在沙盒模式下硬性禁止的活动**，包括：禁止使用 `Authorization Services` API、禁止在辅助类应用中使用辅助功能（Accessibility）API、禁止向任意应用发送 `Apple Events`、禁止在分布式通知中向其他任务传递 `userInfo` 字典、禁止加载内核扩展、禁止在打开与保存对话框中模拟用户输入、禁止访问或修改其他应用的偏好设置、禁止配置网络设置、禁止终止其他正在运行的应用。
  3. 上述硬性技术约束直接断绝了辅助功能控屏、系统级假提权及跨应用窃密木马通过 Mac App Store 规模化上架的可能。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：黑产转向商店外 DMG/PKG 安装器与终端脚本侧载渠道

* **行为序列与强迫交互**：
  1. 为彻底绕开 Mac App Store 强加的 `App Sandbox` 禁令，针对 macOS 的恶意软件团伙全面将投递链路迁往官方商店之外。
  2. 攻击者通过搜索引擎恶意广告、仿冒官方下载站、假冒 GitHub 发行版与钓鱼邮件分发未启用沙盒的独立 DMG/PKG 安装包，或利用 ClickFix 社会工程学引导用户在 Terminal 终端中直接粘贴执行外部下载脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：脱离沙盒运行后索取辅助功能与系统提权凭据

* **行为序列与强迫交互**：
  1. 受害者脱离 Mac App Store 运行非沙盒化侧载程序后，可执行文件不再受到 `App Sandbox` 对 `Accessibility` API、`Authorization Services` 及跨应用 `Apple Events` 的底层限制。
  2. 恶意程序随即引导受害者在系统隐私设置中开启辅助功能（Accessibility）或完全磁盘访问（Full Disk Access）TCC 权限，或弹出伪造系统密码框诱导输入管理员凭据，并进一步实施钥匙串与全盘敏感数据窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：非沙盒进程长期驻留与官方沙盒核查边界对比

* **行为序列与强迫交互**：
  1. 在端侧运行态中，商店外侧载的恶意应用在活动监视器（Activity Monitor）的 `Sandbox` 列中表现为 `No`，而受 Mac App Store 约束的合法应用（如系统 `Calendar`、`Mail` 及启用沙盒的 `SampleApp`）均显示为 `Yes`。
  2. Apple 官方提供了通过 `Activity Monitor`（`View > Columns > Sandbox`）及终端 `codesign` 命令实时核查任意进程是否处于 `App Sandbox` 约束之下的标准验证路径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Apple 官方文档展示在 macOS Activity Monitor 中开启 Sandbox 列核查应用沙盒状态（SampleApp 显示为 Yes）](../assets/report_screenshots/p1_perm/developer-apple-com-4eff7f4afb_7ada3d9c.png)

---

### 真实样本静态逆向与代码对抗特征

* **Apple 官方终端核查应用 `App Sandbox` 权限声明指令与输出特征**：

```bash
% codesign -dvvv --entitlements - <path to your app>
```

若目标应用已启用 `App Sandbox`，签名权限输出中将包含如下布尔键：

```text
[Key] com.apple.security.app-sandbox
    [Value]
        [Bool] true
```

* **与 `App Sandbox` 冲突并被操作系统硬性禁止的 9 项能力清单（源自 Apple 官方文档）**：
  1. 调用 `Authorization Services` API（`Use of Authorization Services API`）。
  2. 在辅助类应用中使用辅助功能 API（`Use of accessibility APIs in assistive apps`）。
  3. 向任意应用发送 `Apple Events`（`Sending Apple Events to arbitrary apps`）。
  4. 在分布式通知中向其他任务发送 `userInfo` 字典（`Sending userInfo dictionaries in distributed notifications to other tasks`）。
  5. 加载内核扩展（`Loading kernel extensions`）。
  6. 在打开和保存对话框中模拟用户输入（`Simulating user input in Open and Save dialogs`）。
  7. 访问或修改其他应用的偏好设置（`Accessing or modifying preferences in other apps`）。
  8. 配置网络设置（`Configuring network settings`）。
  9. 终止其他正在运行的应用（`Terminating other running apps`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [App Sandbox | Apple Developer Documentation](https://developer.apple.com/documentation/security/app-sandbox)
  * [Protecting user data with App Sandbox | Apple Developer Documentation](https://developer.apple.com/documentation/security/protecting-user-data-with-app-sandbox)
