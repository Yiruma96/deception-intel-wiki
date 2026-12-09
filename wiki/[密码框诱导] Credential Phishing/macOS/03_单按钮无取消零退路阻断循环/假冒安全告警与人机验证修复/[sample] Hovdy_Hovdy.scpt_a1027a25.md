# [sample] Hovdy (AsTHT) macOS AppleScript 虚假认证报错与无取消单按钮密码框提权后门（`a1027a250677`）

* **攻击类型**：密码框诱导 · macOS AppleScript 原生假密码框（冷启动虚假文件损坏/认证错误恐吓 + 剥离取消键单按钮死循环索密）与系统级持久化后门
* **活跃时间与地区**：2020 年披露并收录于 Objective-See 恶意样本库（对应 Sophos 命名 `OSX/Hovdy-A`） · 面向 macOS 桌面终端用户
* **涉事软件与样本**：
  * **恶意家族**：`Hovdy (AsTHT)`（macOS 平台，Sophos `OSX/Hovdy-A`）
  * **载体与伪装标识**：归档包 `Hovdy (AsTHT).zip` 内含 `Hovdy (AsTHT)/Hovdy.scpt`（`57,747` 字节明文 AppleScript 脚本，无应用签名门槛）及 `readme.txt`；弹窗图标冒充 Apple 系统认证修复与软件更新（脚本全局变量 `padlock_icon`、`software_update_icon`）
  * **下载工具与 C2 通道**：外联下载键盘记录工具包 `hxxp://logkext[.]googlecode[.]com/files/logKext[.]pkg[.]zip`，公网 IP 探测 `hxxp://www[.]whatismyip[.]com/automation/n09230945[.]asp` 与 `ipid[.]shat[.]net`，动态域名解析更新 `hxxp://www[.]sitelutions[.]com/dnsup?user=`（脚本变量 `DDNS_URL` / `masters_DDNS`），内置 `Rvnc`/`Rshell` 反连端口（`masters_netcat_port`、`masters_VNC_port`）与 `phpshell_path`
  * **样本 SHA-256**：`a1027a250677110c3dacc08eb18d79db7fca636f6d4631f06cccb0770a4350bc`（本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Hovdy_(AsTHT)_a1027a250677110c.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：ZIP 脚本投递与冷启动虚假认证报错恐吓

* **行为序列与强迫交互**：
  1. 攻击者通过压缩包 `Hovdy (AsTHT).zip` 投递未签名 AppleScript 脚本 `Hovdy.scpt`；用户双击运行后由系统 `osascript` / AppleScript 解释器直接执行，绕过常规 `.app` 代码签名检查。
  2. 脚本冷启动不展示任何正常应用功能，直接渲染高恐吓性的虚假文件损坏与认证报错提示（在部分在野变体中对弹窗标题和正文采用 `defuxor(...)` XOR 混淆以逃避静态关键词扫描），声称文件无法修复且发生认证错误，迫使受害者立刻配合“修复认证”。
* **真实诱骗原话 / 界面文案**：

> **【样本深度记录的冷启动虚假认证报错原话】**
> * `"An authentication error has occurred. The file could not be repaired!"`（发生认证错误。文件无法修复！）
>
> **【同序列 macOS 兼容/修复恐吓页典型话术（参照实景）】**
> * `"The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing."`（由于兼容性问题无法打开该文件。这通常发生在缺少所需组件或扩展时。）

![阶段 1 实景（同行为序列 macOS 虚假文件损坏/兼容性报错恐吓参照）：冷启动声称文件因缺失组件或错误无法打开，引导用户触发后续修复与授权步骤](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

#### 阶段 2：挂锁图标伪装与无取消单按钮密文密码框强迫索密

* **行为序列与强迫交互**：
  1. 随后脚本调用原生 `display dialog`，挂载系统挂锁图标（变量 `padlock_icon`）并启用密文掩码输入（`with hidden answer`），诱导受害者输入开机管理员密码（存入变量 `my_password`）。
  2. 该对话框仅设置单一确认按钮 **`buttons {"OK"} default button "OK"`**，完全剥离 `Cancel` / 跳过按钮退路，并在后台校验当前账户是否具备管理员或 root 权限（`i_am_an_admin`、`i_have_root_access`），形成强迫提交机制。
* **真实诱骗原话 / 界面文案**：

> **【单按钮密码框界面按钮文案】**
> * `"OK"`（确定 —— 仅设单一确认键，无取消按钮）
>
> **【同序列 macOS 无取消单按钮 `System Preferences` 索密框典型文案（参照实景）】**
> * `"Required Application Helper. Please enter password for continue."` / `"Continue"`（需要应用程序助手。请输入密码以继续。 / 继续）

![阶段 2 实景（同行为序列 macOS 单按钮 `System Preferences` 密码框参照）：带有橙色系统挂锁图标、密文输入框与单一蓝色 `Continue` 按钮，无取消退路](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_step1.png)

#### 阶段 3：伪造软件更新重启掩护与管理员提权、隐藏 UID-0 账户创建

* **行为序列与强迫交互**：
  1. 在夺取密码后，脚本弹出挂载软件更新图标（`software_update_icon`）且仅提供 **`buttons {"Restart"} default button "Restart"`** 的伪更新完成提示窗口，掩护后台执行的系统级篡改。
  2. 脚本利用截获的凭据显式调用 `/usr/bin/sudo`（配合 `launchctl`、`dscl` 等系统工具，以及标准提权路径）获取 root 控制权，枚举 `/Users` 目录并创建隐藏的 UID 0 管理员账户（`hidden_admin_username` / `hidden_admin_password_hash`，home 目录设于 `/var/root` 并加入 `admin` 与 `wheel` 组）。
* **真实诱骗原话 / 界面文案**：

> **【伪造软件更新重启掩护弹窗按钮原话】**
> * `"Restart"`（重新启动 —— 仅设单一重启按钮作为后台提权掩护）

#### 阶段 4：分钟级 Cron 持久化、守护进程篡改、键盘记录与远控外传

* **行为序列与强迫交互**：
  1. **多路径持久化**：脚本读取 `crontab -l` 并通过 `crontab /var/tmp/cronappend` 写入每分钟执行一次的定时任务（`*/1 * * * *`）；同时利用 `/usr/bin/sudo` 篡改系统守护进程与自启动项（含 `com.apple.syslogd.plist`、`LaunchDaemons/ssh.plist`、`SystemLoginItems`、`launch_path` 及自身迁移 `move_myself`）。
  2. **窃密与工具拉取**：下载安装键盘记录工具 `logKext.pkg.zip`，执行静默全屏截屏（`screencapture -xmC`）并收集系统散列、账户文件与 `/Documents/` 数据（`OSX_hashes`、`accounts_file`、`ip_addresses`）。
  3. **DDNS 回连与反连后门**：通过 `whatismyip.com` 与 `ipid.shat.net` 探测公网 IP 并经 `sitelutions.com` 动态域名（`DDNS_URL` / `masters_DDNS`）上报，同时内置 `Rvnc` / `Rshell` 反连通道（`masters_netcat_port`、`masters_VNC_port`）与网页壳路径（`phpshell_path`）供攻击者长期远程控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本阶段全部在后台静默执行）。

---

### 真实样本静态逆向与代码对抗特征

* **载体格式与版本标记**：
  * `Hovdy (AsTHT).zip` 解包后包含 `Hovdy (AsTHT)/Hovdy.scpt` 与 `readme.txt`；其中 `Hovdy.scpt` 为 `57,747` 字节明文 AppleScript 文本（文件头为横幅注释，magic 字节为 `2d2d2d2d`，头部注释自述 `"incomplete, still in progress v0.5 not posted"`）。
* **静态提取的 AppleScript 全局变量与反检测逻辑**：
  * **界面伪装与索密变量**：`padlock_icon`、`software_update_icon`、`my_password`、`i_am_an_admin`、`i_have_root_access`。
  * **隐藏管理员与持久化变量**：`hidden_admin_username`、`hidden_admin_password_hash`、`SystemLoginItems`、`launch_path`、`move_myself`。
  * **窃密与远控变量**：`DDNS_URL`、`masters_DDNS`、`masters_number`、`masters_netcat_port`、`masters_VNC_port`、`OSX_hashes`、`accounts_file`、`phpshell_path`。
  * **在野变体字符串混淆**：部分变体引入自定义 XOR 解密函数 `defuxor(the_message)` / `defuxor(the_title)` 对弹窗标题与正文加密，运行期渲染至对话框时再还原为明文。
* **实测系统调用与外联 C2 指标**：
  * **提权与持久化命令**：`/usr/bin/sudo`、`launchctl`、`dscl`（枚举 `/Users`、创建 `UniqueID 0` 与 `/var/root` 主目录账户）、`crontab -l`、`crontab /var/tmp/cronappend`（`*/1 * * * *`）、`com.apple.syslogd.plist`。
  * **载荷下载与外联地址（已脱敏）**：`hxxp://logkext[.]googlecode[.]com/files/logKext[.]pkg[.]zip`、`hxxp://www[.]sitelutions[.]com/dnsup?user=`、`hxxp://www[.]whatismyip[.]com/automation/n09230945[.]asp`、`ipid[.]shat[.]net`，以及内置 `Rvnc` / `Rshell` 反连脚本。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Objective-See](https://objective-see.org/malware.html)
* **真实下载样本**：
  * **SHA-256**：`a1027a250677110c3dacc08eb18d79db7fca636f6d4631f06cccb0770a4350bc`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Hovdy_(AsTHT)_a1027a250677110c.zip`（原始落盘路径：[Hovdy (AsTHT).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Hovdy%20%28AsTHT%29.zip)）
