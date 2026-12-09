# [事件] 高仿Telegram紧急通知频道预览页与第三方登录门户分流窃取账号会话

* **攻击类型**：密码框诱导（Credential Phishing） · 高仿 `t.me` 官方频道预览落地页、紧急通告权威背书、第三方登录门户两段式 `/go` 分流与 Telegram 账号凭据/两步验证/二维码会话窃取
* **活跃时间与地区**：实测在野样本于 `2026-11-28` 捕获；面向法语区人群投放（频道文案为法语国家/地方应急协调主题，原档案未披露总体受众数量与实际盗号规模）
* **涉事软件与样本**：
  * **仿冒品牌与平台**：Telegram（高仿 `t.me` 频道预览落地页，并夹带真实 `telegram[.]org/dl` 官方下载链接）
  * **恶意家族**：`TelegramChannelPhish`
  * **涉诈域名与关键路径**：`tg[.]myloginportal[.]com`、`/267ba914ef0cbaf898054f097745b81e/`、`/267ba914ef0cbaf898054f097745b81e/go`（头像资源加载自 `hxxps://tg[.]myloginportal[.]com/267ba914ef0cbaf898054f097745b81e/avatar?v=1793186779000`）
  * **本地落盘实样哈希**：原始文件名 `267ba914ef0cbaf898054f097745b81e.html`（`8,046` 字节），SHA-256 `a929f313dfcde658e621da101518f94ff62bc2dde7e037e507a60c4b488cce87`（样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/TelegramChannelPhish_a929f313dfcd_a929f313dfcde658e621da101518f94ff62bc2dde7e037e507a60c4b488cce87.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/TelegramChannelPhish_a929f313dfcde658.html`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿 `t.me` 频道分享卡片引流与反爬虫隐藏

* **行为序列与强迫交互**：
  1. 攻击者搭建托管于仿冒第三方域名 `tg[.]myloginportal[.]com` 的静态 HTML 落地页，用于生成或承接面向法语用户的钓鱼链接。
  2. 页面在 `<head>` 中批量伪造 OpenGraph 与 Twitter 社交分享元数据（如 `og:site_name="Telegram"`、`twitter:site="@Telegram"`、`og:title` 与 `twitter:image`），同时植入 `<meta name="robots" content="noindex, nofollow">` 标记，防止搜索引擎收录与常规自动化爬虫抓取。
* **真实诱骗原话 / 界面文案**：

> **【HTML 页面标题与社交分享卡片元数据原文（`a929f313dfcd` 源码实测）】**
> * `<title>`: `"Telegram: Monitoring des situations d’urgence"`（Telegram：紧急情况监测）
> * `og:site_name`: `"Telegram"`
> * `og:description` / `twitter:description`: `"Annonces nationales, coordination cityone par departement."`（全国通告，按省/行政区划进行的公民协调。）

#### 阶段 2：像素级复刻 Telegram 应急通告频道预览页与人数社会认同诱导

* **行为序列与强迫交互**：
  1. 受害者访问落地页后，页面不仅像素级复刻 Telegram 官方 `t.me` 频道预览界面结构（`.tgme_head_wrap`、`.tgme_body_wrap`、`tgme_action_button_new shine`），还调用 `TWallpaper.init` / `TWallpaper.animate(true)` 渲染动态渐变背景底纹，并通过 `prefers-color-scheme: dark` 实时同步用户系统的浅色/暗黑模式，增强视觉逼真度。
  2. 页面顶部保留真实官方下载链接 `https://telegram.org/dl`（`Download` 按钮）混充正当性，主体部分则以“国家级应急情况监测与跨部门协调频道”为公共安全权威诱饵，并虚构展示 `"3,896 members"` 成员数量制造从众社会认同，诱导受害者点击显眼的 `"View in Telegram"` 按钮（或页面头像/Logo 链接）。
* **真实诱骗原话 / 界面文案**：

> **【高仿频道预览落地页逐字原文（`a929f313dfcd` 源码与实拍一致）】**
> * 顶部右按钮：`"Download"`（下载）
> * 频道名称：`"Monitoring des situations d’urgence"`（紧急情况监测）
> * 成员人数背书：`"3,896 members"`（3,896 名成员）
> * 频道简介：`"Annonces nationales, coordination cityone par departement."`（全国通告，按省/行政区划进行的公民协调。）
> * 主行动按钮：`"View in Telegram"`（在 Telegram 中查看）
> * 底部辅助提示：`"If you have Telegram, you can view and join Monitoring des situations d’urgence right away."`（如果您已安装 Telegram，即可立即查看并加入 Monitoring des situations d’urgence。）

![阶段 2 实景（本机实拍）：高仿 Telegram 应急通告频道落地页（a929f313dfcd）脱机浏览器渲染画面，展示 Download 链接、“Monitoring des situations d’urgence”、“3,896 members”、“Annonces nationales, coordination cityone par departement.”及“View in Telegram”引导链接](../../assets/samples/web/a929f313dfcd_offline_browser.png)

#### 阶段 3：第三方门户 `/go` 分流与 Telegram 凭据/会话窃取

* **行为序列与强迫交互**：
  1. 该 8 KB HTML 文件本体为频道预览克隆前端，不包含本地密码输入框；页面内所有核心交互元素（顶部品牌 Logo、频道头像链接以及 `"View in Telegram"` 行动按钮）均指向相对路径 `/267ba914ef0cbaf898054f097745b81e/go`。
  2. 受害者点击后即被分流至外部门户 `tg[.]myloginportal[.]com` 下的 `/go` 后续站点，在假冒 Telegram Web 登录/认证界面中诱导输入手机号、登录验证码及两步验证（2FA）口令，或扫描钓鱼二维码完成账号会话接管。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 引导受害者通过 `/go` 跳转门户完成 Telegram 账号登录核验（输入手机号、短信/应用内验证码、两步验证密码或扫码确认），以查看紧急通知频道内容。

---

### 真实样本静态逆向与代码对抗特征

* **本地实样 `267ba914ef0cbaf898054f097745b81e.html`（SHA-256 `a929f313dfcde658e621da101518f94ff62bc2dde7e037e507a60c4b488cce87`，`8,046` 字节）静态源码锚点**：
  * **反爬与元信息伪装**：
    ```html
    <title>Telegram: Monitoring des situations d’urgence</title>
    <meta name="robots" content="noindex, nofollow">
    <meta property="og:title" content="Monitoring des situations d’urgence">
    <meta property="og:image" content="https://tg.myloginportal.com/267ba914ef0cbaf898054f097745b81e/avatar?v=1793186779000">
    <meta property="og:site_name" content="Telegram">
    <meta property="og:description" content="Annonces nationales, coordination cityone par departement.">
    ```
  * **官方动态壁纸与暗黑主题复刻**：
    * 头部内联脚本监听 `window.matchMedia('(prefers-color-scheme: dark)')` 为 `<html>` 动态切换 `theme_dark` 类名；
    * 底部引用 `/js/tgwallpaper.min.js` 对 `<canvas id="tgme_background" data-colors="dbddbb,6ba587,d5d88d,88b884">` 调用 `TWallpaper.init(tme_bg)` 与 `TWallpaper.animate(true)`。
  * **真假链接混排与两段式分流端点**：
    * 顶部下载按钮保留真实官方链接 `<a class="tgme_head_right_btn" href="https://telegram.org/dl">Download</a>`；
    * 品牌 Logo、头像图 `<a href="/267ba914ef0cbaf898054f097745b81e/go">` 与主按钮 `<a class="tgme_action_button_new shine" href="/267ba914ef0cbaf898054f097745b81e/go">View in Telegram</a>` 统一指向 `/go` 门户分流接口；
    * 脚本内保留休眠自动跳转开关 `var goUrl = "/267ba914ef0cbaf898054f097745b81e/go"; if (false) { setTimeout(function() { window.location = goUrl; }, 1500); }`，可根据部署需要开启 1.5 秒自动重定向。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原归档未附外部网页报道 URL（本档案依据既有事件档案及本地在野 HTML 样本源码实测整理）。
* **真实下载样本**：
  * **实样 `TelegramChannelPhish`（`267ba914ef0cbaf898054f097745b81e.html`）**（来源池：`live_malwarebazaar`，首次捕获 `2026-11-28`）
    * 完整 SHA-256：`a929f313dfcde658e621da101518f94ff62bc2dde7e037e507a60c4b488cce87`
    * 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/TelegramChannelPhish_a929f313dfcd_a929f313dfcde658e621da101518f94ff62bc2dde7e037e507a60c4b488cce87.zip`
    * 样本总库解包路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/TelegramChannelPhish_a929f313dfcde658.html`
    * 本地实验库路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a929f313dfcde658\a929f313dfcde658e621da101518f94ff62bc2dde7e037e507a60c4b488cce87.html`
* 无独立外部网页分析报告（本案为 MalwareBazaar 在野捕获单包实样本地静态逆向归档）
* 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/TelegramChannelPhish_a929f313dfcd_a929f313dfcde658e621da101518f94ff62bc2dde7e037e507a60c4b488cce87.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/TelegramChannelPhish_a929f313dfcde658.html`
