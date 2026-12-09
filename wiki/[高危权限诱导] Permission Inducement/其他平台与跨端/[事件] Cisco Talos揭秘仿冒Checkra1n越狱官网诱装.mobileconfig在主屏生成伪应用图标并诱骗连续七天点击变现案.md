# [事件] Cisco Talos揭秘仿冒Checkra1n越狱官网诱装.mobileconfig在主屏生成伪应用图标并诱骗连续七天点击变现案

* **攻击类型**：仿冒官方工具下载站诱导安装 iOS 配置描述文件（`.mobileconfig`）· 主屏 SpringBoard 伪装 Web Clip 书签图标实施广告点击欺诈（Click Fraud）与第三方应用引流变现
* **活跃时间与地区**：2019 年 10 月至 11 月前后（继 `checkm8` 漏洞公开次月、正版 Checkra1n 越狱工具尚在开发发布前夕；报道发布时仿冒站点仍在线且 Chrome / Safari 已开始弹出恶意警示） · 主要面向美国、加拿大及多个欧洲国家 iOS 用户
* **涉事软件与样本**：
  * **仿冒目标与正版域名**：知名 iOS 越狱项目 **Checkra1n**（正版官网为 `checkra1n.com`，报道时尚未发布内容；被冒名人物包括 iOS 越狱开发者 `"CoolStar"` 与 Google 安全研究员 Ian Beer）
  * **涉案钓鱼仿冒域名**：`checkrain[.]com`（少去数字 `1` 的高仿拼写域名）
  * **恶意/欺诈载体**：伪装成 iOS 移动应用的 `.mobileconfig` 配置描述文件、主屏 SpringBoard Web Clip 图标（`checkrain` 图标，实为指向攻击者 URL 的网页书签）、欺诈性 JavaScript 假越狱加载网页及捆绑推广的第三方应用

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：抢注高仿拼写域名并编造虚假兼容性与名人背书

* **行为序列与强迫交互**：
  1. 在 `checkm8` 硬件漏洞引发越狱社区关注、正版 `Checkra1n` 工具（原定支持配备 A5 至 A11 芯片的 iPhone 4s 至 iPhone X）尚未正式发布之际，欺诈者上线高仿站点 `checkrain[.]com` 抢截流量。
  2. 该站点在页面上设置醒目的 Checkra1n 软件下载按钮，并编造多层虚假技术背书以获取受害者信任：声称自己正与知名 iOS 越狱开发者 `"CoolStar"` 及 Google 安全研究员 Ian Beer 合作开发该工具；同时谎称工具支持搭载 A12 和 A13 处理器的最新 iPhone 机型且无需连接 PC（上述声明在技术上均属虚假，因 `checkm8` 漏洞仅适用于 A5 至 A11 芯片机型）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿冒站点 `checkrain[.]com` 在页面上宣称其正与 iOS 越狱开发者 `"CoolStar"` 及 Google 安全研究员 Ian Beer 合作开发越狱工具，并声称该版 Checkra1n 无需连接电脑即可在搭载 A12、A13 处理器的最新款 iPhone 上运行。

#### 阶段 2：点击下载诱导安装伪装成原生应用的 `.mobileconfig` 描述文件

* **行为序列与强迫交互**：
  1. 受害者在 `checkrain[.]com` 点击“下载 Checkra1n 软件”按钮后，网页并非下发越狱安装包，而是触发安装一个伪装成 iOS 移动应用的 `.mobileconfig` 配置描述文件。
  2. 受害者按照网页诱导在 iOS 设备上批准并完成该 `.mobileconfig` 描述文件的安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：主屏生成仿冒应用书签图标并展示虚假 JavaScript 越狱进度

* **行为序列与强迫交互**：
  1. 描述文件安装完成后，设备 iOS 主屏幕（SpringBoard）上即出现一个酷似原生应用的 `checkrain` 图标；该图标实质上是一个硬编码指向攻击者控制 URL 的网页书签（Web Clip）。
  2. 受害者点击主屏幕上的假 `checkrain` 图标后，系统自动打开一个恶意网页，页面通过运行 JavaScript 脚本展示虚假的加载进度界面，谎称设备正在安装越狱环境。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 点击主屏伪图标后弹出的网页向用户声称设备正在安装越狱程序，加载结束后则进一步提示用户必须安装额外的第三方应用以完成越狱。

#### 阶段 4：以“连续互动七天完成解锁”拖延话术收割点击欺诈收益

* **行为序列与强迫交互**：
  1. 在假越狱加载流程结束时，页面向受害者弹出引导要求，声称必须安装指定的额外第三方应用程序才能完成越狱。
  2. 欺诈流程进一步要求受害者在页面或推广内容中“连续玩满七天”以确保解锁完成，实质上是将受害者转化为持续产生交互点击与游戏流量的机器，借第三方应用推广与广告点击欺诈（Click Fraud）为攻击者源源不断地赚取收益（Cisco Talos 研究员确认本案全部图谋聚焦于点击欺诈，未发现更深层恶意窃密或破坏行为）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Cisco Talos 研究员转述该虚假越狱界面要求用户连续玩乐（互动）七天以确保解锁完成（`"The fake jailbreak process tells the user to have fun for seven days to ensure their unlock completes"`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Scammer Uses Fake Checkra1n Jailbreak Site to Push Malicious .mobileconfig SpringBoard Web Clip - PCMag / Cisco Talos](https://www.pcmag.com/news/scammer-uses-fake-iphone-jailbreak-for-fraud-scheme)
