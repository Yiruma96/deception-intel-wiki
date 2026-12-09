# [事件] Tria Stealer伪装婚礼电子请柬诱导开启通知监听劫持WhatsApp与邮箱验证码案

* **攻击类型**：高危权限诱导 / 熟人社交侧载与通知监听窃密（涉及初始访问、信息收集与数据外传三类核心战术）
* **活跃时间与地区**：2024 年 3 月起持续活跃（2024 年中出现检出高峰，2024 年 8 月迭代新版，2025 年 1 月由 Kaspersky 公开披露） · 主要针对马来西亚与文莱安卓用户（马来西亚受创最重），幕后疑为印尼语攻击团伙 · 学术综述统计其 2.5 年运营期内累计衍生逾 107,000 个关联样本
* **涉事软件与样本**：伪装为电子婚礼请柬 APK（典型文件名如 `JEMPUTAN MAJLIS PERKAHWINAN.apk`、`Jemputan perkawinan.apk`、`PDF_KAD_JEMPUTAN_MAJLIS_1.apk`），安装后以系统设置齿轮图标伪装；恶意家族 `Tria Stealer`（Kaspersky 检出 `HEUR:Trojan-Spy.AndroidOS.Agent.*`，核心联系标识 `Mr_tria`）；代表性样本 MD5 包括 `de9384577e28c52f8dc690b141098969`、`b8f4ac57c06755e98ecd263020aeaa82`、`3993142deafce26820411191e4fa9af8`；涉及高危权限 `RECEIVE_SMS`、`READ_SMS`、`READ_CALL_LOG`、`SYSTEM_ALERT_WINDOW` 及 `BIND_NOTIFICATION_LISTENER_SERVICE`；C2 通道采用按数据类型分流的双 Telegram Bot API 架构。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借被盗熟人账号群发婚礼请柬 APK 引流

* **行为序列与强迫交互**：
  1. 攻击者利用已劫持的受害者 WhatsApp 或 Telegram 账号，在私聊与群聊中向通讯录亲友群发伪装成电子婚礼请柬的安卓安装包（APK），谎称宴会时间与地点均包含在请柬文件内。
  2. 针对侧载拦截与后续授权障碍，攻击者在配套消息中直接写明分步操作指引，诱导收件人点击“仍然安装”、授予全部权限并填写手机号登录以“查看请柬”。
* **真实诱骗原话 / 界面文案**：

> **【WhatsApp 劫持账号群发请柬话术（马来语）】**
> * `"Assalamualaikum.. Maaf saya bagi Jemputan Perkawinan guna WhatsApp.. Masa dan location ada di dalam Jemputan."`（愿主赐你平安……抱歉通过 WhatsApp 发送婚礼请柬……时间与地点都在请柬里面。）
>
> **【Telegram 伪装请柬与分步强迫授权话术（马来语）】**
> * `"MAAF DAPAT BAGI JEMPUTAN GUNA TELEGRAM ... Tarikh , Tempat, Masa Semua Ada Dalam Jemputan •Install anyway •allow all permission •verify nombor Open here"`（抱歉只能通过 Telegram 发送请柬……日期、地点、时间都在请柬里：点击仍然安装、允许全部权限、验证号码，点此打开。）
> * `"Sila tekan open lalu instal lepas tu Allow All trus log masuk guna no phone buat open jemputan insyaallah lepas ni on trus"`（请点击打开并安装，随后点击全部允许并直接用手机号登录以打开请柬。）

![阶段 1 实景（报告原图）：攻击者利用被盗 WhatsApp（左）与 Telegram（右）账号发送婚礼请柬 APK 并附带强制安装与授权指引的真实聊天记录](../../../../assets/report_screenshots/p1_perm/securelist-com-ead3f072a7_5b3d527d.png)

#### 阶段 2：首次启动图标伪装与诱导输入本机手机号

* **行为序列与强迫交互**：
  1. 受害者侧载安装并首次启动恶意应用时，程序通过 `IntroActivity` 校验初始运行标志，同时将应用图标伪装为系统“设置”齿轮样式，以降低用户对权限弹窗的戒备。
  2. 应用先申请 `RECEIVE_SMS` 权限，获批后弹出自定义对话框诱骗受害者手动输入个人手机号并点击 `"Next"`；随后将手机号、设备品牌型号等信息回传至首个 Telegram Bot，并更新状态标记以免后续启动重复弹窗。
* **真实诱骗原话 / 界面文案**：

> **【自定义手机号收集弹窗按钮】**
> * `"Next"`（下一步）
>
> **【原文转述话术】**
> * 首次授信后，恶意应用弹出自定义输入框要求受害者填写个人手机号码以便继续操作，并在后台同步上报设备型号。

#### 阶段 3：批量诱导高危权限与跳转系统设置障眼法

* **行为序列与强迫交互**：
  1. 进入主活动（Main Activity）后，恶意软件集中申请清单中声明的短信、通话记录、悬浮窗及后台保活权限；2024 年 8 月起的新变种进一步声明 `BIND_NOTIFICATION_LISTENER_SERVICE`，诱导用户开启通知读取权限。
  2. 为掩盖自身并无真实请柬展示功能，主活动同步启动后台服务并直接调起安卓原生“系统设置”界面，制造用户正在操作合法系统组件的错觉，同时向攻击者发送应用重开状态通告。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用界面具体话术。

#### 阶段 4：短信与通知栏 OTP 静默劫持及熟人二次诈骗

* **行为序列与强迫交互**：
  1. 恶意软件在后台持续监听新到短信与来电（提取正文、发信/来电号码、双卡槽位与电量），新版变种更通过通知监听回调拦截 WhatsApp、WhatsApp Business、Gmail、Outlook、Yahoo Mail 及主流短信应用的推送报文，并分别上传至两套独立的 Telegram Bot 通道。
  2. 攻击者利用截获的一次性验证码（OTP）与交易授权码（TAC）接管受害者的 WhatsApp、Telegram 及其他网银/在线平台账号，随即冒充号主向亲友群发请柬 APK 扩大感染面，并编造紧急理由索要银行转账实施财务收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Tria Stealer 经社交侧载、双 Telegram Bot 分流窃取短信与应用通知，进而实施账号接管与二次扩散的整体攻击链路图](../../../../assets/report_screenshots/p1_perm/securelist-com-ead3f072a7_3de9c60a.png)

---

### 真实样本静态逆向与代码对抗特征

* **模块化监听与界面障眼机制**：样本通过 `IntroActivity` 控制单次引导与手机号采集，借助 `SMSMonitor`、`CallMonitor` 广播接收器截获通信记录，并在新版中引入 `AppNotificationListener` 类监听指定通信与邮件客户端的通知事件（按包名映射应用标签后回传）。应用启动时主动拉起系统设置界面配合齿轮图标，显著削弱受害者察觉异常的概率。
* **双通道 Bot 载荷分流**：相较于早期仅窃取短信的相似家族（如 `UdangaSteal`），Tria Stealer 新版将短信/通话回传与即时通讯/邮件通知回传拆分为两套独立 Telegram Bot，便于攻击者对高价值 OTP/TAC 信息进行分类消费。
* **系统级防护边界与演进**：针对通知监听滥用，Android 15 引入了受限设置（Restricted Settings）阻断侧载应用获取通知读取权，并新增 `RECEIVE_SENSITIVE_NOTIFICATIONS` 与 OTP 内容脱敏机制。但学术研究表明，相关内容脱敏主要约束通知文本外泄，若应用经由商店渠道获准通知权限，仍可能暴露跨应用 `PendingIntent` 来源混淆等扩展风险，因此终端侧仍需严格限制非可信渠道侧载并对静态展示类工具申请通信与通知权限执行强拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Tria Stealer Targets Android Users via Wedding Invitations for SMS & Notification Exfiltration - Securelist](https://securelist.com/tria-stealer-collects-sms-data-from-android-devices/115295)
  * [Empirical Scale of NotificationListenerService Weaponization in Tria Stealer - arXiv](https://arxiv.org/pdf/2603.02539)
