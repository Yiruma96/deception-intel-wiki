# [事件] Android PixPirate借WhatsApp传播与无障碍防卸载劫持（IBM）

* **攻击类型**：高危权限诱导 · 双应用协同加载、无障碍服务（Accessibility Service）滥用与 WhatsApp 社交裂变传播（Financial RAT / ATS）
* **活跃时间与地区**：2021 年末首次发现，报告披露新一轮活跃传播战役 · 以巴西为主（占总感染量近 70%，直接针对巴西银行应用内嵌 Pix 即时支付服务），并扩散至印度（占全球总感染量近 20%，位居第二；虽暂未发现印度银行目标列表，但研究研判与印度储备银行 RBI 监管的 UPI 即时支付普及有关），近期亦波及意大利与墨西哥；配套诱导安装的 YouTube 教程视频播放量已超 78,000 次；下载器体积异常接近 100MB
* **涉事软件与样本**：恶意家族 `PixPirate`（同源定制的 `Downloader` + `Droppee` 双应用架构）；伪装身份为“协助用户保护银行账户的合法身份认证/金融服务应用”；未上架 Google Play Store；滥用目标应用 `com.whatsapp`（WhatsApp）；下载器 `/assets/` 内嵌伪装文件 `wsv2.jpeg`（实为 WhatsApp APK）及多版本 Droppee APK；Droppee Manifest 注册特定 Action：`"com.ticket.stage.Service"`、`"com.ticket.action.Service"`、`"com.sell.allday.Service"`；样本哈希：`Downloader SHA-256: 1196c9f7102224eb1334cef1b0b1eab070adb3826b714c5ebc932b0e19bffc55`、`Droppee SHA-256: d723248b05b8719d5df686663c47d5789c323d04cd74b7d4629a1a1895e8f69a`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：短信钓鱼与受控熟人 WhatsApp 社交裂变引流

* **行为序列与强迫交互**：
  1. 由于未上架 Google Play Store，攻击者通过短信钓鱼（Smishing）或利用已感染设备上的受害者 WhatsApp 账号，向联系人及群组发送钓鱼消息，诱导接收者下载安装伪装为“合法银行安全认证应用”的 PixPirate 下载器（Downloader）。
  2. 相比陌生号码发来的短信，来自熟人联系人的 WhatsApp 消息更具欺骗性且用户防备心理更低，从而大幅提高下载转化与跨人群传播效率。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诱导传播文案将 PixPirate 下载器伪装成“可帮助用户保护银行账户的合法身份认证应用（a legitimate authentication application that helps users secure their bank accounts）”，借熟人 WhatsApp 会话降低受害者戒心。

#### 阶段 2：伪造“版本更新”、YouTube 教程诱导侧载及 WhatsApp 预置

* **行为序列与强迫交互**：
  1. 受害者首次启动伪装金融应用（Downloader）时，应用弹窗声称存在“新版本更新”，要求授予“安装未受信任应用（未知来源安装）”权限。
  2. 该版本下载器还内附一个伪装成合法金融服务安装教程的 YouTube 视频链接（播放量超 78,000 次），逐步演示并引导受害者完成未知来源安装及所有高危权限授权。
  3. 下载器同步检测设备是否已安装 WhatsApp；若未安装，则从自身 `/assets/` 目录提取伪装为图片 `wsv2.jpeg` 的 WhatsApp APK 诱导用户安装，为后续裂变扩散提供载体。
  4. 用户批准“更新”后，实际安装的是隐藏在 `/assets/` 中的真正恶意本体——PixPirate 释放体（Droppee），而非下载器本身的升级。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 下载器运行后提示受害者存在应用更新版本（`"updated version of the application"`），请求授予安装其他未受信任应用的权限；并通过随附的 YouTube “合法金融服务安装指南”视频引导用户逐步放行安装与全部所需权限。

#### 阶段 3：无图标隐身、Intent 动态拉起与无障碍接管

* **行为序列与强迫交互**：
  1. PixPirate Droppee 安装后在设备主屏幕不显示任何启动图标，以此长期隐身逃避用户排查，但也导致受害者或系统桌面无法手动激活该应用。
  2. Downloader 承担核心唤醒职责：通过 `get_potential_droppee_packagenames` 遍历预设独特 Action 列表，调用 `queryIntentActivities` 检索持有对应 Intent-Filter 的 Droppee 活动与包名，校验通过后组装 Intent 并调用 `startActivity` 主动启动并向 Droppee 下发指令。
  3. Droppee 滥用无障碍服务（Accessibility Service）获取远程控制（RAT）、自动欺诈执行（ATS）、短信拦截、用户行为记录、反虚拟机（anti-VM）及防卸载（anti-removal）等高危能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：PixPirate 下载器反编译代码 get_potential_droppee_packagenames 方法，通过 queryIntentActivities 枚举隐身释放体活动并构建启动 Intent](../../../../assets/report_screenshots/p1_perm/securityintelligence-com-7e43eaa831_2deefdfd.png)

#### 阶段 4：遮屏覆盖层操控 WhatsApp 扩散与防卸载持久化

* **行为序列与强迫交互**：
  1. 隐身运行后，Droppee 调用读取通讯录接口，构造指向 `com.whatsapp` 的 Intent（传入联系人列表、消息数组 `messagesArr` 与发送休眠间隔 `sleepTime`）拉起对话界面，再借助无障碍服务定位并自动点击 WhatsApp“发送”按钮向联系人及群组批量投递钓鱼链接；同时具备删除消息、建群群发、增删改联系人及拉黑/解封账号等完整操控能力。
  2. 在后台操控 WhatsApp 发送消息期间，恶意软件在屏幕上方弹出覆盖层（Overlay）遮蔽设备画面，使受害者无法察觉账号正被用于扩散钓鱼消息。
  3. 在金融收割阶段，恶意软件依托无障碍与短信拦截能力针对巴西银行 Pix 支付执行自动化欺诈，并借助防卸载机制阻断用户停用或清除。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---


![阶段 2 实景（报告原图）：IBM Trusteer 披露的 PixPirate 下载器通过自定义 Action 查询并定位无图标主载荷 Activity 的反编译代码片段](../../../../assets/report_screenshots/p1_perm/www-ibm-com-0b9f652b73_2deefdfd.png)

### 真实样本静态逆向与代码对抗特征

* **基于 Intent 查询的无图标跨包激活机制**：Droppee 在 Manifest 中为活动配置独特 Action（`"com.ticket.stage.Service"`、`"com.ticket.action.Service"`、`"com.sell.allday.Service"`）；Downloader 在 `get_potential_droppee_packagenames` 中循环调用 `PackageManager.queryIntentActivities(Intent, int)` 获取 `ResolveInfo` 列表，组装含 `packageName` 与 `name` 的 `ComponentName` 并通过 `startActivity(Intent)` 及 `run_dropper` 逻辑唤醒并驱动隐身本体。
* **大体积 APK 资产伪装**：Downloader 体积接近 100MB，在 `/assets/` 目录中将内嵌的 WhatsApp APK 伪装命名为 `wsv2.jpeg`，同时打包多个版本的 Droppee APK 以降低静态排查警惕。
* **自动化 WhatsApp 滥用与界面掩护**：消息分发函数接收 `Contact list`、`messagesArr` 与 `sleepTime` 三参数，构造面向 `com.whatsapp` 的 Intent 后结合无障碍点击自动化发送，并叠加屏幕覆盖层隐藏交互痕迹；样本同时集成代码混淆与反虚拟机（anti-VM）检测逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [IBM SecurityIntelligence — What's Up India? PixPirate Is Back and Spreading via WhatsApp](https://securityintelligence.com/posts/pixpirate-back-spreading-via-whatsapp)
* [IBM Trusteer: What's Up India? PixPirate Is Back and Spreading via WhatsApp](https://www.ibm.com/think/insights/pixpirate-back-spreading-via-whatsapp)
* [Cleafy Labs: PixPirate — A New Brazilian Banking Trojan](https://www.cleafy.com/cleafy-labs/pixpirate-a-new-brazilian-banking-trojan)
