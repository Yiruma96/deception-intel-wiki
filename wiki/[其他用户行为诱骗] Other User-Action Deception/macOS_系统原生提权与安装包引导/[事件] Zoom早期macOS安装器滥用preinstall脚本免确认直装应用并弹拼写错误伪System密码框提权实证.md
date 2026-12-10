# [事件] Zoom早期macOS安装器滥用preinstall脚本免确认直装应用并弹拼写错误伪System密码框提权实证

* **攻击类型**：高危权限诱导 · 安装器前置脚本抢跑直装与误导性系统提权弹窗（叠加本地 Root 提权及动态库代理注入致音视频权限继承风险）
* **活跃时间与地区**：2020 年 3 月 30 日由安全研究员 Felix Seele 与 Objective-See（Patrick Wardle）共同披露；Zoom 随后在 `4.6.9 (19273.0402)` 版本修复 · 全球 macOS 终端用户（疫情远程办公高峰期高频安装场景）
* **涉事软件与样本**：涉事正版软件为早期 Zoom macOS 客户端安装包 `Zoom.pkg`（分析版本 `Version 4.6.8 (19178.0323)`，应用包 `/Applications/zoom.us.app`，Bundle ID `us.zoom.xos`，签名证书 `Developer ID Application: Zoom Video Communications, Inc. (BJ4HAAB9B3)`）；关键内部组件包括 `preinstall` 前置脚本、内嵌压缩包 `zm.7z` 与 `7zip`、存在拼写错误的辅助提权程序 `zoomAutenticationTool`、提权脚本 `runwithroot`，以及涉及的高危授权接口 `AuthorizationExecuteWithPrivileges` 与签名权限例外 `com.apple.security.cs.disable-library-validation`（伴随麦克风 `audio-input` 与摄像头 `camera` 权限）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：双击安装包即触发 `preinstall` 前置脚本免确认直装

* **行为序列与强迫交互**：
  1. macOS 用户从官网下载并双击打开 `Zoom.pkg` 安装包，刚进入安装向导、尚未点击最终「安装」确认按钮时，安装流程即自动执行内嵌的 `preinstall` 前置脚本。
  2. 该脚本绕过标准安装向导确认环节，直接调用随包附带的 `7zip` 手动解压 `zm.7z`；若当前登录账户属于管理员组，则无需额外 root 授权即将 `zoom.us.app` 直接写入 `/Applications` 目录完成静默安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 2：非管理员账户下弹出高误导性伪「System」密码框索取 Root 权限

* **行为序列与强迫交互**：
  1. 当目标设备已安装旧版应用或当前用户为普通标准（非管理员）账户时，安装器调用名称带有拼写错误的辅助程序 `zoomAutenticationTool`，经由苹果已废弃的 `AuthorizationExecuteWithPrivileges` 接口触发管理员凭据认证框。
  2. 该密码提示框未清晰标识为 Zoom 安装程序，而是将请求方直接标注为 `"System"`，以系统级提示的外观诱导用户输入管理员账号密码授予 root 特权（安全研究员指出其与常见 macOS 恶意软件的诱导提权手法高度一致）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述界面文案】**
> * 原文及研究员披露，非管理员场景下由 `zoomAutenticationTool` 触发的提权认证弹窗将自身标识为 `"System"`（“系统”），以误导性系统名义诱导用户输入管理员凭据获取 root 权限。

#### 阶段 3：用户可写临时目录脚本暴露本地 Root 提权面

* **行为序列与强迫交互**：
  1. 在安装执行期间，macOS 安装器将即将由 `/usr/libexec/security_authtrampoline` 以 root 身份（`uid: 0`）执行的 `runwithroot` 脚本释放至当前用户具备写权限的临时目录（`/private/var/folders/.../T/com.apple.install.*`）。
  2. 由于废弃接口 `AuthorizationExecuteWithPrivileges` 在提权执行前不校验目标脚本的签名与完整性，设备上已驻留的低权限攻击者或恶意软件可在安装授权窗口期间篡改该脚本，借受害者输入的管理员凭据直接提升至 root 权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 4：签名例外权限引发动态库代理注入与音视频隐私继承

* **行为序列与强迫交互**：
  1. 尽管 `zoom.us.app` 开启了 macOS 加固运行时（Hardened Runtime），但其签名权限清单额外启用了关闭动态库校验的例外项，同时在应用包内部加载不受系统完整性保护（SIP）约束的动态库。
  2. 具备本地立足点的恶意代码可借助动态库代理机制在应用启动时自动注入受信任的 Zoom 进程上下文，从而直接继承用户此前授予 Zoom 的麦克风与摄像头访问权限；攻击者甚至可在后台隐藏拉起应用，在不触发 macOS 隐私授权弹窗的情况下静默录制会议或窃听窃视。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **PKG 前置脚本越权模式**：将核心解压与落盘逻辑前置至 `preinstall` 阶段而非标准安装负载阶段，在用户点击最终确认前即完成应用部署，违背 macOS 安装器知情同意模型。
* **不安全提权调用链**：通过 `zoomAutenticationTool` 调用苹果已标记废弃的 `AuthorizationExecuteWithPrivileges` 接口，并向 `security_authtrampoline` 传入位于普通用户可写临时目录下的外部脚本，构成典型的权限提升与输入校验缺陷。
* **运行时防护降级与隐私权限继承**：在持有 `com.apple.security.device.audio-input` 与 `com.apple.security.device.camera` 隐私权限的同时声明 `com.apple.security.cs.disable-library-validation`，削弱了 Hardened Runtime 对进程内存与动态链接库的完整性隔离，使第三方代理库可继承宿主 TCC 授权。
* **修复与防御启示**：Zoom 已于 `4.6.9 (19273.0402)` 版本修复上述两类本地安全缺陷。端侧检测应审计 PKG 安装包 `preinstall` 阶段的异常文件写入、拦截非系统二进制冒充 `"System"` 名义发起的提权提示，并对携带高危隐私权限的应用实施动态库完整性及摄像头/麦克风后台调用监控。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Uncovering Local Privilege Escalation and Misleading 'System' Prompt in Zoom's macOS Installer](https://objective-see.org/blog/blog_0x56.html)
