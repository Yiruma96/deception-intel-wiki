# [事件] 亚洲千款WhatsApp传播短信窃密木马伪造银行证书并声明OPPO与华为安全组件特权实证

* **攻击类型**：高危权限诱导 / WhatsApp 与钓鱼站投递 Android 短信与通知窃密木马（SMS Stealers，含国产厂商私有权限声明与 Telegram Bot 控盘）
* **活跃时间与地区**：2023 年底至 2024 年持续监测（2024 年发布实证研究） · 以印度尼西亚为主（疑似受害者达数千人），波及印度、孟加拉国、新加坡（下载量数十起以内）及极少数马来西亚、俄罗斯、白俄罗斯用户（俄白合计不足总下载量 0.1%） · PT ESC 通过特征筛选识别约 1,500 个独立 Telegram Bot（正文汇总超 1,000 个活跃控盘 Bot），单聊天室平均回传 10,000–30,000 条消息，最高达 100,000 条（其中 HACK SMS BOT 记录约 19,000 条消息对应 16 名受害者，FalseCaller 对应 100,000 条消息中的 24 名印度受害者）。
* **涉事软件与样本**：核心模板家族为 `SMS Webpro` 与 `NotifySmsStealer`，另涵盖 `Gallery Stealer`（仿冒短信轰炸工具）、`SMS Webpro` 变种、`FalseCaller`（重打包 `Truecaller_13.47.9_sign.apk`，伪造证书 `CN=fast`）及 `ICARD`（仿冒印度 ICICI 银行 `ICICI BANK.apk.apk`，使用通用伪造证书 `CN=Android` 而非官方 `iMobile Pay` 的 `CN=ICICI BANK` 证书）；主要经 WhatsApp 附件投递，辅以 Vercel、Bubble、Tilda 与短链服务 `s.id` 托管的仿冒站点（如 `otp-bni.rf[.]gd`、`upgradekartukrediitdbs00.getnew.my.id`、`bkashotp-siam[.]vercel[.]app`）；核心滥用短信读写发送、通知监听、开机自启及 `oppo.permission.OPPO_COMPONENT_SAFE`、`com.huawei.permission.external_app_settings.USE_COMPONENT` 等厂商私有权限。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：WhatsApp 伪装文档附件与云平台钓鱼页引流

* **行为序列与强迫交互**：
  1. **WhatsApp 附件直接投递（主要路径）**：攻击者借助标准模板化木马构造器批量定制 APK，在印尼等地的 WhatsApp 聊天中将安装包伪装为婚礼请柬（占比最高，常借用 Our Wedding、Undang Kami 等在线请柬样式）、银行通知/更新包、快递单据、电子交通罚单、线上账单、招聘启事或选举委员会通知发送给普通用户，利用用户忽略 `.apk` 文件扩展名的疏忽诱导点击安装。
  2. **印度银行专项冒充（ICARD）**：攻击者通过短信与 WhatsApp 冒充 ICICI 银行工作人员联系客户，谎称当前版本手机银行无法正常运行，随即发送名为 `ICICI BANK.apk.apk` 的所谓「新版客户端」安装包。
  3. **云建站钓鱼页辅助分发**：部分样本通过 Vercel、Bubble、Tilda 搭建仿冒银行或借贷页面（或借 `s.id` 短链跳转）诱导下载恶意 APK。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 针对印度 ICICI 银行用户的短信及 WhatsApp 消息中，攻击者冒充银行员工通知客户称其当前版本的银行 App 出现故障无法使用，并将附带的恶意 APK 谎称为可解决问题的最新更新版应用，催促下载安装。
> * 面向印尼普通用户的 WhatsApp 诱饵以「婚礼请柬」「快递投递单」「电子交通罚单」「在线账单」「职位招聘」或「选举委员会通知」等日常文档名义发送附件，掩盖安装包实质。

#### 阶段 2：诱饵界面分散注意与高危权限申请

* **行为序列与强迫交互**：
  1. **WebView 正常网页与内置钓鱼页掩护**：`SMS Webpro` 与 `NotifySmsStealer` 首次启动后通过 `WebView` 打开无害的在线婚礼请柬、银行官网或默认 `google.com` 页面分散受害者注意力；`ICARD` 则先加载内嵌的 ICICI 银行图标并刻意延迟弹出伪造登录表单，用户输入任意内容后跳转至「因技术原因服务暂不可用」的提示图片，既掩护后台初始化又迫使受害者日后反复打开应用。
  2. **交互诱饵骗取输入（Gallery Stealer）**：面向印度及孟加拉国用户伪装成短信轰炸工具，要求填写目标手机号与数量并反馈发送成功与手机震动，借此掩护后台权限申请与相册扫描。
  3. **诱导放行短信、通知与国产机保活权限**：应用顺势请求短信读取/接收/发送、通知监听、存储与联系人等权限；`ICARD` 还在清单中捆绑申请 OPPO 与华为省电/外部组件私有权限，并在启动时尝试为 OPPO 设备配置自启动以维持后台常驻。
* **真实诱骗原话 / 界面文案**：

> **【Gallery Stealer 诱饵输入框校验提示（原文披露）】**
> * `"Enter Number"`（请输入号码）
> * `"Enter Amount"`（请输入数量）
>
> **【原文转述话术】**
> * `ICARD` 在受害者提交仿冒 ICICI 银行登录表单后展示掩护图片，声称「由于技术原因，当前服务暂不可用」，借此安抚用户并诱导其稍后重新打开应用再次登录。

#### 阶段 3：后台窃密驻留与多源敏感数据采集

* **行为序列与强迫交互**：
  1. **短信全量监听与特定指令转发**：`SMS Webpro` 在获权后立即上报设备指纹并监听全部入站短信，同时内置特定前缀触发逻辑，可根据攻击者预设指令将验证码等文本代发至指定手机号。
  2. **系统通知与重打包劫持**：`NotifySmsStealer` 通过 `NotificationListenerService` 实时抓取全部应用状态栏通知标题与正文，并借助开机自启组件在重启后恢复运行；`FalseCaller` 将恶意监听组件注入正版 `Truecaller` 安装包中，依赖同优先级通知服务竞争截取印度用户（Bharti Airtel 与 Reliance Jio 运营商为主）的系统通知及设备电量、运营商、蓝牙名信息。
  3. **隐私相册与 SIM 信息窃取**：`Gallery Stealer` 后台遍历系统相机目录窃取全部 `.jpg` 照片；`ICARD` 则利用 Android 11 权限边界直接查询系统 `siminfo` 数据库获取本机号码与运营商显示名。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Telegram Bot 规模化回传与金融 OTP 收割

* **行为序列与强迫交互**：
  1. 超过千个独立 Telegram Bot 作为 C2 控制端实时接收受害者回传的银行一次性验证码（OTP）、即时通讯登录验证码、应用通知、设备信息及私人照片；多数控制聊天室以印尼语为主，单个 Bot 累计消息量可达数万至十万条。
  2. 攻击者利用截获的银行 2FA 短信验证码直接完成受害者账户资金转出，或倒卖窃取的个人身份与隐私照片数据获利。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：印尼短信窃密木马通过 Telegram Bot 实时回传受害者短信正文与设备型号（含 realme、OPPO 机型）](../../../../assets/report_screenshots/p1_perm/positechglobal-com-cbefacdb56_010cfe1a.png)

![阶段 4 实景（报告原图）：印尼语控盘 Telegram Bot（@barabaratajurbot）关联操作者账号与 41,164 条窃密消息归档](../../../../assets/report_screenshots/p1_perm/positechglobal-com-cbefacdb56_2b3d5dfe.png)

---

### 真实样本静态逆向与代码对抗特征

* **模板化工业生产与零门槛换壳**：绝大多数东南亚样本归属 `SMS Webpro` 与 `NotifySmsStealer` 两套统一源码模板（核心逻辑均位于 `com.example.myapplication` 命名空间），不同团伙仅替换内嵌的 Telegram Bot 令牌、回传文案格式及 `WebView` 诱饵链接即可批量分发。
* **国产 OEM 私有权限适配与低门槛防查杀**：针对东南亚高占比的 OPPO、华为等安卓机型，`ICARD` 在常规短信权限外显式声明 `oppo.permission.OPPO_COMPONENT_SAFE` 与 `com.huawei.permission.external_app_settings.USE_COMPONENT` 以适配厂商省电/组件管理策略并尝试拉起 OPPO 自启动；同时对核心字符串采用 Base64 叠加 UTF-8 密钥循环异或解密，将钓鱼 HTML 页面封装在本地资源目录内离线渲染，并在资源包中残留此前仿冒印度连锁品牌 `BIG BAZAAR` 的复用图片。
* **合法应用重打包与证书伪造对比**：`FalseCaller` 直接保留原版 `Truecaller` 约千行清单并仅在尾部追加 3 个恶意组件，因短信/来电广播优先级低于原版而实际仅通过同优先级通知监听窃密；`FalseCaller` 与 `ICARD` 均使用仓促生成的自签名证书（DN 分别为 `CN=fast` 与通用 `CN=Android`），与正版官方证书（`CN=truecaller`、`CN=ICICI BANK`）存在显著主体差异。
* **无额外权限 SIM 信息读取**：`ICARD` 针对 Android 11 特性直接查询系统电话内容提供者中的 `siminfo` 表，在无需额外高危权限的情况下提取受害者手机号与运营商信息并随上线消息上报。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Asia's SMS Stealers: 1,000 Bots Empirical Study on WhatsApp Delivery & OEM Permissions - Positive Technologies](https://positechglobal.com/en/research/pt-esc-threat-intelligence/asia-s-sms-stealers-1-000-bots-and-one-study)
