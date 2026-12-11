# [事件] Hovdy（AsTHT）冷启动假认证损坏报错单按钮胁迫macOS管理员密码与静默截屏

* **攻击类型**：macOS 脚本后门与假系统认证弹窗凭据诱导 · 无签名 AppleScript（`Hovdy.scpt`）经字符替换混淆掩蔽界面文本 + 系统挂锁/软件更新图标伪造假修复弹窗 + 剥离取消退路单按钮强迫索取管理员密码与提权留门
* **活跃时间与地区**：最早按 Mac OS X 10.4.11 PPC 环境开发测试，2020 年披露为 `OSX/Hovdy-A` 并于 2023 年 3 月 27 日归档收录于 Objective-See macOS 恶意样本库 · 面向桌面 macOS 用户（本地归档实样脚本文件头标明未完成开发模板 `v0.5`）
* **涉事软件与样本**：
  * **恶意家族**：`Hovdy`（又名 `AsTHT`，Sophos 检测名 `OSX/Hovdy-A`）
  * **伪装载体与系统图标**：归档包 `Hovdy (AsTHT).zip` 内含 `Hovdy.scpt`（`57,747` 字节明文 AppleScript）与 `readme.txt`；直接引用系统组件图标 `Security.icns`（挂锁图标 `padlock_icon`）与 `Software Update.icns`（`software_update_icon`）冒充系统软件更新与偏好设置修复
  * **关联工具与网络特征（已脱敏）**：内置 `phpshell-2.1` 网页壳路径、计划集成 `logKext`（`hxxp://logkext[.]googlecode[.]com/files/logKext[.]pkg[.]zip`）、公网 IP 探测（`hxxp://www[.]whatismyip[.]com/automation/n09230945[.]asp`、`ipid[.]shat[.]net`）与 `sitelutions[.]com` 动态域名更新（模板默认 `masters_DDNS = "localhost"`、`masters_VNC_port = "6879"`、`masters_netcat_port = "6880"`）
  * **本地归档实样 SHA-256**：`a1027a250677110c3dacc08eb18d79db7fca636f6d4631f06cccb0770a4350bc`（本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Hovdy_(AsTHT)_a1027a250677110c.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：脚本归档投递与无业务前提启动

* **行为序列与强迫交互**：
  1. 攻击者通过压缩包 `Hovdy (AsTHT).zip` 分发未签名的 AppleScript 脚本载荷 `Hovdy.scpt`。
  2. 用户运行脚本后不展现任何合法应用主界面，直接进入 `dupe_user()` 认证诱导流程；脚本在执行期通过内置 `defuxor()` 字符映射函数将硬编码混淆字符串还原为系统风格提示语，规避静态关键词扫描。
* **真实诱骗原话 / 界面文案**：本阶段以启动与字符串解混淆为主，弹窗界面文案集中呈现于阶段 2。

#### 阶段 2：挂锁单按钮假修复弹窗强迫索密与四次失败报错恐吓

* **行为序列与强迫交互**：
  1. 若当前账号属于管理员组，脚本在循环内调用原生 `display dialog`，挂载系统 `Security.icns` 挂锁图标与密文密码框（`with hidden answer`），声称检测到损坏的偏好设置文件须立即修复，且**仅提供单一 `"OK"` 按钮**，完全剥离 `Cancel` 取消退路。
  2. 恶意脚本随即以捕获的 `my_password` 测试管理员提权是否成功；若密码错误（前 3 次），立即弹出同样仅含 `"OK"` 按钮的报错提示逼迫用户重输。
  3. 若连续尝试至第 4 次仍失败，脚本弹出明文编写的严重认证故障警告，制造文件彻底损坏的焦虑感并退出当前循环。
* **真实诱骗原话 / 界面文案**：

> **【本地实样 `Hovdy.scpt` 解码还原的初始假修复索密弹窗原话】**
> * 标题：`"Software Update requires your password."`（软件更新需要您的密码。）
> * 正文：`"A corrupt preference file has been detected and must be repaired. Enter yourpassword to continue:"`（检测到损坏的偏好设置文件且必须修复。请输入您的密码以继续：）
> * 按钮：`"OK"`（仅设唯一确认键，无取消按钮）
>
> **【密码校验失败与第 4 次重试后的认证损坏恐吓弹窗原话】**
> * 输错重试提示（`defuxor` 解码）：`"Incorrect password. Click Ok to try again."`（密码错误。点击 Ok 重试。）
> * 第 4 次失败明文弹窗（`tries is 4`）：`"An authentication error has occurred. The file could not be repaired!"`（发生认证错误。文件无法修复！）

#### 阶段 3：伪造软件更新重启弹窗掩护系统级提权篡改

* **行为序列与强迫交互**：
  1. 一旦成功验证管理员密码并获取 root 执行能力，脚本在后台执行系统级配置篡改：创建隐藏 UID 0 管理员账户（默认用户名 `nobodyd`）、调整防火墙端口、卸载系统日志守护进程 `com.apple.syslogd.plist` 并启用 `ssh.plist` 与 Apple 远程桌面（ARD / VNC）访问权限。
  2. 完成上述操作后，脚本调用 `restart()` 弹出挂载 `Software Update.icns` 图标且**仅含单一 `"Restart"` 按钮**的假更新完成提示窗，诱导用户重启以掩盖提权改动。
* **真实诱骗原话 / 界面文案**：

> **【本地实样 `Hovdy.scpt` 解码还原的伪更新重启掩护弹窗原话】**
> * 标题：`"Software Update"`（软件更新）
> * 正文：`"The update(s) were installed successfully. You should restart your computer now."`（更新已安装成功。您现在应当重启电脑。）
> * 按钮：`"Restart"`（仅设唯一重启按钮，掩护触发重启命令）

#### 阶段 4：持久化驻留、凭据收割与模板化后门能力

* **行为序列与强迫交互**：
  1. 脚本利用 `crontab` 注册每分钟级自启动任务、尝试向 `/Library/WebServer/Documents/` 写入 `phpshell.php` 及部署 `logKext` 键盘记录模块，并配置 `OSXvnc-server` / Bash 反向连接与 `sitelutions.com` 动态域名上报公网 IP。
  2. 本地实样 `Hovdy.scpt` 末尾亦包含 `screencapture -xmC` 静默截屏逻辑的注释占位代码行（标注处于 `v0.5` 开发中模板状态），体现同类变体结合屏幕窃密的后门演进意图。
* **真实诱骗原话 / 界面文案**：原文及本地实样未在本阶段设置前端界面话术（均在后台静默执行或以注释模板保留）。

---

### 真实样本静态逆向与代码对抗特征

* **字符替换混淆与原生弹窗胁迫机制（高阶战术归类：执行、防御规避、凭据访问）**：
  * 本地归档样本 `Hovdy.scpt` 头部注释标明 `"AppleScript trojan horse template (incomplete, still in progress v0.5 not posted)"`；其内置 `fuxor()` / `defuxor()` 并非位异或算法，而是基于 `tr` 命令的双密钥字符替换映射（`key1` / `key2`），用于在静态层面隐蔽弹窗标题、正文及外联指令字符串，但在调用 `display dialog` 时实时还原为明文。
  * **交互剥夺模式**：`dupe_user()` 与 `restart()` 均显式指定单按钮布局（`buttons {"OK"}` 与 `buttons {"Restart"}`）并借助 `with hidden answer` 采集密码，配合系统自带 `Security.icns` 与 `Software Update.icns` 资源路径构建高可信度视觉伪装。
* **提权与后门模块架构**：
  * 样本通过 `do shell script ... with administrator privileges` 检验 `$UID = 0` 并落盘明文口令至 `/Users/Shared/SC Info/.accounts`，随后借助 `sudo`、`dscl` / `niutil`、`launchctl` 与 `kickstart` / `systemsetup` 开放远程管理与隐藏超级用户。
  * （注：参考清单中 Sophos 历史分析链接已返回 `404 Not Found`，本档案的技术机制与引号原话已依据 Objective-See 收录的本地实样 `Hovdy.scpt` 逐行核验校正。）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Sophos Threat Analysis: OSX/Hovdy-A Detailed Analysis](https://www.sophos.com/en-us/threat-center/threat-analyses/viruses-and-spyware/OSX~Hovdy-A/detailed-analysis.aspx)
  * [Objective-See macOS Malware Collection: Hovdy (AsTHT)](https://objective-see.org/malware.html)
* **真实下载样本**：
  * **SHA-256**：`a1027a250677110c3dacc08eb18d79db7fca636f6d4631f06cccb0770a4350bc`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Hovdy_(AsTHT)_a1027a250677110c.zip`（关联解包脚本：`corpus/samples/unpacked/a1027a250677110c/inner_extracted/4f829c3b_Hovdy.scpt`）
