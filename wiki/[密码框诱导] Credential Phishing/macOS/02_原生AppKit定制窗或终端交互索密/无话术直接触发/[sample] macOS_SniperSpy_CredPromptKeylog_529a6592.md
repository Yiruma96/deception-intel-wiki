# [sample] macOS_SniperSpy_CredPromptKeylog_529a6592（SniperSpy 商业监控软件自定义凭据窗与持久化回传样本）

* **攻击类型**：macOS 密码框诱导与商业双用途监控软件（Credential Phishing / Commercial RMM & Spyware）· 仿原生账户口令窗口 + 提权驻留与凭据日志外传
* **活跃时间与地区**：归档自 Objective-See 本地恶意样本库（`2026-12-07` 核验） · 针对 macOS 个人及受监控桌面终端（原文未披露具体受害人数与涉案金额）
* **涉事软件与样本**：载荷文件名 `SniperSpy`（归档内路径 `SniperSpy/SniperSpy`，体积 `68,376` 字节，无代码签名 Mach-O）；恶意家族 `SniperSpy`（关联主事件：`[事件] OSX-ColdRoot伪装文档图标并弹系统密码框窃取辅助功能权限`）；持久化服务标签 `com.rxs.syslogagent`；C2 端点与主站 `hxxp://mylogsviewer[.]com/macapi/login[.]php?username=%@&password=%@`、`hxxp://www[.]sniperspy[.]com`；关键框架与 API 包括 `AppKit`、`Cocoa`、`Security.framework`、`NSAppleScript`、`NSWorkspace` 及情报记录的 `AuthorizationExecuteWithPrivileges`；样本 SHA-256 `529a659259e1a816d9192aab7b97d0281776ab8ef360d2c6c95e14a03ccda06a`（归档包 SHA-256 `4f47e74c6ba00e0e3b621c64b83fab021f9a79cd5651b165aa7f414429cb229d`）；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/SniperSpy_529a659259e1_SniperSpy.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/SniperSpy_529a659259e1a816.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商业监控包投放与无签名运行

* **行为序列与强迫交互**：
  1. 操作者或受害者获取并解压 `SniperSpy.zip` 商业监控软件包，直接运行体积 `68,376` 字节的无签名 `SniperSpy` 可执行文件。
  2. 既有情报档案记录其利用 `AuthorizationExecuteWithPrivileges` 提权安装监控组件，跨越普通用户权限边界。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：自定义账户密码弹窗诱导与空/错口令重弹校验

* **行为序列与强迫交互**：
  1. 载荷借助 `AppKit/Cocoa` 与 `.objc_class_name_NSAppleScript` 拉起自定义原生账户密码框（同族特征包含用户名与密码掩码双输入框以及 `OK` / `Cancel` 按钮），要求输入账户或监控激活凭据。
  2. 若输入留空或密码校验失败，界面弹出 `"Incorrect Password."` 等错误反馈并要求重新输入，迫使用户交出有效口令。
* **真实诱骗原话 / 界面文案**：

> **【实测静态字符串 · 错误口令回显】**
> * `"Incorrect Password."`（“密码不正确。”）
>
> **【情报记录与同序列参照界面文案 · 表单校验与报错重弹】**
> * `"Password or Username cannot be blank."` / `"Password field should not be blank."` / `"Password do not match."` / `"password and try again."`（“密码或用户名不能为空。” / “密码字段不应为空。” / “密码不匹配。” / “输入密码并重试。”）
> * `"Incorrect password. Please try again. (4/10)"`（“密码不正确。请再试一次。(4/10)”）

![阶段 2 实景（同序列参照 · 初态）：含用户名/密码输入框与 Cancel / OK 双按钮的原生风格认证弹窗](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 2 实景（同序列参照 · 报错重弹态）：口令校验失败后触发错误提示并要求重新输入](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 3：`launchd` 持久化部署与系统活动监控

* **行为序列与强迫交互**：
  1. 载荷通过 `launchctl remove com[.]rxs[.]syslogagent` 卸载或重载既有任务，以 `com.rxs.syslogagent` 标签注册系统监控代理实现常驻。
  2. 情报档案记录其随后结合 `Carbon` / `ApplicationServices` 持续采集终端击键与浏览器活动记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：账户口令与日志回传远控端

* **行为序列与强迫交互**：
  1. 将用户输入的账号与密码拼接为 `NSString` 格式化参数，通过 HTTP GET 请求发送至 `hxxp://mylogsviewer[.]com/macapi/login[.]php?username=%@&password=%@`。
  2. 同步与商业监控主站 `hxxp://www[.]sniperspy[.]com` 保持控制与日志回传通信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制格式与签名特征**：实测体积 `68,376` 字节，Magic `cefaedfe07000000`（Mach-O 可执行文件，无证书与 Entitlements，`bin_certs` 为空；不同静态剖析视图分别记录 `x86_64` 与 `i386 / 640 symbols` 元数据），链接 `AppKit`、`Cocoa` 与 `/System/Library/Frameworks/Security[.]framework/Versions/A/Security`。
* **关键导入符号与实测字符串**：导入 `.objc_class_name_NSAppleScript` 与 `.objc_class_name_NSWorkspace`；静态字符串直接提取 `"Incorrect Password."`、`"launchctl remove com[.]rxs[.]syslogagent"`，以及两个明文 HTTP 端点 `hxxp://www[.]sniperspy[.]com` 和 `hxxp://mylogsviewer[.]com/macapi/login[.]php?username=%@&password=%@`。
* **静态证据边界**：`Security.framework`、`NSAppleScript` / `NSWorkspace` 符号、`"Incorrect Password."`、`launchctl` 字符串与两个外连端点均在本地磁盘二进制中直接证实；而档案所述的 `AuthorizationExecuteWithPrivileges`、Carbon 击键记录以及 `"Password or Username cannot be blank."` 等完整表单提示语来自家族档案与动态情报记录，本地静态提取切片中未见对应明文。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页报告（本篇基于 ObjectiveSee_Local 单包实样逆向与档案归档整理）
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local` · 样本 SHA-256：`529a659259e1a816d9192aab7b97d0281776ab8ef360d2c6c95e14a03ccda06a`（归档 SHA-256：`4f47e74c6ba00e0e3b621c64b83fab021f9a79cd5651b165aa7f414429cb229d`）
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/SniperSpy_529a659259e1_SniperSpy.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/SniperSpy_529a659259e1a816.bin`
