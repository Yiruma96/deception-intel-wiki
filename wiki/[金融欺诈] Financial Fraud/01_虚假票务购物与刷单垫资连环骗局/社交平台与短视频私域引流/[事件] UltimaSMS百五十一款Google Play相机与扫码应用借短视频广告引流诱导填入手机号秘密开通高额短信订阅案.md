# [事件] UltimaSMS百五十一款Google Play相机与扫码应用借短视频广告引流诱导填入手机号秘密开通高额短信订阅案

* **攻击类型**：恶意订阅扣费欺诈（Premium SMS Scam / Fleeceware 变体） · 社交媒体短视频广告引流 · 地理定位本地化诱导输入手机号
* **活跃时间与地区**：2021 年 5 月起活跃至 2021 年 10 月（Avast 于 2021 年 10 月 25 日披露，此前向 Google 举报 80 款并下架；截至 2021 年 10 月 19 日仍有 82 款在架） · 全球 80 余国（Sensor Tower 统计下载量前十国家为埃及、沙特阿拉伯、巴基斯坦、阿联酋、土耳其、阿曼、卡塔尔、科威特、美国、波兰） · 共涉及 **151 款**同源 Android 应用，Google Play 累计下载超 **1,050 万次**，单用户月扣费高达 **40 美元以上**
* **涉事软件与样本**：家族命名为 **UltimaSMS**（源于首个发现样本 `Ultima Keyboard 3D Pro` / `org.ultimatekey.board`）；伪装涵盖自定义键盘、二维码扫描器、视频与照片编辑器、垃圾来电拦截器（含仿冒知名应用 Truecaller）、美颜滤镜、动态壁纸及游戏等 151 款马甲包；代表样本包括 `VideoMixer Editor Pro`（`ga.vidieomi.xeredito`）、`FX Animate Editor Pro`（`fr.animatedit.orpro`）、`Ultra Camera HD`（`de.ultracamera.hdcamera`）、`Future Scanner FREE 2021`（`com.futuresca.nnerfree`）、`Projector HD/AR Video Editor`（`de.projectorhdar.videoeditor`）等；推广渠道为 TikTok、Instagram、Facebook 付费短视频广告

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：短视频广告引流与 Google Play 马甲矩阵伪装

* **行为序列与强迫交互**：
  1. 攻击者在 TikTok、Instagram 与 Facebook 等主流社交平台投放大量视觉吸睛的短视频功能演示广告（例如 Facebook 上的 *Projector HD/AR Video Editor* 推广视频），引流受害者（含未成年用户）跳转至 Google Play 下载。
  2. 151 款应用在 Google Play 均构造精美截图、诱人功能描述与虚高的综合评分（部分甚至直接冒用 Truecaller 等知名应用名称与视觉元素），掩盖其通用隐私政策模板、简陋开发者资料及评论区中大量受害者差评。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体广告逐字台词。

#### 阶段 2：设备指纹定位与全屏本地化诱导填号

* **行为序列与强迫交互**：
  1. 应用安装启动后，立即读取受害者设备的地理位置、IMEI 识别码及本机号码，据此自动匹配目标国家区号与系统语言。
  2. 随后跳过全部所宣传的工具功能，直接渲染高度本地化的全屏引导页，要求用户输入手机号码（部分场景附带电子邮箱）并提交验证码，以“解锁应用核心功能”或“领取优惠/观看视频”；部分页面完全隐藏资费说明，其余页面则以角落小字弱化展示高额周扣费条款。
* **真实诱骗原话 / 界面文案**：

> **【捷克语本地化引导页（报告截图实录）】**
> * `"Pro přístup k obsahu služby zadejte, prosím, své telefonní číslo a odešlete svůj kód"`（“请填写您的手机号码并发送您的验证码以访问服务内容。”）
> * 按钮文案：`"Potvrďte"`（“确认”）
>
> **【英语/英国本地化引导页（报告截图实录）】**
> * `"BIG BRAND OFFERS EVERY WEEK! DON'T MISS OUT! Enter your mobile number & email address:"`（“每周大牌优惠！不容错过！请输入您的手机号和邮箱地址：”）
> * 角落小字条款：`"By clicking Join Now, you agree to the terms and that this mobile will be charged £1.50 per message (max 3/week) for SMS alerts featuring the latest and greatest deals/offers until you send stop to 85222."`（“点击立即加入即表示您同意条款，本号码将被按每条 1.50 英镑（每周最多 3 条）收取短信提醒费用，直至您发送 stop 至 85222 退订。”）
> * 按钮文案：`"JOIN NOW"`（“立即加入”）
>
> **【土耳其语本地化引导页（报告截图实录）】**
> * `"Mobio TV ile birbirinden eğlenceli videoları izlemek için DEVAM EDİN!"`（“点击继续，通过 Mobio TV 观看精彩视频！”）
> * 输入提示与按钮：`"Telefon Numarası:"` / `"DEVAM ET"`（“手机号码：” / “继续”）
> * 底部细则：注明月费 `68.00 TL`（覆盖 TURKCELL、VODAFONE、TÜRK TELEKOM，需发送 `IPTAL mobiotv2` 至 `3544` 取消）

![阶段 2 实景（报告原图）：UltimaSMS 在捷克、英国与土耳其地区渲染的本地化全屏引导页，诱导输入手机号、邮箱与验证码以开通高额短信订阅](../../../assets/report_screenshots/p1_perm/thehackernews-com-3414960aa9_481b6753.png)

#### 阶段 3：凭据提交与上限费率增值短信静默签约

* **行为序列与强迫交互**：
  1. 受害者按界面提示填入手机号、邮箱及确认码后，应用即将其绑定至当地电信运营商的付费增值短信（Premium SMS）订阅通道。
  2. 扣费通常按周周期性执行，并卡在受害者所在国家允许的周计费上限（综合月费可达 40 美元以上）；因部分页面缺少明确扣费告知，许多受害者无法将后续话费异常与该工具应用关联。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：功能拒兑、循环诱导与卸载后持续扣费

* **行为序列与强迫交互**：
  1. 完成订阅绑定后，应用并不提供任何所宣传的滤镜、扫码或键盘功能，而是继续循环展示更多付费短信订阅入口，或直接失效停摆。
  2. 受害者将失效应用从手机卸载后，已绑定的运营商增值短信订阅并不会自动取消，扣费仍将持续数周甚至数月，造成持续资金损失。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高度同源的模板化马甲架构**：全部 151 款应用共享几乎一致的基础代码结构与业务流，仅更换应用图标、商店描述与包名即可批量上架 Google Play 绕过审核并放大投放面。
* **动态环境感知与区域化载荷分发**：应用启动阶段强制采集位置、IMEI 与手机号信息，依据国家代码与系统语言动态下发对应运营商短号计费页与本地语种诱骗文案，最大化适配各国运营商 Premium SMS 费率上限。
* **代表性样本清单（报告原图节选）**：Avast 与 The Hacker News 披露了该家族首批代表性应用名、包名与 SHA-256 对应表（含 `Ultima Keyboard 3D Pro`、`VideoMixer Editor Pro`、`AppLock X FREE`、`NewVision Camera` 等 30 款样本）。

![真实样本清单（报告原图）：UltimaSMS 战役代表性 30 款伪装应用的名称、SHA-256 哈希与包名对照表](../../../assets/report_screenshots/p1_perm/thehackernews-com-3414960aa9_fcf00667.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [UltimaSMS: A Widespread Premium SMS Scam on the Google Play Store - Avast Blog](https://blog.avast.com/premium-sms-scam-apps-on-play-store-avast)
  * [Over 10 Million Android Users Targeted With UltimaSMS Premium Scam Apps](https://thehackernews.com/2021/10/over-10-million-android-users-targeted.html)
