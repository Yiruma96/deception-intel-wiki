# [事件] 印度假电费催缴与医院预约木马诱导授予短信读取及通知权限静默转发银行OTP盗刷案

* **攻击类型**：高危权限诱导与移动银行窃密（恶意软件即服务 MaaS + 民生服务仿冒钓鱼表单 + 短信权限滥用静默转发 OTP）
* **活跃时间与地区**：2023 年 3 月起持续演进（2023 年 3–7 月开发期每月数款，8–10 月扩张期每月数十款，9 月起进入活跃期每月产出数百款，直至 2024 年报告发布仍在持续） · 印度 · 定量指标：McAfee 监测累计发现逾 800 个恶意应用、感染超 3,700 台 Android 设备，涉及逾 100 个独立钓鱼 URL 及逾 100 个独立 C2 URL；报道举例一名印度女性经 WhatsApp 链接安装恶意应用后被盗约 ₹98,000（McAfee 说明虽无法确认是否确属同一家族，但代表该类 WhatsApp 直接分发模式）。
* **涉事软件与样本**：幕后 MaaS 团伙为 `ELVIA INFOTECH`（在 Telegram 群组售卖带有效期及到期续费机制的恶意应用与钓鱼页），McAfee 检出名为 `Android/SmsSpy`；仿冒主题以快递包裹为主（冒充 `Blue Dart` 等），并涵盖电力账单（冒充印度电力公司 `Mahavitaran`）、医院挂号与客服支持，典型安装包名包括 `CustomerSupport.apk`、`Mahavitaran Bill Update.apk`、`Appointment Booking.apk`、`Hospital Support.apk`、`Emergency Courier.apk`（应用名如 `Customer Support`、`Blue Dart`、`Hospital Support`、`Emergency Courier`）；钓鱼页多托管于 `wixsite[.]com` 等合法建站平台（代表性地址如 `bijlipayupdate[.]wixsite[.]com/my-site`、`hospitalservice402[.]wixsite[.]com/hospital-in`、`couriers9343[.]wixsite[.]com/courier/`、`adn-reg[.]com/website`）；代表性 C2 端点包括 `courier[.]elviainfotech[.]cloud/pages/phone[.]json`、`adn-reg[.]com/data[.]json`、`icustomrcore[.]com/chand3/data[.]json`；代表性样本 SHA-256 包括 `092efedd8e2e0c965290154b8a6e2bd5ec19206f43d50d339fa1485f8ff6ccba`、`7b1f692868df9ff463599a486658bcdb862c1cf42e99ec717e289ddb608c8350`（报告共披露 8 个样本哈希）；滥用核心权限为发送和查看短信权限。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：电话、短信与即时通讯民生改期社工触达

* **行为序列与强迫交互**：
  1. 购买 `ELVIA INFOTECH` MaaS 服务的独立诈骗分子通过电话、短信、电子邮件或 WhatsApp 等社交应用联系印度受害者，虚构电力账单待更新、医院挂号预约或快递包裹重新派送等紧迫民生事项。
  2. 依托高频刚需场景建立信任后，诱使受害者点击消息中的下载链接，获取与其话术对应的定制伪装 APK。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诈骗者通过电话、短信、邮件或社交软件告知受害者需重新安排快递派送、更新电费账单或办理医院预约，要求其下载指定的“客服支持 / 账单更新 / 预约办理”应用并填写个人信息。

#### 阶段 2：侧载伪装民生应用与合法平台托管钓鱼

* **行为序列与强迫交互**：
  1. 受害者按指引绕过官方应用商店下载安装名称与图标仿冒正规机构的 APK（如 `Mahavitaran Bill Update.apk`、`Hospital Support.apk`、`Emergency Courier.apk`）。
  2. 诈骗团伙按不同业务场景配置独立钓鱼页，并刻意部署在 `wixsite[.]com` 等合法建站平台以增强页面可信度、规避安全拦截；每个买家配发独立钓鱼地址与 C2，且应用设有有效期限，到期后部分链接会跳转至面向买家的续费通知页。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：启动即索取短信权限并加载钓鱼表单套取金融凭证

* **行为序列与强迫交互**：
  1. 受害者点击桌面伪装图标启动应用后，界面立即加载对应的仿冒快递、电费缴纳或医院挂号网页表单，诱导输入姓名、住址、手机号、银行卡号及账户密码。
  2. 作为核心攻击环节，应用在启动同时弹出系统权限请求框，要求受害者点击“Allow”授予发送和查看短信权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 伪装成正规快递、电力缴费或医院挂号官网表单，诱导受害者依次填入姓名、地址、手机号码、银行卡号与密码，并在应用启动阶段提示放行系统短信读取与发送权限。

#### 阶段 4：后台静默监控短信并转发银行 OTP 盗刷

* **行为序列与强迫交互**：
  1. 一旦受害者点击“Allow”放行短信权限，木马立即启动后台监听服务，连接对应 C2 地址（如 `phone[.]json` / `data[.]json`）动态拉取攻击者指定的中继接收手机号。
  2. 后台服务静默监控设备收到的全部短信并实时转发至该受控号码，截获银行下发的一次性交易验证码（OTP）；诈骗者结合前端钓鱼表单窃取的银行卡与密码，绕过 OTP 双因素验证直接转走账户资金。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android Phishing Scam Using Malware-as-a-Service on the Rise in India | McAfee Blog](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/android-phishing-scam-using-malware-as-a-service-on-the-rise-in-india)
