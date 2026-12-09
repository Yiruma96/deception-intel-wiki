# [事件] OSX.Trojan.iServices寄生完整可用盗版iWork办公套件安装器借标准安装输密植入系统级root僵尸后门案

* **攻击类型**：高危权限诱导 · 盗版软件供应链捆绑与标准安装提权搭便车（Trojanized Installer）
* **活跃时间与地区**：2009 年 1 月 22 日公开披露 · 全球范围（通过 BT 种子追踪器等盗版软件站点传播） · 定量指标：截至美东时间 2009 年 1 月 22 日早 6 时，已有至少 20,000 名用户下载了该恶意安装包
* **涉事软件与样本**：伪装宿主应用：完整且功能正常的盗版 Apple iWork 09 办公套件安装器；恶意捆绑子包：`iWorkServices.pkg`；恶意家族：`OSX.Trojan.iServices.A`（Intego 命名）；系统级持久化路径：`/System/Library/StartupItems/iWorkServices`（具有 `root` 读写执行权限）；发现机构：Intego

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与下载引流

* **行为序列与强迫交互**：
  1. 攻击者将原本完整且可正常使用的 Apple iWork 09 办公套件安装器进行重打包，在其中额外夹带了一个名为 `iWorkServices.pkg` 的恶意附加安装包。
  2. 攻击者将该木马化盗版安装包上传并分发至 BitTorrent 种子追踪器（BitTorrent trackers）及其他提供盗版软件下载链接的站点，短时间内吸引至少 20,000 名 Mac 用户下载。
* **真实诱骗原话 / 界面文案**：原文未披露种子站点或发布页面的具体宣传文案。

#### 阶段 2：启动标准安装流程与管理员密码诱导

* **行为序列与强迫交互**：
  1. 受害者打开下载的 iWork 09 安装器准备安装办公套件。
  2. 安装器按 Mac 软件标准安装流程向用户弹出管理员密码请求框。由于安装正版大型办公套件本身就需要管理员授权，受害者未起疑心并在提示框中输入管理员密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 盗版 iWork 09 安装器以正常安装 Apple iWork 09 办公套件的名义向用户请求输入管理员密码（原文描述为“The installer for the Trojan horse is launched as soon as a user begins the installation of iWork, following the installer’s request of an administrator password”）。

#### 阶段 3：借合法授权上下文静默植入系统保留区

* **行为序列与强迫交互**：
  1. 用户刚输入管理员密码开始安装 iWork 09，`iWorkServices.pkg` 木马安装程序随即借用同一提权会话同步启动安装。
  2. 恶意程序在安装过程中将后门作为开机启动项写入 `/System/Library/StartupItems/iWorkServices`——该目录正常情况下专门保留给苹果官方系统启动项使用。
  3. 凭借用户授予的管理员权限，恶意启动项在该路径下获得了 `root` 级别的读、写、执行（read-write-execute）最高权限。
  4. 正常的 iWork 09 办公套件同时完成安装且可正常使用，掩盖了后台植入木马的异常。
* **真实诱骗原话 / 界面文案**：原文未披露安装过程中的额外欺骗性文案。

#### 阶段 4：C2 回连、载荷更新与 DDoS 僵尸网络操控

* **行为序列与强迫交互**：
  1. 被植入的恶意软件通过互联网连接至远端服务器，向攻击者发出设备已被感染上线（alerted that this Trojan horse is installed）的信号。
  2. 攻击者借此获得远程连接至受感染 Mac 并执行各类远程操作的能力。
  3. 后续情报更新证实，`OSX.Trojan.iServices.A` 还会主动下载新代码并将受感染设备编入僵尸网络（botnet），受控对特定网站发起分布式拒绝服务（DDoS）攻击。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段涉及界面话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mac Trojan Horse OSX.Trojan.iServices.A Found in Pirated Apple iWork Installer - Intego](https://www.intego.com/mac-security-blog/mac-trojan-horse-osxtrojaniservicesa-found-in-pirated-apple-iwork-09)
