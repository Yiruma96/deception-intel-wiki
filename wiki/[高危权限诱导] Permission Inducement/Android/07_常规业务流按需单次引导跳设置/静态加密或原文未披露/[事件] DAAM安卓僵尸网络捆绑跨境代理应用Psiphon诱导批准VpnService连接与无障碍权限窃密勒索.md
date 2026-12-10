# [事件] DAAM安卓僵尸网络捆绑跨境代理应用Psiphon诱导批准VpnService连接与无障碍权限窃密勒索

* **攻击类型**：Android 僵尸网络（Botnet）/ 恶意载荷捆绑合法应用（Trojanized App Binding）+ 无障碍服务滥用（键盘记录与 42 个 VOIP 通话界面监听录音）+ AES 文件加密勒索（Ransomware）+ 运行时动态代码加载（`DexClassLoader`）+ WebView 钓鱼投送
* **活跃时间与地区**：同一 C2 服务器关联恶意样本最早于 2021 年 8 月被首次识别（VirusTotal 关联记录跨越 `2021-08-14` 至 `2023-04-19`），2023 年 4 月由 Cyble Research & Intelligence Labs（CRIL）基于 MalwareHunterTeam 共享样本公开披露 · 面向全球 Android 用户（主要借助跨境代理及工具应用传播） · 定量指标：VirusTotal 关联同 C2（`192.99.251.51`）的通信文件共 8 个（含 7 个 Android 样本与 1 个 Win32 EXE），Cyble 重点披露其中 3 个代表性 APK 的完整哈希。
* **涉事软件与样本**：
  * **恶意家族**：DAAM Android Botnet（提供将恶意代码捆绑注入合法 APK 的服务，APK binding service）
  * **木马化捆绑样本**：
    * `PsiphonAndroid.s.apk`（应用名：`Psiphon`，包名：`com.psiphon3`；SHA-256：`184356d900a545a2d545ab96fa6dd7b46f881a1a80ed134db1c65225e8fa902b`；SHA-1：`bc826967c90acc08f1f70aa018f5d13f31521b92`；MD5：`99580a341b486a2f8b177f20dc6f782e`）
    * `Currency_Pro_v3.2.6.apk`（SHA-256：`0fdfbf20e59b28181801274ad23b951106c6f7a516eb914efd427b6617630f30`；SHA-1：`f3b135555ae731b5499502f3b69724944ab367d5`；MD5：`ee6aec48e19191ba6efc4c65ff45a88e`）
    * `Boulder.s.apk`（SHA-256：`37d4c5a0ea070fe0a1a2703914bf442b4285658b31d220f974adcf953b041e11`；SHA-1：`67a3def7ad736df94c8c50947f785c0926142b69`；MD5：`49cfc64d9f0355fadc93679a86e92982`）
  * **C2 与管理后台**：`hxxp://192.99.251[.]51:3000`（Socket.IO 通信通道 `/socket.io/`；ReactJS 控制管理后台位于 `/#/login`）
  * **高危权限与敏感能力**：无障碍服务（Accessibility Service）、通话与 VOIP 音频录制、摄像头拍照、外部存储读写（窃取 `/Pictures/Screenshots` 截图及加密文件）、SMS 短信/通讯录/通话记录/位置/剪贴板/浏览器历史与书签收集、动态类加载（`DexClassLoader`）、切换 WiFi 与移动数据开关、开机自启广播接收

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（利用合法代理与工具应用外壳伪装分发）

* **行为序列与强迫交互**：
  1. 攻击者利用 DAAM 僵尸网络提供的 APK 捆绑服务，将 DAAM 恶意代码直接注入合法跨境代理应用 `Psiphon`（包名 `com.psiphon3`）的安装包中生成 `PsiphonAndroid.s.apk`，并同步捆绑 `Currency_Pro_v3.2.6.apk`、`Boulder.s.apk` 等多款应用进行分发，以合法应用外壳规避用户怀疑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：VirusTotal 关联分析显示同一 C2 地址 192.99.251.51 自 2021 年 8 月至 2023 年 4 月持续关联多个木马化 APK 通信样本](../../../../assets/report_screenshots/p1_perm/cyble-com-81d98cf3f0_b450a3a4.png)

#### 阶段 2：诱导进入与下载/侧载（第三方渠道安装木马化代理包）

* **行为序列与强迫交互**：
  1. 受害者从第三方渠道获取并侧载安装木马化的 `PsiphonAndroid.s.apk`。
  2. 由于安装包保留了真实 `Psiphon` 应用身份与功能体验，受害者难以从表面交互察觉其已被植入后门。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与权限授权 / 凭据输入（无障碍授权与按需投送 WebView 钓鱼页）

* **行为序列与强迫交互**：
  1. 木马在端内引导受害者授予无障碍服务（Accessibility Service）以及录音、相机、存储、短信、通讯录、通话记录与定位等系统权限。
  2. 驻留后，恶意代码通过 Socket 通道连接 C2 `192.99.251[.]51:3000`；攻击者可随时从管理后台下发指定钓鱼 URL，指令木马直接在 WebView 组件中加载渲染该钓鱼页，诱导受害者输入账号登录凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：窃密、盗刷与收割（42 类 VOIP 通话窃听、截图窃取、动态加载与 AES 加密勒索）

* **行为序列与强迫交互**：
  1. **无障碍键盘记录**：利用无障碍服务持续监听用户输入，将捕获的按键内容连同对应应用包名存入本地数据库后回传。
  2. **社交应用 VOIP 通话自动录音**：通过无障碍服务持续监测前台活动组件，一旦受害者进入目标社交/通讯应用（如 WhatsApp、Telegram、Skype、WeChat、Line、KakaoTalk、Facebook Messenger/Lite、Viber、Hangouts、Slack、TextNow 等共 42 个 VOIP 通话 Activity）的语音/视频通话界面，立即在后台启动音频录制；同时支持普通来电录音。
  3. **多维 PII 与本地截图窃密**：采集浏览器书签与历史记录、短信、通话记录、通讯录、定位信息、剪贴板数据及设备基础信息；遍历外部存储 `/Pictures/Screenshots` 目录窃取屏幕截图，并可响应指令静默开启摄像头拍照回传；同时可切换 WiFi/移动数据状态及弹出随机 Toast。
  4. **运行时动态代码加载**：接收来自 C2 的 URL、类名与方法名，通过 `DexClassLoader` 动态加载并执行远程下发的额外恶意载荷。
  5. **AES 文件加密勒索**：运行勒索模块从 C2 获取加解密密钥，使用 AES 算法加密设备本地文件，并将勒索信息写入 `readme_now.txt` 文件。
* **真实诱骗原话 / 界面文案**：原文未披露勒索信 `readme_now.txt` 具体文本内容。

![阶段 4 实景（报告原图）：DAAM 僵尸网络位于 192.99.251.51:3000 的 ReactJS 控制管理后台登录界面](../../../../assets/report_screenshots/p1_perm/cyble-com-81d98cf3f0_5546aefd.png)

---

### 真实样本静态逆向与代码对抗特征

* **Socket.IO C2 通信与动态代码执行机制**：
  * 通过 `hxxp://192.99.251[.]51:3000/socket.io/` 建立长连接接收指令。
  * 运行时动态加载模块接收服务端下发的 URL、类名与方法名，经 `DexClassLoader` 在运行期拉取参数并执行任意新增恶意逻辑。
* **VOIP 通话监听目标组件清单（共 42 个 Activity）**：
  * **WhatsApp**：`com.whatsapp.VoipActivity`、`com.whatsapp.VoipActivityV2`、`com.whatsapp.voipcalling.VoipActivityV2`
  * **Facebook Messenger / Lite**：`com.facebook.mlite.rtc.view.CallActivity`、`com.facebook.rtc.activities.WebrtcIncallActivity`、`com.facebook.rtc.activities.WebrtcIncallFragmentHostActivity`
  * **Telegram / WeChat / Line / KakaoTalk / Skype**：`org.telegram.ui.VoIPActivity`、`com.tencent.mm.plugin.voip.ui.VideoActivity`、`com.linecorp.linelite.ui.android.voip.FreeCallScreenActivity`、`jp.naver.line.android.freecall.FreeCallActivity`、`com.linecorp.voip.ui.freecall.FreeCallActivity`、`com.linecorp.voip.ui.base.VoIPServiceActivity`、`com.kakao.talk.vox.activity.VoxFaceTalkActivity`、`com.kakao.talk.vox.activity.VoxVoiceTalkActivity`、`com.skype.m2.views.Call`、`com.skype.m2.views.CallScreen`、`com.skype.android.app.calling.PreCallActivity`、`com.skype.android.app.calling.CallActivity`
  * **其他主流通讯与办公软件**：BBM（`com.bbm.ui.voice.activities.InCallActivity`、`InCallActivityNew`、`IncomingCallActivityNew`）、BiP（`com.turkcell.bip.voip.call.InCallActivity`、`IncomingCallActivity`）、Botim（`im.thebot.messenger.activity.chat.AudioActivity`、`VideoActivity`、`voip.ui.AudioCallActivity`、`VideoCallActivity`）、Hangouts（`com.google.Android.apps.hangouts.hangout.HangoutActivity`、`elane.CallActivity`）、Hike（`com.bsb.hike.voip.view.VideoVoiceActivity`）、imo（`com.imo.android.imoim.av.ui.AudioActivity`、`AVActivity`）、Mail.ru ICQ/Agent（`ru.mail.instantmessanger.flat.voip.CallActivity`、`IncallActivity_`）、Skype for Business（`com.microsoft.office.sfb.activity.call.IncomingCallActivity`、`CallActivity`）、Slack（`com.Slack.ui.CallActivity`）、Tango（`com.sgiggle.call_base.CallActivity`）、TextNow（`com.enflick.Android.TextNow.activities.DialerActivity`）、Viber（`com.viber.voip.phone.PhoneFragmentActivity`）、Vonage（`com.vonage.TimeToCall.Activities.InCall`、`CallingIntermediate`）。
* **本地窃密路径与勒索文件特征**：定向扫描外部存储 `/Pictures/Screenshots` 目录外传用户截图；勒索模块采用 AES 加密算法，秘钥从 C2 动态获取，勒索信固定写入 `readme_now.txt`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DAAM Botnet Spread Via Trojanized Android Apps - Cyble](https://cyble.com/blog/daam-android-botnet-being-distributed-through-trojanized-applications)
* 本地真实样本总库归档（SHA-256 `184356d900a545a2d545ab96fa6dd7b46f881a1a80ed134db1c65225e8fa902b`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_184356d900a545a2d545ab96fa6dd7b46f881a1a80ed134db1c65225e8fa902b.zip`；静态特征：BIND_ACCESSIBILITY_SERVICE, READ_SMS, RECEIVE_SMS, SEND_SMS, READ_CONTACTS, NFC
