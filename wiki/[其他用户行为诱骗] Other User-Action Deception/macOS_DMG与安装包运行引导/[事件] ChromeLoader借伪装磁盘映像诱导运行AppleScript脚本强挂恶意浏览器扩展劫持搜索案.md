# [事件] ChromeLoader借伪装磁盘映像诱导运行AppleScript脚本强挂恶意浏览器扩展劫持搜索案

* **攻击类型**：macOS 恶意广告与浏览器劫持活动（Adware / Malvertising）/ 伪装 `.dmg` 磁盘映像诱导运行外壳脚本（联合 AppleScript 与 Python）篡改浏览器配置并强挂恶意扩展
* **活跃时间与地区**：2022 年 3 月至 2023 年 1 月（Jamf Protect 于 2022-03-22 上线威胁拦截规则，Jamf Threat Labs 于 2022-06-09 公开披露 CrowdStrike 追踪发现；SentinelOne 于 2023-01-09 在企业 macOS 恶意软件投递报告中将其列为年度代表性恶意广告活动） · 全球 macOS 用户及企业终端（原文未披露具体感染规模与涉案金额）。
* **涉事软件与样本**：恶意家族 `ChromeLoader`（又名 `Choziosi Loader`、`ChromeBack`）；载体形式为伪装成合法安装程序（legitimate installer application）的 `.dmg` 苹果磁盘映像与内嵌 Shell 脚本，联合调用 `AppleScript` 与 `Python` 篡改 Chrome 及 Safari 浏览器设置并加载恶意 Chrome 扩展；原文未披露具体样本包名、签名 TeamID、恶意 URL 或哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恶意广告重定向与免费资源下载站投递 DMG 映像

* **行为序列与强迫交互**：
  1. 攻击者主要通过网页恶意广告（Malvertising）在浏览器内执行隐藏重定向代码，将 macOS 受害者跳转至伪装的软件更新弹窗或病毒扫描告警页面，诱导其下载 `.dmg` 磁盘映像。
  2. 此外，macOS 广告软件与捆绑软件活动亦常借种子站、破解软件站、共享软件站、免费第三方应用分发站、体育直播及影视/游戏下载站等“免费内容诱饵（Lure of Free Content）”投递伪装 `.dmg` 安装包。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意广告重定向网页弹出虚假的软件更新提示或病毒扫描警告（"popups with fake software updates or virus scan warnings"），诱骗用户下载磁盘映像文件。

![阶段 1 实景（报告原图）：SentinelOne 报告展示的 macOS 第三方种子站诱导下载 DMG 安装包的典型引流页面示例（Large Files Finder 1.5.1 FiXED）](../../assets/report_screenshots/p1_perm/www-sentinelone-com-d74705566b_6c00600e.png)

#### 阶段 2：挂载 DMG 诱导运行伪装成合法安装器的 Shell 脚本

* **行为序列与强迫交互**：
  1. 受害者打开下载的 `.dmg` 磁盘映像后，看到其中包含一个外观伪装成合法安装程序应用（masquerades as a legitimate installer application）的 Shell 脚本，从而被诱骗双击或手动执行。
  2. 针对 macOS 未签名（unsigned）磁盘映像触发的系统安全拦截，攻击者常在下载页提供操作指引，教唆受害者在 Finder 中通过右键打开绕过 Gatekeeper，或诱导其打开终端（Terminal）执行命令以绕过企业 MDM 安全管控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 3：AppleScript 联动 Python 篡改浏览器配置并强挂扩展

* **行为序列与强迫交互**：
  1. 伪装安装脚本被运行后，联合利用 `AppleScript` 与 `Python` 对系统及浏览器实施感染。
  2. 脚本直接修改 Google Chrome 与 Safari 浏览器的配置设置，在 Chrome 感染分支中强制加载恶意 Chrome 浏览器扩展以持续监控浏览器活动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 4：安装流量监听并劫持全量搜索流量投放广告

* **行为序列与强迫交互**：
  1. 恶意扩展安装并在后台注入监听器（listener），持续拦截浏览器的所有出站网络流量。
  2. 扩展劫持用户的搜索引擎查询请求，并持续向 Chrome 和 Safari 浏览器注入及推送恶意广告网页，长期干扰正常浏览与企业终端安全。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Jamf Protects Against ChromeLoader macOS DMG & AppleScript Adware Campaign - Jamf Threat Labs](https://www.jamf.com/blog/chromeloader-adware)
  * [7 Ways Threat Actors Deliver macOS Malware in the Enterprise (ChromeLoader DMG Analysis) - SentinelOne](https://www.sentinelone.com/blog/7-ways-threat-actors-deliver-macos-malware-in-the-enterprise)
