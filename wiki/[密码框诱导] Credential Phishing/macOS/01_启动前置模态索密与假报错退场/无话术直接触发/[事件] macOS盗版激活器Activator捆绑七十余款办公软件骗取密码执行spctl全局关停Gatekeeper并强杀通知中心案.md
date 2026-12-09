# [事件] macOS盗版激活器Activator捆绑七十余款办公软件骗取密码执行spctl全局关停Gatekeeper并强杀通知中心案

* **攻击类型**：高危权限诱导 / 防御规避（盗版软件激活器骗取管理员授权、全局关闭 Gatekeeper 并压制持久化通知）
* **活跃时间与地区**：2024 年 1 月首次发现，2024 年 2 月由 SentinelOne 披露（最早由 Kaspersky 识别） · 全球范围（通过 BT 种子站分发） · 波及 70 余款热门 macOS 商业与生产力软件，VirusTotal 上发现数百个独立感染的 Mach-O 样本（部分初始检出率极低或为零）
* **涉事软件与样本**：恶意家族 `macOS.Bkdr.Activator`；伪装载体涵盖 70 余款盗版商业/办公软件（如 Final Draft、OmniFocus Pro、ForkLift、DaisyDisk、TechSmith Snagit、Rhino-8 等）捆绑的 `Activator.app`（Bundle ID 为 `-.GUI`）；内含 Swift 可执行文件 `GUI`、Objective-C 模块 `tool` 及合法签名的 Python 3.9 安装包，并写入随机 UUID 命名的系统级 LaunchAgent。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：盗版种子引流与双应用捆绑投递

* **行为序列与强迫交互**：
  1. 攻击者通过 BT 种子站分发 70 余款主流 macOS 商业与办公生产力软件的破解版磁盘映像（DMG）。
  2. 磁盘映像内同时放置一个故意保持未激活、无法正常使用的目标应用副本，以及名为 `Activator.app` 的配套“激活程序”，要求用户将两项文件一同拖入 `/Applications` 目录后再启动激活器。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 盗版安装包说明引导用户先将未激活的目标商业软件与 `Activator.app` 同时复制至 `/Applications` 目录，再运行 `Activator.app` 对目标程序执行补丁激活以使其可用。

#### 阶段 2：骗取管理员授权并全局关闭 Gatekeeper

* **行为序列与强迫交互**：
  1. 用户运行 `Activator.app` 后，程序立即弹出系统管理员密码提示框，借软件激活流程索取高权限凭据。
  2. 获得授权后，恶意模块调用系统安全策略工具全局关闭 macOS Gatekeeper 防护，将系统运行策略放宽为允许「Anywhere（任何来源）」应用执行，从而拆除未签名代码拦截防线。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗文案（通过系统常规管理员密码请求交互骗取授权）。

![阶段 2 实景（报告原图）：Activator 样本静态反汇编视图，显示全局关闭 Gatekeeper 的命令字符串及应用程序目录检查逻辑](../../../../assets/report_screenshots/p1_perm/www-sentinelone-com-bdc062fa5e_8f034082.png)

#### 阶段 3：静默部署运行环境与压制系统持久化告警

* **行为序列与强迫交互**：
  1. 程序检测目标主机是否已安装 Python；若缺失，则从自身资源目录释放合法签名的 Python 3.9 安装包至临时目录并由 `tool` 模块完成静默部署。
  2. `tool` 模块执行内嵌脚本强行终止 macOS 通知中心（Notification Center）进程，借此屏蔽系统在新增 LaunchAgent 持久化项时弹出的后台项目安全告警。
  3. 恶意程序随后在系统 LaunchAgents 目录写入以运行时 UUID 命名的启动配置以建立持久化，并利用 `NSUserDefaults` 中的 `lastExecutedScriptHash` 键值校验远程脚本是否已执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：多阶段隐蔽载荷拉取与远程控制

* **行为序列与强迫交互**：
  1. 作为一阶段安装与下载器，`tool` 模块构造硬编码域名并通过查询 DNS TXT 记录获取编码片段。
  2. 片段在内存中解码解密后还原出下载脚本，进一步从远程服务器拉取终阶段载荷；在已观测案例中，最终载荷为可执行任意命令的 Python 后门，具备构建 macOS 僵尸网络或规模化投递其他恶意软件的潜力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **双二进制架构与可信运行时滥用**：`Activator.app` 将界面入口（Swift 编写的 `GUI`）与后台提权执行体（Objective-C 编写的 `tool`）分离，并随包附带合法签名的 Python 3.9 安装器，借助正规解释器环境承载后续恶意逻辑以降低环境依赖。
* **针对性拆盾与通知压制**：除在获得管理员授权后全局废除 Gatekeeper 校验外，该家族专门针对新版 macOS 的后台持久化登录项通知机制，在注册 LaunchAgent 前主动强杀通知中心进程以实现静默驻留。
* **偏好配置去重与隐蔽信道**：罕见地借用系统标准偏好存储接口（`NSUserDefaults`，Bundle ID `-.GUI`）追踪载荷哈希，并结合 DNS TXT 信道动态分发加密指令，提高动态变更载荷的灵活性。
* **端侧防御缓解方向**：企业终端应禁止安装非官方渠道及盗版磁盘映像，重点拦截非管理员交互终端调用全局关闭 Gatekeeper、异常终止通知中心进程以及写入随机 UUID 命名 LaunchAgent 的高危行为链，并结合偏好配置审计排查残留感染痕迹。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Backdoor Activator Malware Spreads via 70+ Torrented macOS Apps Using spctl Master-Disable & Notification Center Kill - SentinelOne](https://www.sentinelone.com/blog/backdoor-activator-malware-running-rife-through-torrents-of-macos-apps)
  * [macOS.Bkdr.Activator Disables Gatekeeper Across Compromised Productivity Software - SecurityBrief](https://securitybrief.co.uk/story/sentinelone-discovers-new-macos-malware-threatening-software-integrity)
