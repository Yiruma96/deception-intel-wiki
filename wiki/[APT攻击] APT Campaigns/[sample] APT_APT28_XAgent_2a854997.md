# [sample] APT28 macOS 定向间谍植入体 XAgent（XAgentOSX / 2a854997）

* **攻击类型**：国家级 APT 模块化间谍植入体（macOS 原生辅助功能借势授权、系统管理员提权、全局键盘监听、屏幕截屏、Firefox 凭据窃取与仿苹果域名 C2 外传）
* **活跃时间与地区**：2017 年 2 月由 Bitdefender 公开披露（早期随 `OSX.Komplex` 投递链投放） · 靶向外交、政治与社会活动人士等 macOS 终端目标 · 原档案未披露具体发案起数、感染终端总量或涉案金额。
* **涉事软件与样本**：
  * **威胁组织与恶意家族**：APT28 / `XAgent`（内部工程名 `XAgentOSX`）
  * **归档成员（`Xagent.zip`）**：核心可执行体 `XAgent/XAgent`（实测 `385,068` 字节 x86_64 Mach-O）及分析索引说明 `XAgent/readme.txt`
  * **仿冒苹果 C2 域名与服务器**：`http://apple-iclods.org/`、`http://apple-checker.org/`、`http://apple-search.info`、`http://apple-uptoday.org/`、裸 IP `http://23.227.196.215/`
  * **签名证书**：无代码签名证书（实测 `x86_64` Mach-O 未见有效签名链）
  * **高危 API 与模块**：`_AXIsProcessTrustedWithOptions`、`_CGEventTapCreate`、`_CGEventTapEnable`、`_CGDisplayCreateImage`、`_AuthorizationExecuteWithPrivileges`、`_sqlite3_bind_int`、`_sqlite3_close`、`_NSWorkspaceDidActivateApplicationNotification`、`NSTask`、`popen`、`Security.framework`、`Keylogger`、`ScreenShot`、`Password`、`FileSystem`
  * **样本哈希**：核心载荷 `XAgent/XAgent` SHA-256 `2a854997a44f4ba7e307d408ea2d9c1d84dde035c5dab830689aa45c5b5746ea`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/XAgent_2a854997a44f_Xagent.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/XAgent_2a854997a44f4ba7.bin`（本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/2a854997a44f4ba7/inner_extracted/2a854997_XAgent`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向投放与随机化路径隐匿落地

* **行为序列与强迫交互**：
  1. 根据公开 APT28 行动归因与同族 `XAgent` 报告，攻击者通过定向鱼叉邮件向外交与社会活动人士投递恶意植入体（常配合 `Komplex` 等前驱载体进入 macOS 终端）；本地样本归档仅含 `XAgent` 二进制本体及说明文件，未附带投递邮件正文与诱饵文档原件。
  2. 植入体在初始化阶段调用 `+[Launcher generateRandomPathAndName]` 生成随机化落盘路径与文件名，同时通过 `-[HTTPChannel createRandomSymbols:]` 生成随机通信标识并调用 `/bin/sh` 执行初始化操作，规避固定文件名排查。
* **真实诱骗原话 / 界面文案**：原文与本地实样归档未披露本阶段鱼叉邮件正文或诱饵文档标题文案。

#### 阶段 2：系统原生辅助功能授权触发与管理员提权

* **行为序列与强迫交互**：
  1. `XAgent` 不包含自绘诱骗弹窗或自定义标题/按钮；首次运行需要权限时，通过导入函数 `_AXIsProcessTrustedWithOptions` 检测权限状态并触发 macOS 原生“辅助功能”系统授权提示。
  2. `Keylogger` 类调用 `-[Keylogger setAccessibilityApplication]` 将自身注册到系统辅助功能列表，依赖受害者在“系统设置”中手动勾选放行；当需要管理员级权限执行高敏操作时，调用 `_AuthorizationExecuteWithPrivileges` 触发真实系统管理员密码认证框。
  3. 获取权限或处于常规运行期时，进程全程后台静默运行，不展示任何前端窗口。
* **真实诱骗原话 / 界面文案**：本样本未自绘诱骗对话框，直接借用 macOS 操作系统原生“辅助功能”授权提示及系统管理员认证弹窗完成授权流程。

#### 阶段 3：前台窗口切换感知、全局键盘监听与屏幕采集

* **行为序列与强迫交互**：
  1. 木马常驻后注册监听 `_NSWorkspaceDidActivateApplicationNotification` 系统通知，实时捕获用户在桌面切换当前激活前台应用（如浏览器、文档编辑工具等）的动作。
  2. `Keylogger` 模块通过 `_CGEventTapCreate` 与 `_CGEventTapEnable` 创建并启用全局事件监听钩子，持续记录系统级键盘输入。
  3. `ScreenShot` 模块调用 `_CGDisplayCreateImage` 对受害者桌面屏幕实施静默截图采集。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Firefox 凭据窃取、远程文件操控与仿苹果 C2 外传

* **行为序列与强迫交互**：
  1. `Password` 模块（源码工程目录 `Modules/PasswordFirefox/`）通过 `-[Password getFirefoxPassword]` 调用 `sqlite3_*` 接口（`_sqlite3_bind_int`、`_sqlite3_close`）读取本地 Firefox 配置与登录凭据库，并引用 `Security.framework` 访问安全凭据。
  2. `FileSystem` 模块提供远程文件上传、下载、删除能力，并结合 `NSTask`、`popen` 与 `/bin/sh` 接收执行远端下发的系统命令。
  3. 采集所得的击键日志、屏幕图像、Firefox 密码及文件数据，通过 `HTTPChannel` 经由多组近似拼写仿冒苹果基础设施的 C2 域名（`apple-iclods.org`、`apple-checker.org`、`apple-search.info`、`apple-uptoday.org`）及裸 IP `23.227.196.215` 回传至攻击者服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段交互话术；网络外联层采用 `apple-iclods.org` 等与 Apple 官方域名高度近似的拼写混淆域名进行隐蔽通信。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 结构与未剥离开发工程路径**：
  * `XAgent/XAgent` 为 64 位 `x86_64` Mach-O（魔数 `cffaedfe`），实测体积 `385,068` 字节（约 376 KB），无代码签名；同归档 `XAgent/readme.txt` 明确指向 Bitdefender 2017 年 APT28 `XAgent` 披露报告。
  * 二进制字节中未剥离开发者本地编译路径，清晰保留工程目录与模块划分：
    ```text
    /Users/kazak/Desktop/Project/XAgentOSX/XAgentOSX/Source/Modules/PasswordFirefox/
    /Users/kazak/Desktop/Project/XAgentOSX/XAgentOSX/Source/Modules/FileSystem/
    ```
* **核心 Objective-C 类/方法与系统导入符号**：
  * **Objective-C 类与方法**：`Keylogger`、`ScreenShot`、`Password`、`-[Password getFirefoxPassword]`、`-[Keylogger setAccessibilityApplication]`、`+[Launcher generateRandomPathAndName]`、`-[HTTPChannel createRandomSymbols:]`。
  * **关键系统导入符号**：`_AXIsProcessTrustedWithOptions`（辅助功能信任检查）、`_CGEventTapCreate` / `_CGEventTapEnable`（全局键盘监听）、`_CGDisplayCreateImage`（屏幕截屏）、`_AuthorizationExecuteWithPrivileges`（管理员权限执行）、`_sqlite3_bind_int` / `_sqlite3_close`（SQLite 凭据库访问）、`_NSWorkspaceDidActivateApplicationNotification`（前台应用切换监听）。
  * **命令执行与文件框架**：`writeToFile`、`NSTask`、`popen`、`/bin/sh` 与 `Security.framework`。
* **明文仿冒苹果 C2 基础设施清单**：
  ```text
  http://apple-iclods.org/
  http://apple-checker.org/
  http://apple-search.info
  http://apple-uptoday.org/
  http://23.227.196.215/
  ```
* **静态分析边界说明**：`Keylogger`/`ScreenShot`/`Password` 模块符号、未剥离源码路径、导入系统 API 以及 4 个仿冒苹果 C2 域名与 1 个裸 IP 均由本地二进制实测证实；投递鱼叉邮件正文与具体持久化启动配置未包含在当前单包实样中。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立新增网页全文（本地归档 `XAgent/readme.txt` 指向 Bitdefender 2017 年 APT28 `XAgent` 分析报告；关联母事件档案见 `[APT] APT28 XAgent macOS跨平台间谍木马窃取Firefox密码与TCC监控.md`）。
* **真实下载样本**：
  * 主载荷 `XAgent/XAgent` SHA-256：`2a854997a44f4ba7e307d408ea2d9c1d84dde035c5dab830689aa45c5b5746ea`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/XAgent_2a854997a44f_Xagent.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/XAgent_2a854997a44f4ba7.bin`（本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/2a854997a44f4ba7/inner_extracted/2a854997_XAgent`）
