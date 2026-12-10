# [事件] OSX.Flashback借被黑站点弹出伪造Adobe Flash升级安装向导骗取管理员密码感染六十万Mac案

* **攻击类型**：高危权限诱导与假冒插件升级木马（伪造 Adobe Flash Player 安装向导 · 管理员密码骗取与 DYLD 动态库劫持）
* **活跃时间与地区**：2011 年 9 月首次发现，2012 年 4 月大规模爆发（2014 年 1 月仍有留存感染） · 全球范围 · 累计感染约 600,000 台 Mac（至 2014 年 1 月仍监测到至少 22,000 台受感染终端）
* **涉事软件与样本**：
  * 伪装载体：假冒 `Adobe Flash Player` 升级安装程序（磁盘映像安装包）
  * 恶意家族：`OSX/Flashback`（Intego 首次发现，后续同源假冒 Flash 诱骗手法延续至 `OSX/Shlayer`）
  * 涉事机制：macOS 管理员凭据授权框诱导、基于 `DYLD_INSERT_LIBRARIES` 的浏览器（Safari、Chrome）进程注入

---

### 攻击链路完整还原

#### 阶段 1：接触与引流（被黑站点弹出 Flash 升级提示）

* **行为序列与强迫交互**：
  1. 攻击者利用被入侵网站、高排名恶意搜索结果、欺骗性浏览器内嵌广告及过期域名，在检测到 macOS 访客后弹出插件缺失或版本过旧提示，诱导用户“更新 Flash Player”。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 借助网页提示诱导受害者认为需要 `"updating their Flash Player"`（更新其 Flash Player），并将恶意载荷伪装成 `"a fake Adobe Flash Player installer"`（伪造的 Adobe Flash Player 安装程序）提供下载。

#### 阶段 2：诱导下载与伪装安装向导挂载

* **行为序列与强迫交互**：
  1. 受害者下载伪造安装磁盘映像后挂载并双击高仿 `Adobe Flash Player` 安装器图标，进入分步安装向导界面，利用用户长期以来对 Flash 频繁打安全补丁的习惯降低警惕。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与管理员密码骗取

* **行为序列与强迫交互**：
  1. 伪造安装向导在安装流程中弹出系统管理员密码授权框，诱导用户输入本机管理员凭据以获取全局持久化权限。
  2. 若受害者输入管理员密码，木马向系统全局应用注入动态库；若受害者拒绝输入密码，木马自动降级为当前用户态驻留模式。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：浏览器动态库劫持与会话收割

* **行为序列与强迫交互**：
  1. 驻留成功后，木马利用 `DYLD_INSERT_LIBRARIES` 环境变量机制向 Safari 与 Chrome 等浏览器进程注入恶意动态库，进而劫持搜索流量与网银会话等敏感网页交互。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Adobe Flash Player is dead, yet 10% of Macs are infected with fake Flash malware](https://www.intego.com/mac-security-blog/adobe-flash-player-is-dead-yet-10-of-macs-infected-with-fake-flash-malware)
