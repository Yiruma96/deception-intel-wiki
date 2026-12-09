# [APT] APT28 XAgent macOS跨平台间谍木马窃取Firefox密码与TCC监控

* **攻击类型**：国家级 APT 跨平台模块化间谍植入体（APT28 二阶段载荷投递、辅助功能监听、系统提权与击键/截屏/Firefox 凭据窃取、仿冒苹果域名 C2 外传）
* **活跃时间与地区**：2017 年 2 月由 Bitdefender 公开披露（早期随 Komplex 捆绑载荷投放） · 靶向外交、政治与社会活动人士等 macOS 终端目标 · 原文与本地样本档案未披露具体发案起数、感染终端总量或经济损失金额。
* **涉事软件与样本**：
  * **威胁组织与恶意家族**：APT28（Fancy Bear / Sofacy）/ `XAgent`（内部工程名 `XAgentOSX`）
  * **仿冒苹果 C2 域名与服务器**：`http://apple-iclods.org/`、`http://apple-checker.org/`、`http://apple-search.info`、`http://apple-uptoday.org/`、裸 IP `http://23.227.196.215/`
  * **签名证书**：无代码签名证书（实测 `x86_64` Mach-O 未签名，`signed=false`）
  * **高危 API 与模块**：`_AXIsProcessTrustedWithOptions`、`_CGEventTapCreate`、`_CGEventTapEnable`、`_CGDisplayCreateImage`、`_AuthorizationExecuteWithPrivileges`、`_sqlite3_bind_int` / `_sqlite3_close`、`_NSWorkspaceDidActivateApplicationNotification`、`NSTask`、`popen`、`Security.framework`
  * **实测样本 SHA-256 与本地样本总库路径**：
    * `XAgent`（`XAgent/XAgent`，`385,068` 字节 x86_64 Mach-O）：`2a854997a44f4ba7e307d408ea2d9c1d84dde035c5dab830689aa45c5b5746ea` | `样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/XAgent_2a854997a44f_Xagent.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/XAgent_2a854997a44f4ba7.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Komplex 捆绑投递与随机化落地驻留

* **行为序列与强迫交互**：
  1. **鱼叉投递与一阶段引导**：APT28 面向外交与社会活动人士投递鱼叉邮件及 `Komplex` 伪装 PDF 应用包，作为 `XAgent` 的投递载体落地 macOS 终端。
  2. **随机路径与随机符号隐匿**：`XAgent` 植入体通过 `+[Launcher generateRandomPathAndName]` 生成随机落地路径与文件名，同时借助 `-[HTTPChannel createRandomSymbols:]` 生成随机通信标识并基于 `/bin/sh` 执行初始化命令，降低静态文件名与路径排查命中率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段鱼叉邮件正文或捆绑载体诱骗原话；本地归档样本仅包含 `XAgent` 二进制本体及 Bitdefender 分析索引说明。

#### 阶段 2：系统原生辅助功能授权与提权借势触发

* **行为序列与强迫交互**：
  1. **系统辅助功能授权提示**：木马本身不自绘欺骗性弹窗或自定义诱导界面；首次运行时调用 `_AXIsProcessTrustedWithOptions` 检查并触发 macOS 系统原生“辅助功能”授权提示，配合 `-[Keylogger setAccessibilityApplication]` 将自身注册到辅助功能列表中，等待或诱导受害者在“系统设置”中手动勾选放行。
  2. **系统管理员密码授权提权**：需要更高权限执行操作时，调用 `_AuthorizationExecuteWithPrivileges` 触发 macOS 原生系统管理员密码授权框。
  3. **获权后静默运行**：一旦获得权限，进程全程保持后台静默无窗口运行，不向用户展示任何界面。
* **真实诱骗原话 / 界面文案**：木马未自绘诱骗文案，所有交互均直接借用 macOS 原生辅助功能及管理员授权系统弹窗。

#### 阶段 3：前台应用监听、全局击键与屏幕图像采集

* **行为序列与强迫交互**：
  1. **前台切换事件感知**：植入体监听 `_NSWorkspaceDidActivateApplicationNotification` 通知，实时感知用户当前激活切换的前台应用程序（如浏览器、文档阅读器等高敏目标窗口）。
  2. **全局键盘记录**：`Keylogger` 模块通过 `_CGEventTapCreate` 与 `_CGEventTapEnable` 建立全局事件监听钩子，持续捕获系统级键盘敲击事件。
  3. **屏幕截图采集**：`ScreenShot` 模块调用 `_CGDisplayCreateImage` 对受害者桌面屏幕实施静默抓图。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Firefox 凭据读取、远控文件管理与仿苹果 C2 回传

* **行为序列与强迫交互**：
  1. **定向窃取 Firefox 密码库**：`Password` 模块（源码目录 `Modules/PasswordFirefox/`）通过 `-[Password getFirefoxPassword]` 调用 `sqlite3_*` 接口（`_sqlite3_bind_int`、`_sqlite3_close` 等）读取本地 Firefox 凭据数据库中的登录密码，并结合系统 `Security.framework` 访问安全凭据。
  2. **远程文件系统与命令控制**：`FileSystem` 模块支持远程文件上传、下载、删除与进程执行（通过 `NSTask`、`popen` 与 `/bin/sh`）。
  3. **仿冒苹果域名集群回传**：窃取的屏幕截图、击键日志、Firefox 密码及本地系统备份文件经 `HTTPChannel` 隐蔽回传至多组形似苹果官方基础设施的仿冒 C2 域名（`apple-iclods.org`、`apple-checker.org`、`apple-search.info`、`apple-uptoday.org`）及裸 IP `23.227.196.215`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（通信域名采用 `apple-iclods.org` 等苹果官方域名近似拼写伪装，以降低网络流量审计警觉）。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 基础属性与未剥离构建路径**：
  * 核心载荷 `XAgent/XAgent` 为 64 位 `x86_64` Mach-O（magic `cffaedfe`），实测体积 `385,068` 字节，无代码签名。
  * 二进制明文保留开发者编译工程绝对路径，直接暴露模块化源码结构：
    ```text
    /Users/kazak/Desktop/Project/XAgentOSX/XAgentOSX/Source/Modules/PasswordFirefox/
    /Users/kazak/Desktop/Project/XAgentOSX/XAgentOSX/Source/Modules/FileSystem/
    ```
* **核心 Objective-C 类/方法与导入系统符号**：
  * **Objective-C 类与方法**：`Keylogger`、`ScreenShot`、`Password`、`-[Password getFirefoxPassword]`、`-[Keylogger setAccessibilityApplication]`、`+[Launcher generateRandomPathAndName]`、`-[HTTPChannel createRandomSymbols:]`。
  * **关键系统导入符号**：`_AXIsProcessTrustedWithOptions`、`_CGEventTapCreate`、`_CGEventTapEnable`、`_CGDisplayCreateImage`、`_AuthorizationExecuteWithPrivileges`、`_sqlite3_bind_int`、`_sqlite3_close`、`_NSWorkspaceDidActivateApplicationNotification`。
  * **文件写入与命令执行**：`writeToFile`、`NSTask`、`popen`、`/bin/sh` 与 `Security.framework` 引用。
* **硬编码仿冒苹果 C2 基础设施清单**：
  ```text
  http://apple-iclods.org/
  http://apple-checker.org/
  http://apple-search.info
  http://apple-uptoday.org/
  http://23.227.196.215/
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bitdefender Labs: New XAgent Mac Malware Linked with the APT28](https://labs.bitdefender.com/2017/02/new-xagent-mac-malware-linked-with-the-apt28/)
* **真实下载样本**：
  * **XAgent (`XAgent/XAgent`)**：[VirusTotal](https://www.virustotal.com/#/file/2a854997a44f4ba7e307d408ea2d9c1d84dde035c5dab830689aa45c5b5746ea/) | SHA-256: `2a854997a44f4ba7e307d408ea2d9c1d84dde035c5dab830689aa45c5b5746ea` | 本地路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/XAgent_2a854997a44f_Xagent.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/XAgent_2a854997a44f4ba7.bin`
