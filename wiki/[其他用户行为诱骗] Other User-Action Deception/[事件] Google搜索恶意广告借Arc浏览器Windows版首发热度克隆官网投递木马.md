# [事件] Google搜索恶意广告借Arc浏览器Windows版首发热度克隆官网投递木马

* **攻击类型**：搜索引擎恶意广告（Google Ads Malvertising）借新发布热门软件热点诱导下载木马化安装程序（Trojanized Installer）
* **活跃时间与地区**：2024年5月下旬（BleepingComputer 披露于 2024年5月25日，HKCERT 发布警报于 2024年5月27日） · 全球（含香港等关注桌面浏览器新品的 Windows 用户） · 截至警报原文抓取时，HKCERT 公告页面浏览量达 8,896 次（相关原始报道浏览量 1,751 次）
* **涉事软件与样本**：
  * **仿冒目标**：Arc 网页浏览器 Windows 版（Arc web browser for Windows）
  * **恶意载体与载荷**：仿冒官网页面投递的木马化安装程序（trojanized installers），内含木马及其他恶意软件载荷（原文未公开具体钓鱼域名及样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：紧贴 Arc 浏览器 Windows 版首发热点投放 Google 恶意广告

* **行为序列与强迫交互**：
  1. 2024年5月下旬，Arc 网页浏览器正式推出 Windows 版本，引发大量桌面用户搜索与下载需求。
  2. 攻击者趁势围绕新发布的 Arc for Windows 投放 Google Ads 恶意搜索广告，拦截试图查找并体验该浏览器的潜在受害者。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：重定向至虚假官网页面并诱导下载木马化安装程序

* **行为序列与强迫交互**：
  1. 用户点击 Google 搜索中的恶意赞助广告后，被重定向至攻击者搭建的虚假网站。
  2. 该虚假页面提示用户下载 Arc 浏览器安装程序，实质向用户下发捆绑了恶意软件载荷的木马化安装器（trojanized installer）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意广告将用户重定向至虚假网站，并在页面中提示用户下载 Arc 浏览器（"redirect users to fake websites that prompt them to download the Arc browser"）。

#### 阶段 3：运行伪装安装程序并在端侧植入木马载荷

* **行为序列与强迫交互**：
  1. 受害者误以为获得了官方最新发布的 Windows 版 Arc 安装包并运行该木马化安装程序。
  2. 安装器随即向受害者设备植入木马（trojans）及其他恶意软件载荷，完成端侧持久化或静默驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：窃取登录凭据与金融敏感信息

* **行为序列与强迫交互**：
  1. 植入设备后的恶意软件开始搜集并窃取受害者的敏感信息，重点涵盖各类账号登录凭据（login credentials）与金融数据（financial data）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [HKCERT Security Bulletin: Google Ads Malvertising Targets Arc Browser Launch](https://www.hkcert.org/security-bulletin/malware-alert-google-ads-malvertising-campaign-targets-arc-browser-s-windows-launch-malware-alert_20240527)
