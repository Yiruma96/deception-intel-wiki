# [事件] OSX Pirrit伪装播放器更新向导骗取管理员密码与本地代理流量劫持案

* **攻击类型**：高危权限诱导 · 伪装播放器/通用更新磁盘映像诱导安装并骗取管理员密码提权，随后创建隐藏账户并利用系统包过滤器实施本地代理流量劫持
* **活跃时间与地区**：2015 年底至 2016 年 4 月（载荷解压目录含 `DemoInjector07122015` 日期标识，2016-04-05 由 Cybereason 研究员 Amit Serper 于 Objective-See 公开完整逆向报告） · 全球范围（按受害设备所属国家码差异化劫持首页：`ipinfo.io/country` 返回美/英/西/澳/法/德/印/意/荷/新西兰时跳转 `trovi.com`，其余地区跳转 `search-quick.com`；报告未披露总感染量与获利金额）
* **涉事软件与样本**：
  * **恶意家族**：`OSX/Pirrit`（由 Windows 广告木马 `Pirrit` 基于跨平台 Qt 框架移植至 OS X）
  * **伪装载体与组件**：通过用户双击运行的 `.dmg` 磁盘映像传播（VirusTotal 历史文件名多以 `"Upd"` 结尾，疑似伪装为 Flash 等通用软件更新程序）；主安装包 `DemoUpdater.app`（`Contents/MacOS/DemoUpdater`，安装器 MD5：`85846678ad4dbff608f2e51bb0589a16`）；代理程序包（随机字典词命名，样本示例为 `sizzling.app`，代理 MD5：`70772fccaec011be535d1f41212f755f`）
  * **关联脚本与系统路径**：`/tmp/DemoInjector07122015`、`update2.sh`、`install_injector.sh`、`rec_script.sh`、`/var/tmp/updText.txt`、`/Library/Preferences/com.common.plist`、`/Library/Preferences/com.apple.loginwindow`（写入 `Hide500Users`）、`/etc/pf_proxy.conf`、`/etc/change_net_settings.sh`、`/Library/LaunchDaemons/com.<randomCompanyName>.net-preferences.plist`、`/Library/<companyname>/Contents/MacOS/<companyname>`、隐藏账户（固定 `UID 401`，主目录 `/var/<username>`，硬编码密码 `"test"`）
  * **涉案域名与 C2**：`93a555685cc7443a8e1034efa1f18924.com`（`/v/cld`、`/pd/update-effect`、`/static/pd_files/dit3.tgz`）、`thecloudservices.net`（`/static/pd_files/ok.html`）、`trkitok.com`、`aa625d84f1587749c1ab011d6f269f7d64.com`、`2ff328dcee054f2f9a9a5d7e966e3ec0.com`、`aae219721390264a73aa60a5e6ab6ccc4e.com`、`shorte.st/st/2904deaf2db062b776f39f499bf88ad9/%1`、`trovi.com`、`search-quick.com`
  * **高危权限**：macOS `root` 管理员权限（`sudoers` 提权创建本地系统账户、修改全局网络包过滤规则 `pf`、写入 `/Library/LaunchDaemons/`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（伪装“更新器”磁盘映像投毒）

* **行为序列与强迫交互**：
  1. 攻击者通过网页路过式下载或软件捆绑方式推送伪装为通用更新程序（如 Flash 更新、文件名以 `"Upd"` 结尾）的 `.dmg` 磁盘映像；受害者友人在 IRC 求助案例中即因误装此类更新包而出现网络极度卡顿与后台异常流量。
  2. 受害者打开 `.dmg` 后运行其中的 `DemoUpdater.app`（`Contents/MacOS/DemoUpdater` 为未签名 64 位 Mach-O 可执行文件）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（恶意更新器伪装与命名特征）】**
> * 研究人员结合样本哈希在 VirusTotal 上的多个历史名称（均在文件名末尾附加 `"Upd"`）以及 Malwarebytes 威胁通告指出，该家族通常经由用户主动执行的 `.dmg` 磁盘映像传播，以网页路过式下载并伪装成 Flash 等通用更新程序（`"DemoUpdater"`）诱导点击安装。

#### 阶段 2：安装向导诱导输入管理员密码提权

* **行为序列与强迫交互**：
  1. `DemoUpdater` 启动后，以完成组件或播放器更新安装为由，向处于 `sudoers` 列表中的普通用户弹出管理员密码认证请求，诱导受害者输入开机/管理员密码授予 `root` 权限。
  2. 一旦受害者授权提权，`DemoUpdater` 解密内置域名并执行包内 330 行的 `update2.sh` 脚本（含内嵌 `python -c` 逻辑），全面接管系统配置与后续下载。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（社工提权机制）】**
> * 安全分析指出，该程序未利用任何 OS X 系统漏洞，而是直接利用社会工程学诱骗手段，在伪装更新执行后弹出输入管理员密码的提示框完成向 `root` 权限的提升（`"prompts the user to enter his password, elevating its privileges to root"`；`"does use social engineering to get privilege escalation and eventually take total control of your machine"`）。

#### 阶段 3：隐蔽创建隐藏账户、劫持浏览器首页并部署持久化代理

* **行为序列与强迫交互**：
  1. `update2.sh` 通过 `ioreg -rdl -c IOPlatformExpertDevice` 采集设备硬件 UUID 上报至 `93a555685cc7443a8e1034efa1f18924.com`，查询 `ipinfo.io/country` 判定国家码后，将 Safari、Chrome 与 Firefox 的浏览器首页和默认搜索引擎强制篡改为 `trovi.com` 或 `search-quick.com`。
  2. 随后脚本下载 `dit3.tgz` 解压至 `/tmp/DemoInjector07122015` 并执行 111 行的 `install_injector.sh`。脚本从系统字典 `/usr/share/dict/words` 中随机抽取 3 个英文单词分别作为“公司名”、“产品名（如 `sizzling`）”与“隐藏用户名（如 `ununiformity`）”，以规避固定名称检测。
  3. 安装脚本在本地创建一个 `UID` 固定为 `401`、密码硬编码为 `"test"`、主目录位于 `/var/<username>` 的新账户，将用户名记录在 `/Library/Preferences/com.common.plist` 的 `user_id` 键中，并开启 `/Library/Preferences/com.apple.loginwindow` 的 `Hide500Users` 属性（隐藏所有 `UID < 500` 的账户），使该账户在登录界面与“系统偏好设置-用户与群组”中完全不可见。
  4. 最终将代理应用（如 `sizzling.app`）部署至 `/Library/<companyname>/Contents/MacOS/<companyname>`，并在 `/Library/LaunchDaemons/` 写入 `com.<randomCompanyName>.net-preferences.plist` 实现开机自启。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（全部安装与隐藏账户配置均在后台由 Shell 脚本静默完成）。

![阶段 3 实景（报告原图）：恶意程序释放的 sizzling.app/Contents/MacOS/ 目录，包含无签名 Mach-O 代理程序 sizzling 与重定向脚本 rec_script.sh](../../../../assets/report_screenshots/p1_perm/objective-see-org-d3fc5bc858_b3cc137c.png)

#### 阶段 4：系统级 `pf` 包过滤转发流量与广告注入收割

* **行为序列与强迫交互**：
  1. 开机后，`LaunchDaemon` 以 `root` 权限运行 `/etc/change_net_settings.sh`，通过 `sudo -u` 切换到 `UID 401` 隐藏账户启动本地 HTTP 广告注入代理（监听 `127.0.0.1:9882`），并加载由 `rec_script.sh` 生成的 `/etc/pf_proxy.conf`。
  2. 该配置利用 OS X 内核级数据包过滤器 `pf`（而非像 Windows 版那样仅修改浏览器代理设置），识别默认活动网卡（Wi-Fi 或有线以太网），将所有经该网卡发往外网 **80 端口的 HTTP 流量强制重定向至 `127.0.0.1:9882`**，同时设置放行规则 `pass out proto tcp all user "$HIDDEN_USER"` 以豁免隐藏账户自身代理回源流量，防止死循环。
  3. 受害者在系统无任何可见配置界面、`/Applications` 目录无异常应用的情况下，浏览网页时持续被本地代理注入大量弹窗广告、底层弹窗与点击劫持（Clickjacking）载荷，且网络明显变慢。
* **真实诱骗原话 / 界面文案**：原文未披露注入广告弹窗中的具体文字文案（报告截图展示了网页被强行注入第三方广告窗口的实景现象）。

![阶段 4 实景（报告原图）：rec_script.sh 源码片段，读取 com.common.plist 中的隐藏用户并生成 /etc/pf_proxy.conf 将 80 端口流量重定向至 127.0.0.1:9882](../../../../assets/report_screenshots/p1_perm/objective-see-org-d3fc5bc858_349d04b7.png)

---

### 真实样本静态逆向与代码对抗特征

* **跨平台移植与遗留特征**：`sizzling` 二进制基于 Qt 跨平台框架编译（使用 `QString` 等类），字符串表中仍残留 Windows 注册表路径 `HKEY_LOCAL_MACHINE\SOFTWARE\Pirrit` 及大量与 Windows 版相同的符号和 `shorte.st` 短链，实证其为 Windows 广告木马 `Pirrit` 的 OS X 移植版本。
* **多态字典随机命名与隐匿机制**：`install_injector.sh` 读取 `/usr/share/dict/words` 随机生成公司、产品与账户名，配合 `UID 401` 与 `com.apple.loginwindow` 的 `Hide500Users = Yes` 策略，使恶意代理进程既在图形界面隐身，又避开常规路径特征匹配。
* **系统级 `pf` 透明代理重定向与防环回设计**：`rec_script.sh` 通过 `route get default` 动态提取活动接口，利用 `pf` 内核级转发规则 `rdr pass inet proto tcp from $activeInterface to any port 80 -> 127.0.0.1 port 9882` 劫持全机 HTTP 流量，并以 `pass out proto tcp all user "$HIDDEN_USER"` 精准隔离代理进程自身的出站连接。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Analysis of an Intrusive Cross-Platform Adware; OSX/Pirrit - Objective-See](https://objective-see.org/blog/blog_0x0E.html)
  * [OSX.Pirrit - Malwarebytes Threat Alert](https://www.malwarebytes.com/blog/detections/osx-pirrit)
* [VB2018: How We Reverse Engineered OSX/Pirrit Root Privilege & Traffic Hijacking - Amit Serper (Cybereason)](https://virusbulletin.com/conference/vb2018/abstracts/adware-just-malware-legal-department-how-we-reverse-engineered-osxpirrit-received-legal-threats-and-survived)
* [Cybereason Research on Aggressive Mac Malware OSX.Pirrit Root Access and Persistence](https://www.cybereason.co.jp/blog/security_information_explanation/cyberattack/3923)
