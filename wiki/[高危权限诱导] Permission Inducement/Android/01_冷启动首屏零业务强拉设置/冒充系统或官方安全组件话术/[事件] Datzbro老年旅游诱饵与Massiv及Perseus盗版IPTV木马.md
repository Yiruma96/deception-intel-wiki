# [事件] Datzbro老年旅游诱饵与Massiv及Perseus盗版IPTV木马

* **攻击类型**：高危权限诱导（诱导绕过 Android 13+ 受限设置并授予无障碍服务 `AccessibilityService`）+ 社交群体钓鱼 / 盗版影视侧载投毒 + 设备接管（Device Takeover, DTO）与远程控制（RAT）+ 银行/数字身份覆盖层（Overlay）及记事本敏感信息收割
* **活跃时间与地区**：2025 年 8 月起发现 Datzbro 老年旅游诱饵活动（2025 年 9 月披露），2026 年 2 月披露 Massiv，2026 年 3 月披露 Perseus（2026 年 6 月披露欧冠/世界杯盗版赛事生态，2026 年 7 月监测到针对意大利的 Meta 付费广告新变种） · 澳大利亚、新加坡、马来西亚、加拿大、南非、英国（Datzbro 老年社交线）；西班牙、葡萄牙、法国、土耳其、意大利、波兰、德国、阿联酋（Massiv 与 Perseus 盗版 IPTV 线） · 披露指标：Perseus 针对 7 国共 44 家金融机构及 9 类加密资产目标（土耳其 17 家、意大利 15 家、波兰 5 家、德国 3 家、法国 2 家、阿联酋 1 家、葡萄牙 1 家）；2026 年 7 月意大利虚假 `RojaDirecta TV` Meta 广告已触达约 6,500 名用户；虚假 Facebook 老年社团页面单页粉丝达 595 至 1,500 名；西班牙截至 2026 年 4 月 Android 移动市场份额达 68%
* **涉事软件与样本**：
  * **Datzbro 家族（含中文调试符、“最强远控.apk”样本及泄露的中文桌面端 C2 面板）**：
    * `Senior Group`（包名 `twzlibwr.rlrkvsdw.bcfwgozi`，SHA-256：`a57d70b2873d9a3672eda76733c5b2fb96dca502958064fab742cfc074bf0feb`）
    * `Lively Years`（包名 `orgLivelyYears.browses646`，SHA-256：`453b0a62e414e9b40185c63842546fc96e8e1ab3f77d3230b02988dd8834c555`）
    * `ActiveSenior`（包名 `com.forest481.security`，SHA-256：`ed2313bfebe03ff29a7c802ddd471583cc8da76bf5cb9f418ae7d999d6a0b9fb`）
    * `DanceWave`（包名 `inedpnok.kfxuvnie.mggfqzhl`，SHA-256：`fac119c569ba7dd19df9154f22f928cf3f0b0165bbe7d6b11a77215bdfc2a11a`）
    * 诱饵域名示例：`ausgoldenyears.com`；关联投放机制：Zombinder Dropper；Datzbro 硬编码针对目标含支付宝（`com.eg.android.AlipayGphone`）、微信（`com.tencent.mm`）及设备锁屏 PIN/图案/密码
  * **Massiv 家族（独立新家族，WebSocket 通信 + `FuncVNC` 远控类）**：
    * `Google Play`（Massiv Payload，包名 `hobfjp.anrxf.cucm`，SHA-256：`54d4cb45fb7a18780ff2ccc7314b9b51ae446c58a179abbf9e62ce0c28539e8e`）
    * `IPTV24`（Dropper，包名 `hfgx.mqfy.fejku`，SHA-256：`f9a52a923989353deb55136830070554db40f544be5a43534273126060f8c1f6`）
    * 重点针对目标：葡萄牙政务数字身份钱包 `gov.pt` 与数字认证签名系统 `Chave Móvel Digital`
  * **Perseus 家族（基于 Cerberus 2020 泄露源码与 Phoenix 演进，分英文与土耳其语两分支，Dropper 与 Klopatra/Medusa 共享）**：
    * `Roja App Directa`（Perseus Dropper，包名 `com.xcvuc.ocnsxn`，SHA-256：`1ea8360c4d3b7ccea50e9f19630be9d23df26ac713799e2f8457520c0d29bdda`）
    * `TvTApp`（Perseus 英文分支 Payload，包名 `com.tvtapps.live`，SHA-256：`2524e9d5ed1e55332fe2d1cc0e7ad4e2656ad5ca624199e6f619325979b3529a`）
    * `PolBox Tv`（Perseus 土耳其语分支 Payload，包名 `com.streamview.players`，SHA-256：`56d3bb5e8771b41b11d368e70ddd26fe6f1e7bd00b3aafcfd4c34ef62f87093d`）
    * 2026 年 7 月广告伪装名：`RojaDirecta TV`；重点窃取的 8 款记事本应用：`com.google.android.keep`（Google Keep）、`com.miui.notes`（小米便签）、`com.samsung.android.app.notes`（Samsung Notes）、`com.socialnmobile.dictapps.notepad.color.note`（ColorNote）、`com.evernote`（Evernote）、`com.microsoft.onenote`（Microsoft OneNote，样本中包名拼写有误）、`com.simplemobiletools.notes.pro`（Simple Notes Pro）、`com.simplemobiletools.notes`（Simple Notes）
  * **高危权限**：`AccessibilityService`（无障碍服务）、`MediaProjection` 屏幕投影、`REQUEST_INSTALL_PACKAGES`（未知来源安装）、`READ_SMS`（短信读取/拦截）、`MANAGE_APP_ALL_FILES_ACCESS_PERMISSION`（全文件访问）、`Device Admin`（设备管理器）、`MANAGE_WRITE_SETTINGS`、相机与麦克风录音、覆盖层弹窗（System Alert/Overlay）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：AI 虚假老年社交群组与盗版球赛 IPTV 广告精准引流

* **行为序列与强迫交互**：
  1. **Datzbro 老年旅游诱饵线（2025 年 8 月起）**：攻击者在 Facebook 批量运营以“中老年活力旅游（Active Senior Trip）”“舞蹈聚会（DanceWave）”“独行旅游/邮轮（solo travel / solo cruises）”为主题的虚假群组，封面与帖子大量使用 AI 生成图片，虚构由志愿者或当地政府支持的老年户外社群，面向澳大利亚、新加坡、马来西亚、加拿大、南非及英国老年人吸粉（如澳洲主页达 1.5K 赞、加拿大主页 597 赞、马来西亚主页 658 赞）。
  2. **Massiv / Perseus 盗版体育 IPTV 线（2026 年 2–7 月）**：借助欧冠决赛（PSG 对阵阿森纳）及 FIFA 世界杯等重大赛事热潮，由于西班牙 Movistar Plus 等正版转播绑定高价付费订阅，大量用户通过搜索引擎、克隆站点、Telegram 频道或社交广告寻找免费替代方案（如著名的盗版流媒体聚合品牌 `RojaDirecta`）。
  3. 2026 年 7 月 5 日起，Perseus 运营者更在 Meta（Facebook 与 Instagram）投放付费广告推广虚假 `"RojaDirecta TV"` 应用，精准定向 25–65+ 岁意大利足球观众，借世界杯品牌效应已触达近 6,500 名用户。
* **真实诱骗原话 / 界面文案**：

> **【Datzbro 虚假 Facebook 老年群组简介与帖文】**
> * `"ACTIVE SENIOR TRIP — We are a community of seniors"`（“活力老年游——我们是一个老年人社区”）
> * `"A government-supported Aussie senior..."`（澳大利亚主页简介：声称是“受政府支持的澳大利亚老年……”项目）
> * `"Powered by volunteers and supported by the Canadian government, our senior community meets weekly to stay active, connected, and curious about the world. Come be part of our vibrant family!"`（加拿大主页简介：“由志愿者推动并获得加拿大政府支持，我们的老年社区每周聚会以保持活力、增进联系并探索世界。欢迎加入我们充满活力的大家庭！”）
> * `"Ready for a New Adventure? Active Senior Trip — Where New Friendships Begin and Every Day Feels Like a Holiday!"`（加拿大主页帖文：“准备好迎接新冒险了吗？活力老年游——新友谊由此开启，每一天都像在度假！”）
> * `"Join Active Senior Trip — Free Travel & Activities for Seniors Across Malaysia!"`（马来西亚主页帖文：“加入活力老年游——面向全马来西亚老年人的免费旅游与活动！”）
>
> **【Perseus 虚假 RojaDirecta TV 意大利语 Meta 广告话术】**
> * `"senza registrazione, senza pubblicità, 100% gratis"`（“无需注册、无广告、100% 免费”——配以足球直播、世界杯元素与结尾 `"FORZA ITALIA!"` 口号）

![阶段 1 实景（报告原图）：Facebook 上仿冒澳大利亚、加拿大、马来西亚老年旅游社群的虚假主页与 AI 配图](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-ca8b0e1480_18ea2f12.png)

#### 阶段 2：私聊引导访问假官网或依托盗版应用生态诱导侧载安装包

* **行为序列与强迫交互**：
  1. **Datzbro 私信导流与会费钓鱼**：老年用户在 Facebook 群组留言表达参与意愿后，诈骗分子立即通过 Messenger 或 WhatsApp 私信联系，发送仿冒社群网站链接（如 `https://ausgoldenyears.com`），诱导安装所谓“活动报名/会员社区 App”以查看行程并获取会员码；部分案例中还会要求在同一网站缴纳报名费，顺带盗取银行卡信息。假网站同时放置“iOS application”占位按钮与“Google Play”下载按钮，点击后者即触发恶意 APK 下载。
  2. **Massiv / Perseus 侧载习惯利用与真假混装**：IPTV 与盗版直播应用因版权限制本就无法上架 Google Play，目标用户早已习惯从网页、Telegram 或第三方渠道“侧载”安装 APK 并手动忽略安全警告。Massiv 常见做法是由 Dropper（如 `IPTV24`）打开嵌入 IPTV 网页的 WebView 充当门面，同时在后台释放真实载荷（如包名伪装成 `Google Play` 的 `hobfjp.anrxf.cucm`）；Perseus 与部分 Datzbro 样本则利用 **Zombinder** 或与 Klopatra/Medusa 共享的 Dropper（如 `Roja App Directa`）将恶意代码捆绑进看似可正常使用的安装包，降低用户戒心。
* **真实诱骗原话 / 界面文案**：

> **【Datzbro WhatsApp 私信诱导注册及会员码核销话术】**
> * `"Please click the link below to complete your registration https://ausgoldenyears.com"`（“请点击下方链接完成注册 https://ausgoldenyears.com”）
> * `"Registration Successful! Congratulations! You are now a member of the Active Senior Group."`（假应用/网页注册成功弹窗：“注册成功！恭喜您已成为活力老年团成员。”）
> * `"After registration, you will receive a membership code like this. Please send the code to me for recording"`（“注册后，您将收到类似这样的会员码。请将该代码发送给我以便登记”）

![阶段 2 实景（报告原图）：澳洲反诈预警帖曝光的诈骗分子 WhatsApp 私信注册链接与伪造会员注册成功卡片](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-ca8b0e1480_5ca98fbf.png)

#### 阶段 3：Dropper 解包绕过 Android 13+ 受限设置并诱导授予无障碍与设备权限

* **行为序列与强迫交互**：
  1. 为应对 Android 13+ 对侧载应用开启无障碍服务的“受限设置（Restricted Settings）”拦截，Datzbro 与 Perseus 均采用 Zombinder 等专用 Dropper，通过基于会话的安装流程绕过系统受限拦截，随后在端内释放真正的核心恶意 APK。
  2. 应用启动后，以“完成活动注册”“加载高清直播流”或“系统组件/安装授权”为借口，连续弹出引导框诱导用户开启未知来源安装权限（`install_from_unknown` / `requestInstallPermission`）、短信读取权限（`sms_perm` / `requestReadSms`）、通知权限（`requestPush`）、全文件访问权限（`requestFileAccess`）、电池优化白名单（`requestBattery`）、小米自启动（`requestMiuiBackground`）乃至设备管理器（`requestAdmin`），核心目标是强迫用户授予 `AccessibilityService`（无障碍服务）与 `MediaProjection`（录屏/投屏）权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Datzbro 假冒“社区应用”宣称安装后即可进行活动报名、联系其他成员及追踪日程安排；Massiv 与 Perseus 伪装成盗版 IPTV 直播客户端或浏览器更新组件，利用“解锁播放/完成组件加载”的常规使用预期促使受害者手动跳过安装警告并授予超出流媒体所需的无障碍与短信等高危权限。

#### 阶段 4：黑屏遮罩掩护下实施双模远控（DTO）、覆盖层窃密与记事本扫描

* **行为序列与强迫交互**：
  1. **抗截屏双模远控（Screen Streaming + UI-Tree / Schematic Mode）**：
     - **视频流模式**：Datzbro 与 Perseus（`start_vnc`）调用无障碍 `takeScreenshot()` 压缩为 JPEG/Base64 实时回传，Massiv（`enableGraphics`）通过 `MediaProjection` API 投屏。
     - **结构化 UI 树模式（对抗银行 App 禁止截屏策略）**：当金融应用开启 `FLAG_SECURE` 防截屏时，三者均自动切换为无障碍节点树重构模式——Datzbro 称之为 `"schematic"` 模式，Massiv 通过 `FuncVNC` 遍历 `AccessibilityWindowInfo` 与 `AccessibilityNodeInfo` 提取可见文本、控件类名、屏幕坐标 `bounds` 及可点击/可编辑状态生成 JSON 骨架，Perseus 通过 `start_hvnc` 发送含屏幕尺寸、亮屏与黑屏状态的 UI 树 JSON，使攻击者可精确远程点击、滑动、输入文本及录制/回放手势。
  2. **黑屏遮罩（Black Overlay）与静音掩护**：
     - 攻击者可随时下发指令（Massiv 的 `blackscreen`、Perseus 的 `action_blackscreen` + `nighty`、Datzbro 的带自定义文本半透明黑屏遮罩）在受害者屏幕前端覆盖全黑或伪装待机界面并关闭提示音与震动，而攻击者端依然呈半透明或 UI 树可见状态，得以在机主毫不知情的情况下远程解锁屏幕（支持 `unlock_pin` / `graphicKey`）并操作手机。
  3. **银行、数字身份与支付应用精准劫持**：
     - **Datzbro**：硬编码监控包名含 `bank`、`pay`、`alipay`、`wechat`、`wallet`、`finance` 的无障碍事件，并按中英文关键词（`password`、`密码验证`、`pin`、`验证码`、`code`、`验证`）实施键盘记录；同时内置专用钓鱼 Activity，在受害者使用支付宝（`com.eg.android.AlipayGphone`）、微信（`com.tencent.mm`）或输入设备锁屏 PIN/图案时弹出假界面骗取密码。
     - **Massiv**：监测到目标应用启动时拉起高仿 HTML 覆盖层（支持通过 `updateInjects` / `get_files_zip` 动态更新）窃取网银账号与信用卡号；在葡萄牙战役中专门劫持政务数字身份钱包 `gov.pt`（索要手机号与 PIN 码）并串联 `Chave Móvel Digital` 数字签名认证系统，进而绕过 KYC 校验、批准银行转账，甚至以受害者名义在受害者从未开户的新银行开立账户用于洗钱与骗贷。
     - **Perseus（`scan_notes` 记事本深度扫描）**：继承 Phoenix 的全量覆盖层与键盘记录能力，覆盖土耳其（17 家）、意大利（15 家）、波兰（5 家）等 44 家机构及 9 类加密资产目标；其英文分支独创 `scan_notes` 指令，遍历设备上预定义的 8 款主流记事本应用，利用无障碍服务自动打开每一款应用、逐条点击进入单篇笔记、停留记录后再执行全局 `Back` 返回并遍历下一条，以此批量掠夺用户存储在备忘录中的密码、助记词与财务信息。
  4. **全面间谍监控与环境反制**：Datzbro 额外支持前后摄像头切换拍照/录像、环境录音与通话录音、相册窃取及短信/联系人/文件管理；Perseus 内置 10 项设备风险评估与反分析检测（SIM 卡真实性、调试器、Frida/Xposed 框架、Root、模拟器指纹、传感器/相机硬件一致性、电池合理性、蓝牙、已安装应用数量、Google Play 服务），并汇总为可疑度评分回传 C2 面板以规避沙箱分析。
* **真实诱骗原话 / 界面文案**：

> **【Datzbro 无障碍监听与钓鱼界面涉及的真实关键词原话】**
> * 无障碍文本过滤关键词：`password`、`"密码验证"`、`pin`、`"验证码"`、`code`、`"验证"`
> * 遮罩文本支持：Datzbro 支持由操作员在黑屏遮罩（Black Overlay）上填入任意自定义提示文字或留空以伪装设备处于闲置/锁屏状态。

---

### 真实样本静态逆向与代码对抗特征

* **Datzbro（中文开发者背景与过滤特征）**：
  * 样本内部包含大量中文调试/日志字符串，部分样本文件名为 `最强远控.apk`，且 C2 控制端为泄露至公开样本库的中文界面 Windows 桌面客户端（而非常见 Web 面板）。
  * **无障碍事件硬编码财务过滤条件**：
    - 目标包名子串匹配：`"bank"`、`"pay"`、`"alipay"`、`"wechat"`、`"wallet"`、`"finance"`
    - 界面文本关键词匹配：`"password"`、`"密码验证"`、`"pin"`、`"验证码"`、`"code"`、`"验证"`
    - 硬编码仿冒密码界面目标：`com.eg.android.AlipayGphone`（支付宝）、`com.tencent.mm`（微信）、设备锁屏 PIN/图案/密码。
* **Massiv（`FuncVNC` 与 WebSocket 远控架构）**：
  * 通过 `FuncVNC` 类基于 `AccessibilityService` 建立 WebSocket 双向 C2 通道，并发支持 `MediaProjection` 视频流与 `AccessibilityWindowInfo` / `AccessibilityNodeInfo` 重要节点（可见、可交互或含文本）JSON 导出。
  * C2 指令包含：`blackscreen`、`disableBlackscreen`、`enableGraphics`、`disableGraphics`、`inject`、`injectPin`、`injectPattern`、`updateInjects`、`get_files_zip`、`requestAdmin`、`requestGoogleProtect`、`requestMiuiBackground`、`requestInstallPermission`、`requestReadSms`、`requestFileAccess`、`graphicKey`、`installApk`、`uninstallApp` 等 37 个指令。
* **Perseus（Cerberus/Phoenix 血缘、双分支差异与 10 维反分析）**：
  * 基于 2020 年泄露的 Cerberus 源码及 Phoenix 类结构演化，分为英文分支（含大量调试日志与罕见代码内 Emoji，疑似借助 LLM 辅助编写，独有 `scan_notes`、`start_hvnc` 等指令）与土耳其语分支（类名为土耳其语，更隐蔽）。
  * **双远程模式**：`start_vnc`（调用无障碍 `takeScreenshot()` 转 JPEG+Base64）与 `start_hvnc`（遍历 `AccessibilityNodeInfo` 生成含屏幕尺寸、唤醒/黑屏状态与设备标识的 JSON 骨架）。
  * **设备风控反分析矩阵**：检测 SIM 与运营商真实性、调试器附加、Frida/Xposed 插桩、Root 二进制及管理 App、Build/模拟器指纹、相机/传感器硬件一致性、电池模拟特征值、蓝牙硬件存在性、低应用数量异常以及 Google Play Services 是否存在。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: Datzbro — RAT Hiding Behind Senior Travel Scams (2025-09-30)](https://www.threatfabric.com/blogs/datzbro-rat-hiding-behind-senior-travel-scams)
  * [ThreatFabric: Massiv — When Your IPTV App Terminates Your Savings (2026-02-19)](https://www.threatfabric.com/blogs/massiv-when-your-iptv-app-terminates-your-savings)
  * [ThreatFabric: Perseus — DTO Malware That Takes Notes (2026-03-19)](https://www.threatfabric.com/blogs/perseus-dto-malware-that-takes-notes)
  * [ThreatFabric: Own Goal? Piracy as an Attack Vector to Target Football Fans (2026-06-04)](https://www.threatfabric.com/blogs/own-goal-piracy-as-an-attack-vector-to-target-football-fans)
