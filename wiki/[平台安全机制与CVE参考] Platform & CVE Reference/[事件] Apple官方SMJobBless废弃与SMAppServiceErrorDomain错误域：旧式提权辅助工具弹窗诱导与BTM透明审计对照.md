# [事件] Apple官方SMJobBless废弃与SMAppServiceErrorDomain错误域：旧式提权辅助工具弹窗诱导与BTM透明审计对照

* **攻击类型**：高危权限诱导 / 滥用已废弃旧式提权辅助工具接口（`SMJobBless` + `AuthorizationRef`）循环弹窗施压窃取管理员密码并植入 root 持久化后门
* **活跃时间与地区**：2026-12（档案更新）· 全球 · `SMAppServiceErrorDomain` 引入于 macOS 15.0+、Mac Catalyst 18.0+，取代早年 `SMJobBless` 与 `SMLoginItemSetEnabled` 旧式服务管理接口（原文未披露具体在野感染量或涉案金额）
* **涉事软件与样本**：
  * 官方服务管理与错误域框架：`Service Management`（`SMAppServiceErrorDomain`、`SMAppService`、`SMAppService.Status`、`Service Management Errors`、`Authorization Constants`、`Property List Keys`）
  * 已废弃高风险提权接口：`SMJobBless`、`SMLoginItemSetEnabled`、`AuthorizationRef`、`AuthorizationExecuteWithPrivileges`
  * 恶意伪装载体：伪装为媒体播放器、磁盘清理加速工具或办公插件的 macOS 广告软件、假系统清理工具与窃密木马（利用高逼真自绘框或原生特权辅助工具安装弹窗实施审批疲劳攻击）
  * 样本哈希与域名：原文未披露具体涉案样本 SHA-256 哈希、签名 TeamID 或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装软件启动并规避现代低权限服务管理路径

* **行为序列与强迫交互**：
  1. 攻击者将恶意软件伪装为媒体播放器、清理加速工具或办公插件诱骗 macOS 用户安装运行。
  2. 恶意程序启动后，刻意不采用现代低权限沙盒路径或受后台任务管理（BTM）透明审计的 `SMAppService` 注册机制，而是主动调用已废弃的旧式特权辅助工具安装接口（`SMJobBless` 配合 `AuthorizationRef`），或自绘仿冒“安装新的帮助程序”的提权提示窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：弹出旧式安装帮助程序弹窗索取管理员密码

* **行为序列与强迫交互**：
  1. 系统原生提权授权框或攻击者构造的高逼真仿冒弹窗在前台弹出，配合恶意应用的前景说明文字，以需要安装核心加速组件、清理磁盘或修复系统权限为借口，要求用户输入本机管理员密码以安装 root 级特权辅助工具（Privileged Helper Tool）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原生或高仿提权弹窗提示：「xxx想要安装新的帮助程序，键入密码以允许此操作」
> * 恶意应用前景诱导说明：「需要管理员密码以安装核心加速组件/修复系统权限」

#### 阶段 3：取消后死循环复弹与审批疲劳逼输

* **行为序列与强迫交互**：
  1. 当用户警惕并点击“取消”拒绝授权时，恶意应用立即进入死循环或拒绝正常退出。
  2. 程序持续重复拉起管理员密码授权对话框，对用户施加高强度审批疲劳，直至受害者不堪其扰而交出管理员凭证。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 反复循环弹出的提权诱导文案：「安装帮助程序/键入管理员密码」

#### 阶段 4：植入 root 级持久守护进程与系统配置篡改

* **行为序列与强迫交互**：
  1. 一旦用户键入管理员密码完成授权，恶意程序借助获取的 root 级特权辅助工具权限，在系统底层植入持久化守护进程。
  2. 攻击者进一步利用已获取的最高管理员权限篡改系统网络代理、植入恶意根证书，或尝试绕过及削弱终端安全防护组件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **官方 `Service Management` 现代治理与已废弃接口对照**：
  * **现代审计错误域**：`SMAppServiceErrorDomain`（Global Variable，`Mac Catalyst 18.0+`、`macOS 15.0+`）
    ```swift
    let SMAppServiceErrorDomain: String
    ```
    配合 `SMAppService`（16 个管理符号）、`SMAppService.Status`（7 个状态枚举）及 `Service Management Errors`（12 个错误符号），将未获用户批准、签名无效与配置缺失等状态纳入受 BTM 透明审计的细粒度错误治理体系，合规应用已大幅减少无故拉起旧式 root 帮助程序密码弹窗的需求。
  * **已废弃旧式提权与登录项符号**：
    ```swift
    // Deprecated: 旧式特权辅助工具安装接口（需传入 AuthorizationRef）
    func SMJobBless(CFString!, CFString, AuthorizationRef!, UnsafeMutablePointer<Unmanaged<CFError>?>!) -> Bool

    // Deprecated: 旧式登录项启用接口
    func SMLoginItemSetEnabled(CFString, Bool) -> Bool
    ```
  * **其他关联旧式提权符号**：`AuthorizationExecuteWithPrivileges` 与 `Authorization Constants`。
* **恶意对抗特征**：
  * 新发行且非系统底层维护类的第三方应用若仍静态链接已废弃的 `SMJobBless` 或 `AuthorizationExecuteWithPrivileges` 符号，或在用户取消授权后循环重复拉起密码对话框，即构成典型的旧式提权弹窗与审批疲劳诱骗特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SMAppServiceErrorDomain | Apple Developer Documentation](https://developer.apple.com/documentation/servicemanagement/smappserviceerrordomain)
