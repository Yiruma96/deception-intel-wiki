# [事件] Matrix Push利用网页遮罩诱点浏览器允许通知后向桌面右下角狂推假杀软中毒卡片

* **攻击类型**：高危权限诱导 / 浏览器 Web Push 通知劫持与跨平台钓鱼（Notifications API & Service Worker Abuse / Tech-Support & Crypto-Drainer Phishing）
* **活跃时间与地区**：2025 年 11 月由 BlackFog 发现并经 Malwarebytes 披露；波及全球桌面端与移动端主流浏览器用户（涵盖 Chrome、Firefox、Opera、Edge 及 macOS/iOS 端 Safari）；原文未披露全局累计受害人数或涉案金额，控制面板截图示例可见活跃客户端监控与投递率统计（演示环境显示 `3 clients`）。
* **涉事软件与样本**：
  * **恶意平台**：`Matrix Push C2`（基于浏览器推送通知的命令与控制钓鱼投递平台）
  * **仿冒品牌与预制模板**：支持生成仿真操作系统告警（面板实拍可见 `Windows Critical Error`）、可信软件提示及 `MetaMask`、`Netflix`、`Cloudflare`、`PayPal`、`TikTok` 等预制通知模板
  * **涉案示例域名与元素**：`Matrix Push C2` 面板实拍可见推送点击跳转域 `https://sms-system-alert.com`、按钮目标域 `https://download.com`、图标路径 `/notification-icon.svg`，并内置 URL 短链服务隐藏真实恶意落点
  * **高危权限与 API**：浏览器原生 `Notifications API` 通知授权（`Show notifications: Allow`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网页欺骗遮罩诱导点击浏览器原生“允许通知”弹窗

* **行为序列与强迫交互**：
  1. 受害者访问挂马或恶意诱导网页后，页面常以伪装视频播放器等欺骗性交互遮罩阻挡视线，诱导用户点击网页拉起的浏览器原生“显示通知（Show notifications）”授权弹窗中的 `Allow` 按钮，有时点击后还会直接跳转至更多诈骗页面。
* **真实诱骗原话 / 界面文案**：

> **【浏览器原生通知授权框界面文本（报告图 1）】**
> * `"www.[...].com wants to Show notifications"` / `"Block"` / `"Allow"`（某网站请求显示通知 / 屏蔽 / 允许）
>
> **【原文转述话术】**
> * 恶意页面采用伪装视频播放器等欺骗设计，声称用户必须点击 `"Allow"`（允许）才能继续观看内容。

![阶段 1 实景（报告原图）：恶意站点触发的浏览器原生“Show notifications”权限请求弹窗（Block / Allow）](../../../assets/report_screenshots/p1_perm/www-malwarebytes-com-aa2fa974b7_2bbf3e14.png)

#### 阶段 2：脱离原标签页建立持久推送通道并上报活跃客户端

* **行为序列与强迫交互**：
  1. 一旦受害者点击 `Allow` 批准通知订阅，浏览器随即被纳入 `Matrix Push C2` 的“活跃客户端（Active Clients）”池，实时向攻击者后台回传设备及浏览器信息并汇报通知展示与点击状态。
  2. 依托浏览器的 `Notifications API`，即使受害者早已关闭原恶意标签页或处于空闲后台状态，攻击者仍可持续向终端操作系统层面派发系统级通知。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（订阅登记与客户端遥测上报在浏览器后台静默完成）。

#### 阶段 3：C2 面板精准筛选系统向桌面系统通知区推送高仿告警卡片

* **行为序列与强迫交互**：
  1. 攻击者登录 `Matrix Push C2` 的“Send Notifications”控制台，按操作系统（Operating System）与浏览器类型精细筛选目标，自定义通知标题、图标 URL、正文文案、点击跳转链接及操作按钮（Action Buttons）。
  2. 系统级通知卡片直接弹出在操作系统桌面或锁屏通知区域，高度复刻操作系统安全告警或 `MetaMask`、`PayPal`、`Netflix`、`Cloudflare`、`TikTok` 等可信应用样式，脱离网页地址栏上下文后极难分辨真实来源。
* **真实诱骗原话 / 界面文案**：

> **【Matrix Push C2 伪造系统严重错误推送卡片原文（报告面板实拍）】**
> * 标题：`"Windows Critical Error"`（Windows 严重错误）
> * 正文：`"Windows has encountered a critical error with your system files. Please click the download button and run the system checker."`（Windows 在您的系统文件中遇到严重错误。请点击下载按钮并运行系统检查工具。）
> * 按钮：`"Download"`（下载）

![阶段 3 实景（报告原图）：Matrix Push C2 后台通知编辑与实时预览面板（正构造 Windows Critical Error 伪装告警卡片并绑定外部下载跳转链接）](../../../assets/report_screenshots/p1_perm/www-malwarebytes-com-aa2fa974b7_ebd73b85.png)

#### 阶段 4：短链隐藏跳转诱发系统检查器下载、凭证钓鱼或加密钱包洗劫

* **行为序列与强迫交互**：
  1. 受害者误将桌面通知认作操作系统或安全软件原生紧急警报而点击卡片或 `Download` 按钮时，经内置短链服务遮蔽的点击行为将其导流至恶意下载站（如示例 `https://sms-system-alert.com` / `https://download.com`）或品牌仿冒钓鱼页。
  2. 后台持续统计不同推文模板与诱饵话术的点击转化效果，最终诱导下载恶意载荷、窃取个人账户凭据或引导签名盗空加密货币钱包；用户可通过通知卡片齿轮图标或浏览器隐私与站点设置取消对应域名的通知授权以切断推送。
* **真实诱骗原话 / 界面文案**：原文未披露点击跳转后的后续落地页具体对话文案。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malwarebytes: Matrix Push C2 Abuses Browser Notifications for Phishing & Malware](https://www.malwarebytes.com/blog/news/2025/11/matrix-push-c2-abuses-browser-notifications-to-deliver-phishing-and-malware)
