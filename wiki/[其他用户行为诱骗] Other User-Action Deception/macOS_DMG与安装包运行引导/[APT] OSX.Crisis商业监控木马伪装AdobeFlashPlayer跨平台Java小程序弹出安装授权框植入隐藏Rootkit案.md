# [APT] OSX.Crisis商业监控木马伪装AdobeFlashPlayer跨平台Java小程序弹出安装授权框植入隐藏Rootkit案

* **攻击类型**：高危权限诱导与跨平台载体投递（伪装 Adobe Flash Player 命名 Java Applet + 社会工程诱骗批准安全授权弹窗 + 静默释放 Rootkit 与应用插桩监控木马）
* **活跃时间与地区**：2012 年 7 月（Intego 病毒研究团队于 2012 年 7 月 24 日首次披露 `OSX/Crisis`，7 月 25 日披露跨平台 Java Applet 安装机制及商业来源） · 主要面向美国与欧洲销售的定向监控工具（面向政府监控部门，并据报道曾售予多家银行及至少一家商业公司） · 单套商业监控套件售价高达 `€200,000`（20 万欧元），属于高成本定向攻击而非大规模泛滥威胁
* **涉事软件与样本**：
  * **恶意家族与商业软件源头**：`OSX/Crisis`；代码特征指向售价约 20 万欧元的商业监控软件包 `Remote Control System DaVinci`
  * **伪装载体文件名**：跨平台 Java 小程序（Java Applet）：`adobe.jar`、`AdobeFlashPlayer.jar`
  * **受篡改/插桩监控的本地应用**：`Adium`、`Skype`、`Microsoft Messenger`、`Firefox`、`Safari`（浏览器监控）及系统工具 `Activity Monitor`（活动监视器）
  * **样本哈希 / 域名**：本次披露的 Intego 报告未公开具体文件 SHA-256/MD5 哈希与 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：通过网页或定向场景投递伪装 Adobe 品牌的跨平台 Java 小程序

* **行为序列与强迫交互**：
  1. 攻击者面向特定高价值目标分发命名为 `adobe.jar` 或 `AdobeFlashPlayer.jar` 的跨平台 Java Applet 安装器（利用 Java 在多操作系统通用特性，但自 OS X 10.7 起系统默认不再预装 Java，故在未装 Java 的系统上还可能存在其他投递路径）。
  2. 攻击者刻意采用 Adobe 与 Flash Player 命名体系建立初始品牌信任，诱导目标加载触发该 Java Applet。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：浏览器/Java 运行环境弹出请求安装权限的授权确认框

* **行为序列与强迫交互**：
  1. 当该 Java Applet 在目标主机尝试运行时，系统/Java 运行环境向用户弹出请求授权运行的警告对话框（`requesting user permission to install`），显示伪装后的 `adobe` / `AdobeFlashPlayer` 安装器标识。
  2. 攻击者依赖社会工程欺骗用户信任 Adobe 品牌弹窗并点击批准运行，从而绕过无交互安装的限制开启感染链。
* **真实诱骗原话 / 界面文案**：

> **【伪装安装包文件名】**
> * `adobe.jar`
> * `AdobeFlashPlayer.jar`
>
> **【原文转述话术】**
> * 攻击者利用 `adobe.jar` 与 `AdobeFlashPlayer.jar` 文件名获取用户信任（"pointing towards a focus on gaining the user's trust"）；当 Java Applet 运行时界面弹出安全警告框请求用户授予安装/运行权限（"the alert the user sees when the Java Applet runs, requesting user permission to install"），依赖社会工程诱骗 Mac 用户点击批准运行。

#### 阶段 3：系统环境识别与静默植入 Rootkit 隐藏后门

* **行为序列与强迫交互**：
  1. 用户批准运行该 Java Applet 后，安装器首先检测当前运行的操作系统类型是 Windows 还是 OS X。
  2. 若判定为 OS X 环境，小程序随即静默执行感染链：释放后门组件并加载 Rootkit 将恶意进程及文件隐藏，同时对系统工具 `Activity Monitor`（活动监视器）打补丁使其隐藏自身踪迹，降低用户发现与移除木马的概率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：多应用插桩监听通信与回连控制服务器

* **行为序列与强迫交互**：
  1. 后门与控制服务器建立通信等待指令，同时对多款常用通信与浏览器软件（`Adium`、`Skype`、`Microsoft Messenger`、`Firefox`）进行补丁篡改以实施深度监听。
  2. 攻击者借助木马实现以下全维度窃密能力：
     * 监听 `Skype` 音频流量并录制所有语音通话与会话；
     * 监控 `Safari` 与 `Firefox` 浏览器，记录访问 URL 并截取屏幕截图；
     * 记录 `Microsoft Messenger` 与 `Adium` 中的即时通讯聊天消息；
     * 读取并将本地文件内容外传回控制服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨平台系统判别分发**：Java Applet（`adobe.jar` / `AdobeFlashPlayer.jar`）入口包含操作系统检测分支，用于区分 Windows 与 OS X 宿主环境并投递对应平台的载荷。
* **商业监控套件代码特征**：逆向分析显示其代码片段属于商业监控套装 `Remote Control System DaVinci`。
* **Rootkit 隐身与二进制补丁对抗**：
  * 在 OS X 端静默安装后加载 Rootkit 对自身后门实施隐藏；
  * 对系统原生的 `Activity Monitor`（活动监视器）进行运行时/文件补丁以隐藏恶意进程；
  * 对 `Adium`、`Skype`、`Microsoft Messenger` 及 `Firefox` 实施程序补丁，直接从宿主进程内部拦截语音流、聊天记录及浏览器 URL/屏幕图像（注：Intego 原文以文字描述了上述逆向发现与行为，未公开原始反汇编代码及样本哈希）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [More on OSX/Crisis Advanced Spy Tool: Fake Adobe Flash Installer Alert](https://www.intego.com/mac-security-blog/more-on-osxcrisis-advanced-spy-tool)
