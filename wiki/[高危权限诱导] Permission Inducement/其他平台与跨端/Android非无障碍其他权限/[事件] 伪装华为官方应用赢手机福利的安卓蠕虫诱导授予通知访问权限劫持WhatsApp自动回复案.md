# [事件] 伪装华为官方应用赢手机福利的安卓蠕虫诱导授予通知访问权限劫持WhatsApp自动回复案

* **攻击类型**：高危权限诱导（通知访问权限与内联快捷回复滥用、未知来源侧载及悬浮窗/省电白名单诱导） / 即时通讯蠕虫式自动裂变传播
* **活跃时间与地区**：2021 年 1 月（ESET 研究员 Lukas Stefanko 于 2021 年 1 月 26 日披露，最初由推特用户 `@ReBensk` 报告；数周后出现同源 `"WhatsApp Pink"` 变体） · 全球安卓 WhatsApp 用户
* **涉事软件与样本**：
  * 恶意家族 / 检出名：`Android/Spams.V`（ESET 检出名，含后续伪装官方更新的 `"WhatsApp Pink"` 同源变体）
  * 伪装应用与载体：假冒 `Huawei Mobile` 应用，托管于高仿 Google Play 商店页面
  * 高危权限目标：允许安装未知来源应用、通知访问权限（`Notification Access`）、显示在其他应用上层（`Draw over other apps`）、忽略电池优化（`Ignore battery optimization`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：好友消息背书与“赢取手机”诱饵引流

* **行为序列与强迫交互**：
  1. 受害者收到已被感染联系人通过 WhatsApp 发来的推广消息，借助熟人会话信任降低警惕。
  2. 点击消息内链接后，跳转至外观高仿 Google Play 的钓鱼下载页，页面诱导下载一款伪装的 `Huawei Mobile` 应用以参与手机抽奖福利。
* **真实诱骗原话 / 界面文案**：

> **【WhatsApp 蠕虫自动回复诱饵原话】**
> * `"Download This application and Win Mobile Phone"`（下载此应用赢取手机）

#### 阶段 2：诱导放行未知来源侧载安装

* **行为序列与强迫交互**：
  1. 因恶意 APK 托管于仿冒第三方页面而非官方 Google Play，安装流程提示用户放开安卓默认安全防护，开启“允许安装来自非官方应用商店来源的应用”选项。
  2. 受害者放行后完成假冒 `Huawei Mobile` 应用的侧载安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面引导文案。

#### 阶段 3：诱导授予通知访问、悬浮窗与忽略电池优化权限

* **行为序列与强迫交互**：
  1. 安装完成后，恶意应用连续请求多项高危系统权限，核心包括**通知访问权限（Notification Access）**，用于监听状态栏收到的即时通讯通知。
  2. 同时诱导开启**显示在其他应用上层（Draw over other apps）**权限以支持覆盖任意应用界面，以及**忽略电池优化（Ignore battery optimization）**权限以防止后台常驻进程被系统休眠或查杀。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体权限申请提示文本。

#### 阶段 4：劫持通知快捷回复实现 WhatsApp 蠕虫裂变与广告诈骗变现

* **行为序列与强迫交互**：
  1. **云端拉取话术与内联自动回复**：木马长期驻留后台，从攻击者服务器动态拉取定制文案及恶意链接；每当监听到新的 WhatsApp 消息通知时，直接结合通知访问权限与安卓原生**快捷回复（Direct Reply）**功能，向发信联系人自动回传含假冒应用链接的诱导消息。
  2. **频率节流防暴露**：为避免每条消息都瞬时回复链接引起联系人警觉，蠕虫仅在距离受害者上一条收到该联系人消息超过 1 小时后才触发自动回复。
  3. **变现与二次投递风险**：当前活动主要用于广告软件导流、虚假广告分成与订阅诈骗；由于回复文案与下载链接完全由远端服务器动态下发，同一传播机制可直接切换为投递银行木马、勒索软件或间谍软件（数周后亦演化出伪装 WhatsApp 官方更新的 `"WhatsApp Pink"` 变体）。
* **真实诱骗原话 / 界面文案**：原文未披露服务器下发的其他变体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Wormable Android malware spreads via WhatsApp messages - ESET](https://www.eset.com/blog/en/home-topics/device-protection/wormable-android-malware-spreads-whatsapp-messages)
  * [ESET Threat Report T1 2021](https://web-assets.eset.com/fileadmin/ESET/CZ/Threat-report/eset_threat_report_t12021.pdf)
