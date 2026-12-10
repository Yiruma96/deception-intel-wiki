# [事件] AbereBot演进变种Escobar伪装知名防毒软件诱导开启无障碍与设备管理器窃取双因素验证码

* **攻击类型**：高危权限诱导 / 银行木马与远程屏幕控制（Banking Trojan / Accessibility & VNC Abuse）
* **活跃时间与地区**：2022 年 2 月 25 日现身地下黑产论坛招租测试，2022 年 3 月初被 MalwareHunterTeam 与 Cyble Research Labs 披露；前体 AbereBot 波及全球 18 个国家超 140 家银行及金融机构客户；测试版黑产月租定价 3,000 美元（限量 5 名客户，正式版计划涨至 5,000 美元/月，支持 3 天担保试用）。关联本地实测 AbereBot 前体样本于 2026 年 12 月 6 日完成静态与真机 UTG 复核
* **涉事软件与样本**：
  * **Escobar（AbereBot 演进变种）**：伪装应用名 `McAfee`、包名 `com.escobar.pablo`、投递文件名 `McAfee9412.apk`（体积约 2 MB）、Discord 分发链接 `https://cdn.discordapp[.]com/attachments/900818589068689461/948690034867986462/McAfee9412.apk`、Malwarebytes 检测名 `Android/Trojan.BankBot.Esco.c`；SHA-256 `a9d1561ed0d23a5473d68069337e2f8e7862f7b72b74251eb63ccc883ba9459f`、SHA-1 `22e943025f515a398b2f559c658a1a188d0d889f`、MD5 `d57e1c11f915b874ef5c86cedb25abda`；申请 25 项权限并滥用其中 15 项高危权限（`READ_SMS`、`RECEIVE_SMS`、`READ_CALL_LOG`、`READ_CONTACTS`、`READ_PHONE_STATE`、`RECORD_AUDIO`、`ACCESS_COARSE_LOCATION`、`ACCESS_FINE_LOCATION`、`SEND_SMS`、`CALL_PHONE`、`WRITE_EXTERNAL_STORAGE`、`READ_EXTERNAL_STORAGE`、`WRITE_SMS`、`GET_ACCOUNTS`、`DISABLE_KEYGUARD`）
  * **关联本地 AbereBot 前体实样**：伪装应用名 `Flash Player`、包名 `com.example.autoclicker`（`targetSdk=28`）、无障碍服务类名 `com.example.autoclicker.AccessibilityService`、伪造设置页类名 `com.example.android.accessibility.ServiceSettingsActivity`、共现权限 `READ_CONTACTS` 与 `RECEIVE_SMS`（Manifest 共声明 9 项权限），SHA-256 `b27e363d2365ea2cc02ce83fd92f62d0035b676b1a5b6d0a4ae91b07840fc4f9`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AbereBot_b27e363d2365ea2c.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：黑产租售分发与仿冒安全/插件工具触达

* **行为序列与强迫交互**：
  1. 2022 年 2 月 25 日，威胁分子在俄语地下黑客论坛发帖出租名为 `Escobar` 的新版 Android 银行木马（AbereBot 变种），以每月 3,000 美元（正式版 5,000 美元）的价格向最多 5 名买家出租包含 APK 生成器（APK Builder）、管理面板与 VNC 远程控屏能力的恶意套件，并明确标注该木马通过后台服务拉起覆盖页面，因此在小米 MIUI 11 及以上系统受后台弹出界面限制而无法生效。
  2. 2022 年 3 月初，安全研究团队发现该木马仅通过 Google Play 之外的第三方渠道分发，例如借助 Discord CDN 附件链接投递名为 `McAfee9412.apk` 的安装包，并在桌面使用与正版杀毒软件 McAfee 高度相似的名称与图标伪装。
  3. **关联本地 AbereBot 前体实样（`b27e363d2365`）**：则借占位包名 `com.example.autoclicker` 伪装为已停止官方支持的 Adobe `Flash Player`（红色 `f` 图标），诱骗用户侧载安装。
* **真实诱骗原话 / 界面文案**：

> **【地下黑产论坛招租原帖（2022-02-25）】**
> * `"Hello dear {redacted}. I came to this group with an advice and recommendation of a friend. I am an Android malware developer and I want to start renting my private Android banking bot here. The bot is still in BETA version and it is possible to encounter errors and bugs so for this month I will rent the bot to maximum 5 customers. The price of one month rent is $3000 for BETA version. Later price will be $5000. You can try bot for three days after creating a deal through escrow and depositing payment, if you don't like the malware you can withdraw all of your deposit (You pay guarantor price)."`（亲爱的……：经朋友推荐来到本群组，我是一名 Android 恶意软件开发者，现出租私有 Android 银行木马。当前仍为 BETA 测试版，可能存在错误与漏洞，本月最多租给 5 位客户，BETA 版月租 3,000 美元，后续涨至 5,000 美元。通过担保交易存入款项后可试用三天，若不满意可全额退还押金，仅需承担担保费。）
> * `"NOTE: THE MALWARE DOESN'T WORK ON XIAOMI MIUI 11 AND HIGHER AS UI WON'T LET BACKGROUND SERVICES TO LAUNCH ACTIVITIES (WHICH IS HOW INJECTIONS WORK)!"`（注意：本恶意软件无法在小米 MIUI 11 及更高版本上运行，因为系统界面限制后台服务启动 Activity——这正是注入页面的实现方式！）

![阶段 1 实景（报告原图）：Cyble 披露的 Escobar 银行木马地下黑产论坛 2022 年 2 月 25 日招租帖及完整功能列表](../../../../assets/report_screenshots/p1_perm/cyble-com-e5a04da5b9_eb71da86.png)

#### 阶段 2：冷启动反代理逃逸与系统无障碍/高危权限强迫诱导

* **行为序列与强迫交互**：
  1. **Escobar 变种**：受害者安装伪装为 `McAfee` 的 `com.escobar.pablo` 后，应用内定义启动 Activity 加载首屏，向用户索取多达 25 项权限，其中包括读取短信、拦截短信、读取通话记录、读取通讯录、获取手机状态、录音、精确定位、拨打电话、读写外部存储及禁用键盘锁（`DISABLE_KEYGUARD`）等 15 项高危权限。
  2. **本地 AbereBot 前体实样（`b27e363d2365`）冷启动与 UTG 实测**：
     - 启动时 `MainActivity#onCreate` 首先检测 `System.getProperty("http.proxyHost")` 与 `"http.proxyPort"`，若发现抓包代理环境则调用 `finishAndRemoveTask()` 立即自杀退出；
     - 在无代理的正常设备上，应用**不调用 `setContentView`**，跳过任何业务界面或功能说明，检测到自身无障碍服务未启用后直接调用 `startActivity(Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 将用户强制跳转至系统「Accessibility（无障碍）」设置总列表；
     - 跳转同时连续触发两次系统级 Toast 提示条覆盖于设置列表底部，催促用户开启 `Flash Player`；
     - 用户点入「DOWNLOADED APPS → Flash Player」详情页后，页面仅展示一段模糊的功能必要性描述，诱导打开 `Use Flash Player` 开关并在系统弹出的全权控制警告框中点击 `Allow`；
     - 若用户点击 `Deny` 或按返回键退回空界面，应用虽短暂停留，但一旦用户重新打开或由 `AlarmReceiver` 每小时定时唤醒，便会再次循环跳回系统无障碍设置页并双连发 Toast。
* **真实诱骗原话 / 界面文案**：

> **【跨页系统 Toast 催权原话（AbereBot `b27e363d2365` 源码拼接与真机实拍）】**
> * `"Please enable Flash Player!"`（请启用 Flash Player！）
>
> **【系统无障碍服务详情页模糊诱导描述（`res/xml/accessibility_service_config.xml` 与 `strings.xml#L30-L31`）】**
> * `"Please allow the app to make it working right."`（请允许该应用以使其正常运行。）

![阶段 2 实景（本机实拍）：AbereBot 前体实样（b27e363d2365）冷启动直接跳转系统无障碍列表页并叠加“Please enable Flash Player!”Toast 催权](../../../../assets/samples/android/b27e363d2365_raw_frame.png)

![阶段 2 实景（本机实拍）：AbereBot 前体实样（b27e363d2365）真机 7 帧全链路流转图（无障碍列表→Toast催权→服务详情页模糊描述→系统全权控制确认框）](../../../../assets/samples/android/b27e363d2365_utg_storyboard.png)

#### 阶段 3：自赋权、防卸载固权与反安全防护关闭

* **行为序列与强迫交互**：
  1. 在本地 AbereBot 实样中，一旦用户批准无障碍服务，`AccessibilityService#onServiceConnected` 立即反向拉起 `MainActivity`，随后借助无障碍节点遍历能力自动点击系统运行时权限弹窗中混淆 ID 对应的 `ALLOW` 按钮，静默补齐 `READ_CONTACTS`、`RECEIVE_SMS` 等核心窃密权限。
  2. 在 Escobar 变种及其黑产广告中，木马在获取高危权限后启用卸载保护（`Uninstall protection`），自动关闭 Google Play Protect 并阻止用户重新启用（`Auto disable Play Protect and prevent re-enabling`），同时利用 `DISABLE_KEYGUARD` 能力削弱设备锁屏口令保护，确保木马长期驻留受控终端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的额外诱骗文字（权限自动授权与防护关闭在后台或借无障碍静默执行）。

#### 阶段 4：Google Authenticator 窃密、粘性网银覆盖层与 VNC 远程洗劫

* **行为序列与强迫交互**：
  1. **粘性钓鱼覆盖层（Sticky Banking Injections）与 URL 注入**：当受害者启动目标银行或金融应用（覆盖 140 余家机构）时，Escobar 在后台触发持久化覆盖页面并持续弹出直至受害者提交登录凭据，同时支持响应 C2 指令向设备注入指定钓鱼 URL。
  2. **双因素认证（2FA）与全量隐私回传**：根据 C2 下发指令（如 `Get Google Authenticator Codes`、`Record Audio`、`Take Photo`、`Download File`），Escobar 专门窃取 Google Authenticator 动态验证码、实时应用按键记录（Keylogs，适用于 App 内输入）、手机通知、收件箱与实时短信（可隐藏短信并向指定号码或全部联系人批量发送短信）、通话记录、通讯录、GPS 位置及媒体文件。
  3. **VNC 实时控屏盗转资金**：攻击者下发 `Start VNC` 指令启用内置 VNC 屏幕控制模块（支持 Android 11–12 的点击、长按、滑动与滚动操作），在受害者手机无人值守期间直接远程接管屏幕完成未授权转账与清空账户操作；完成收割或面临暴露时可执行 `Kill Bot` 自毁或 `Uninstall an app` 卸载指定应用。
* **真实诱骗原话 / 界面文案**：原文未披露 Escobar 针对具体银行覆盖层页面的 HTML 逐字文本。

---

### 真实样本静态逆向与代码对抗特征

1. **Escobar 样本（`a9d1561ed0d23a5473d68069337e2f8e7862f7b72b74251eb63ccc883ba9459f`）逆向特征（Cyble 技术分析）**：
   * **包名与伪装**：应用名 `McAfee`，包名 `com.escobar.pablo`，定义独立 Launcher Activity 加载首屏。
   * **Manifest 滥用权限清单（25 项中滥用 15 项）**：`READ_SMS`、`RECEIVE_SMS`、`READ_CALL_LOG`、`READ_CONTACTS`、`READ_PHONE_STATE`、`RECORD_AUDIO`、`ACCESS_COARSE_LOCATION`、`ACCESS_FINE_LOCATION`、`SEND_SMS`、`CALL_PHONE`、`WRITE_EXTERNAL_STORAGE`、`READ_EXTERNAL_STORAGE`、`WRITE_SMS`、`GET_ACCOUNTS`、`DISABLE_KEYGUARD`。
   * **核心 C2 指令集**：`Take Photo`、`Send SMS`、`Send SMS to All Contacts`、`Inject a web page`、`Download File`、`Kill Bot`、`Uninstall an app`、`Record Audio`、`Get Google Authenticator Codes`、`Start VNC`。
2. **本地 AbereBot 前体实样（`b27e363d2365ea2cc02ce83fd92f62d0035b676b1a5b6d0a4ae91b07840fc4f9`）源码与字节实证**：
   * **包结构与伪装**：全包无加壳（1 个明文 DEX 共 `1,616,384` 字节），包名 `com.example.autoclicker`，应用名 `Flash Player`（`targetSdk=28`），声明 9 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`RECEIVE_SMS`。
   * **冷启动反代理与零布局裸跳逻辑**：`MainActivity#onCreate` 未调用 `setContentView`，直接读取 `System.getProperty("http.proxyHost")` 与 `"http.proxyPort"` 判断分析代理并执行 `finishAndRemoveTask()`；未检测到无障碍授权时直接触发 `startActivity(Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 并连续两次拼接 `"Please enable " + getString(0x7f0e001c) + "!"` 弹出 Toast。
   * **无障碍配置伪造锚点**：`res/xml/accessibility_service_config.xml` 将 `android:settingsActivity` 指向不存在的示例类 `com.example.android.accessibility.ServiceSettingsActivity`，配置 `canRetrieveWindowContent=True`、全局通配监听，并在 `AlarmReceiver` 中设置每小时周期唤醒重跳。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AbereBot Returns As Escobar - Cyble](https://cyble.com/blog/aberebot-returns-as-escobar)
  * [Escobar is the new Android banking Trojan we've met before - Malwarebytes](https://www.malwarebytes.com/blog/news/2022/03/escobar-is-the-new-android-banking-trojan-weve-met-before)
* **真实下载样本**：
  * 本地落盘 AbereBot 在野样本（`com.example.autoclicker` / `Flash Player`）：SHA-256 `b27e363d2365ea2cc02ce83fd92f62d0035b676b1a5b6d0a4ae91b07840fc4f9` · 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AbereBot_b27e363d2365ea2c.apk`
