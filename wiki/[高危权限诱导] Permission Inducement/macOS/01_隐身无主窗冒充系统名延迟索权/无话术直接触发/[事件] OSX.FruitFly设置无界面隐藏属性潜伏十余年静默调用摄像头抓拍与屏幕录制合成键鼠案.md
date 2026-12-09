# [事件] OSX.FruitFly设置无界面隐藏属性潜伏十余年静默调用摄像头抓拍与屏幕录制合成键鼠案

* **攻击类型**：高危权限诱导与隐蔽监控后门（无界面 `NSUIElement` 隐藏驻留 · 摄像头抓拍、静默截屏与远程合成键鼠操控）
* **活跃时间与地区**：2017 年 1 月首次公开披露（代码注释与关联样本显示至少自 2013–2014 年 Yosemite 前即长期潜伏） · 北美与全球 · 首批发现针对生物医学研究中心及日常 macOS 用户
* **涉事软件与样本**：
  * 恶意家族：`OSX.FruitFly`（Apple 命名）/ `OSX.Backdoor.Quimitchin`（Malwarebytes 命名），含变体 A 与 `OSX/FruitFly.B`
  * 核心载荷与持久化文件：`~/.client`（SHA-256：`ce07d208a2d89b4e0134f5282d9df580960d5c81412965a6d1a0786b27e7f044`）、`~/fpsaud`（变体 B）、`~/Library/LaunchAgents/com.client.client.plist`（SHA-256：`83b712ec6b0b2d093d75c4553c66b95a3d1a1ca43e01c5e47aae49effce31ee3`）
  * 派生横向组件：`macsvc`（SHA-256：`b556c04c768d57af104716386fe4f23b01aa9d707cbc60385895e2b4fc08c9b0`）、`afpscan`（SHA-256：`bbbf73741078d1e74ab7281189b13f13b50308cf03d3df34bc9f6a90065a4a55`）
  * 关联 Windows 同源样本 SHA-256（2013 年）：`94cc470c0fdd60570e58682aa7619d665eb710e3407d1f9685b7b00bf26f9647`、`694b15d69264062e82d43e8ddb4a5efe4435574f8d91e29523c4298894b70c26`
  * C2 基础设施：`99.153.29.240`、`eidk.hopto.org`（no-ip.com 动态域名）

---

### 攻击链路完整还原

#### 阶段 1：接触与投递（隐蔽潜伏与未披露初始入口）

* **行为序列与强迫交互**：
  1. 2017 年 1 月，某生物医学研究中心 IT 管理员发现受控 Mac 存在异常外联流量并上报，进而揭露已潜伏数年的 `OSX.FruitFly`。
  2. 权威报告指出其确切初始感染渠道尚未最终查明，推测通过邮件附件、木马化应用或诱骗下载执行的恶意广告/弹窗等方式落地。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：无界面属性隐藏驻留（Dock 无图标伪装）

* **行为序列与强迫交互**：
  1. 木马在用户主目录写入隐藏 Perl 主控脚本（变体 A 为 `~/.client`，变体 B 为 `~/fpsaud`），并在 `~/Library/LaunchAgents/com.client.client.plist` 注册自启动项。
  2. 启动配置设置 `KeepAlive` 与 `RunAtLoad` 为真，同时将 `NSUIElement` 设为 `1`；其随后释放并运行的 Java 类亦配置 `apple.awt.UIElement=true`，确保进程运行期间在 macOS Dock 程序坞及菜单栏中不展示任何可见图标。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：静默硬件调用（摄像头抓拍与屏幕快照）

* **行为序列与强迫交互**：
  1. 混淆 Perl 主脚本从自身 `__DATA__` 尾部段提取并释放一个 Mach-O 二进制程序、第二段 Perl 脚本及一个 Java 类至 `/tmp/` 目录执行。
  2. 木马通过 `uptime` 等指令探测系统活跃状态，调用 Mach-O 组件中的早期 QuickTime 图像采集接口静默访问摄像头抓拍用户画面，并通过 `screencapture` 及 Java 组件以 PNG 格式高频抓取桌面屏幕快照回传 C2。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：远程合成键鼠操控与内网横向探测

* **行为序列与强迫交互**：
  1. 远端操作者接收屏幕画面与光标位置后，借助内置 Java `Robot` 组件及底层 `CGEvent` 事件接口注入合成鼠标移动、左键点击与键盘按键输入，实现对受害者桌面界面的远程交互操控。
  2. 此外，木马从 C2 拉取 `macsvc`（利用 mDNS 测绘局域网设备 IPv4/IPv6 与端口）及 `afpscan` 脚本尝试连接内网相邻主机。

![阶段 4 实景（报告原图）：FruitFly 内嵌 Java 类调用 Robot.keyPress 与 keyRelease 合成键盘输入](../../../../assets/report_screenshots/p1_perm/www-malwarebytes-com-c043182298_4a059aef.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **无界面配置与跨平台遗留结构**：LaunchAgent 属性列表 `com.client.client.plist` 显式声明 `NSUIElement=1`，Java 载荷配合 `apple.awt.UIElement=true` 实现 UI 隐身；混淆 Perl 主体同时兼容 macOS（`screencapture`、`uptime`）与 Linux（`xwd`、`/proc/uptime`）命令路径，呈现多平台早期代码演化特征。
* **高龄多媒体接口规避与合成输入机制**：内嵌 Mach-O 模块调用源自 pre-OS X 时代的 QuickTime Sequence Grabber 废弃接口（如 `SGGetChannelDeviceList`、`SGStartRecord`、`QTNewGWorld` 等）并静态编入 1998 年版 `libjpeg` 编码库，客观上绕过了仅关注现代 AVFoundation 框架的行为检测规则；Objective-See 通过定制 C2 协同键鼠监听验证到其会生成 `kCGEventKeyDown`、`kCGEventKeyUp`、`kCGEventLeftMouseDown`、`kCGEventLeftMouseUp` 合成系统事件，结合 Java `java.awt.Robot` 完成远程桌面接管。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New Mac backdoor using antiquated code: OSX.FruitFly](https://www.malwarebytes.com/blog/news/2017/01/new-mac-backdoor-using-antiquated-code)
  * [Mac Malware of 2017 Comprehensive Technical Review](https://objective-see.org/blog/blog_0x25.html)
