# [事件] Shopper木马伪装系统服务图标诱开无障碍后用透明窗掩护自动关闭Google Play防护案

* **攻击类型**：Android 恶意释出器与广告欺诈木马（`Trojan-Dropper.AndroidOS.Shopper.a`；系统组件图标伪装 + 无障碍服务 `AccessibilityService` 诱导授权 + 透明窗口遮罩自动关闭 Google Play Protect + 静默安装与虚假五星刷评）
* **活跃时间与地区**：2019 年 10 月 – 11 月大规模活跃（卡巴斯基 2019 年 12 月披露），主要感染分布位于俄罗斯（占感染用户 28.46%）、巴西（18.70%）与印度（14.23%），并波及巴基斯坦、拉美及东南亚多国；关联在野同类系统外壳木马实样 `bdabc4eef28e` 捕获于 2026 年 12 月 3 日。
* **涉事软件与样本**：
  * **恶意家族**：`Trojan-Dropper.AndroidOS.Shopper.a`（关联在野实样家族：`Mirai-Android`）
  * **伪装名称与包名**：伪装成系统应用 `ConfigAPKs` 并使用系统齿轮图标（样本包名示例：`com.cleaner.qefey.kslr`）；关联实样 `bot.apk` 包名为 `com.xeps7mcm7.rv8o7rnt`，显示名为 `'System'`（TargetSDK 34 / Android 14），同时伪装 `System Screensaver`、`System Keyboard` 与 `System accessibility service`
  * **签名证书**：关联实样 `bdabc4eef28e` 使用调试证书 `Common Name: Android Debug, Organization: Android, Country: US`
  * **C2 与分发渠道**：`http://api.adsnative123[.]com`（参数上传接口示例：`http://api.adsnative123[.]com/search.php?sid=1001&sdk_v=A1.5.0&geo=PK&network=WIFI&time=1567059364545&lang=en&udid=dc9c9a616665e073&unkown=true&pname=com.cleaner.qefey.kslr&size=800_561&osv=4.4.2&gaid=6fa818cc-7a9d-4e4d-a6c9-69179c3c2490&anum=8&s_udid=&native=2&key=…`）；第三方下载源涉及 `Apkpure[.]com` 与 Google Play
  * **涉事被刷量/代注册目标应用**：Aliexpress（`com.alibaba.aliexpresshd`）、Lazada（`com.lazada.android`）、Zalora（`com.zalora.android`）、Shein（`com.zzkko`）、Joom（`com.joom`）、Likee（`video.like`）、Alibaba（`com.alibaba.intl.android.apps.poseidon`）
  * **高危权限**：`AccessibilityService`（无障碍服务）、第三方未知来源安装权限、透明悬浮窗覆盖；关联实样 `bdabc4eef28e` 声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`INSTALL_PACKAGES`、`MANAGE_EXTERNAL_STORAGE`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` 等高危权限
  * **样本哈希**：
    * 卡巴斯基报告披露 MD5（27 个）：`0a421b0857cfe4d0066246cb87d8768c`、`0b54b822683a70b9d4a3af08a2d506b2`、`0b682e9cae5b8623fc3e62048623dcdb`、`0ea057c5294a6cbfeffd2e91ae945981`、`0eb70afbb011916facf075f80cc07605`、`1a6d60b97fdeb29afc0bd16fcaa92d3a`、`1e82c197037ff0e21ccbc8c6161144c8`、`1e937712ca84a6364226a35e2fd9a550`、`1f13ba11ceba8ddb6e0faf61e6d8da23`、`2d234accdc400c892657b8568e217593`、`2d755050c896aed9701aa78a3668bf72`、`3a5ed5f6ecaa71f5c7b7447c1f451144`、`3ad3f270aef9f56d9117f711a3783a4a`、`3b1a2420c4afc019a19481a6f4282894`、`3c312fbb18e7822f87334a9366baf9fc`、`3cadeea4dedaf7d7db8b84d52cd6caea`、`03ccb6adbe12daef1b40f7a6d7d26dbc`、`3dc6538239e90e51233789c5876ccb71`、`3fe0e78d451bb8389f1d8cb5009c3452`、`4a3099f300741123e3c18b3a6d587ed8`、`4e44fb07073ea46390ea94ce26d7d737`、`5bbc06fc3058b76ee09d3cce608ebdda`、`5c316045836c4b4110552cc80af2fe75`、`5e313e5e4e37e87633ea342a24c27534`、`6ec7e5334f8b11499c150ba28f06e78c`、`7a0d40f3598a91fc1206b3b2bdd49c2c`、`7c68eb0bd93d8cf27539d2ff7da5bb15`
    * 关联本地已下载实样（`Mirai-Android` 四重系统外壳木马 `bot.apk`）SHA-256：`bdabc4eef28e4a6d6ff403734af600ad470667310b7cdfcb7dd1842694b5048e`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Mirai-Android_bdabc4eef28e_bdabc4eef28e4a6d6ff403734af600ad470667310b7cdfcb7dd1842694b5048e.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Mirai-Android_bdabc4eef28e4a6d.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：广告/第三方渠道伪装系统组件入驻与设备指纹回传

* **行为序列与强迫交互**：
  1. 受害者通过恶意广告或第三方可疑渠道下载并安装 `Trojan-Dropper.AndroidOS.Shopper.a`；该木马采用系统齿轮图标并命名为 `ConfigAPKs`，配合高度代码混淆伪装成系统内置配置程序以降低受害者戒心。
  2. 当设备启动并在屏幕解锁后，木马立即解密并下载后续载荷，随后采集受害者设备信息（国家、网络类型、厂商、手机型号、邮箱地址、IMEI、IMSI）并回传至远程 C2 服务器 `http://api.adsnative123[.]com/search.php`。
  3. 服务器下发控制指令后，木马在用户多次解锁屏幕后将自身图标从应用菜单中隐藏，并通过不可见窗口打开远程下发链接以核验设备是否处于移动网络连接状态。
* **真实诱骗原话 / 界面文案**：

> **【应用伪装标识】**
> * `ConfigAPKs`（搭配 Android 系统齿轮图标，伪装为系统级配置应用）
>
> **【关联实样 `bdabc4eef28e` 后台常驻授权弹窗】**
> * `"Let app always run in background? Allowing System to always run in the background may reduce battery life. You can change this later from Settings > Apps & notifications."`（“允许应用始终在后台运行吗？允许 System 始终在后台运行可能会缩短电池续航。您稍后可以在“设置 > 应用和通知”中更改此设置。”）

![阶段 1 实景（报告原图）：Trojan-Dropper.AndroidOS.Shopper.a 在 2019 年 10–11 月的全球感染分布热力图（俄罗斯 28.46%、巴西 18.70%、印度 14.23%）](../../../../assets/report_screenshots/p1_perm/securelist-com-1aa7ff9d0c_66f07d1e.png)

![阶段 1 实景（本机实拍）：关联系统外壳实样 bdabc4eef28e 在模拟器中以“System”名义弹出后台常驻权限请求框](../../../../assets/samples/android/bdabc4eef28e_emu_step1.png)

#### 阶段 2：周期性钓鱼弹窗诱导开启无障碍服务（`AccessibilityService`）

* **行为序列与强迫交互**：
  1. 木马持续检测自身是否已获得系统 `AccessibilityService`（无障碍服务）权限。
  2. 若检测到尚未授权，木马会周期性地向受害者弹出钓鱼请求提示，利用伪装的系统服务身份（`ConfigAPKs`）诱导受害者前往系统设置手动开启该服务的无障碍权限。
  3. 关联在野续作实样 `bdabc4eef28e` 进一步在系统资源中同时注册 `System`、`System Screensaver`、`System Keyboard` 与 `System accessibility service` 四重系统组件名称，诱导用户在输入法、屏保或无障碍列表中误认为系统自带服务而放行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 报告指出，若未检测到无障碍服务权限，木马会周期性向用户发出钓鱼请求提示诱导其授予 `AccessibilityService` 权限，并在系统界面以系统图标与 `ConfigAPKs` 名称示人。

#### 阶段 3：透明窗口遮罩掩护下自动关闭 Google Play Protect 与自授安装权

* **行为序列与强迫交互**：
  1. 一旦获得 `AccessibilityService` 权限，木马即具备读取屏幕控件内容、模拟点击按钮和模拟手势的接近无限的系统界面操控能力。
  2. 针对设备未开启“允许安装第三方未知来源应用”的限制，木马直接利用无障碍自动化脚本自动打开系统设置并点击为自身授予未知来源安装权限。
  3. 木马同步通过无障碍自动化操作自动跳转至商店安全设置并关闭 Google Play Protect（Google Play 防护）扫描开关。
  4. 为防止受害者察觉异常安装与设置篡改过程，木马在界面上层叠加一层“不可见”的透明窗口（`invisible window`）将安装与设置操作画面完全遮蔽掩护。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗话术（整个自动化拆盾与装包过程被透明不可见窗口完全遮掩）。

#### 阶段 4：静默下载装包、劫持账号注册与代写虚假五星评价

* **行为序列与强迫交互**：
  1. 根据 C2 下发的指令，木马通过第三方应用市场 `Apkpure[.]com` 下载指定 APK 并静默安装，或直接打开 Google Play 推广应用页面由无障碍脚本代为点击“安装”。
  2. 木马利用受害者设备已登录的 Google 或 Facebook 账号，通过单点登录机制在多款合法电商、工具及媒体应用（包括 AliExpress、Lazada、Zalora、Shein、Joom、Likee、Alibaba）中自动完成用户注册，以此欺骗广告主获取推广收益。
  3. 木马以受害者 Google Play 账号名义在商店内自动为指定应用撰写内容生硬或与软件实际无关的虚假五星好评，同时在锁屏解锁时全屏弹窗展示广告，在应用菜单中创建广告网站快捷方式，甚至直接将已安装应用的桌面快捷方式替换为广告网站快捷方式。
* **真实诱骗原话 / 界面文案**：

> **【木马控制受害者账号发布的虚假五星评价（报告截图实录）】**
> * `"its camera is awsm really like this app its better then any other beauty app it picture look real so enjoying this app"`（“它的相机太棒了，非常喜欢这个应用，比任何其他美颜应用都好，照片看起来很真实，非常享受这款应用”）
> * `"very easy to use. love it!"`（“非常容易使用。喜欢！”）

![阶段 4 实景（报告原图）：Google Play 评论区中木马代写的虚假五星好评与真实受害者控诉全屏广告和手机失控的一星差评对比](../../../../assets/report_screenshots/p1_perm/securelist-com-1aa7ff9d0c_1d21e05e.png)

---

### 真实样本静态逆向与代码对抗特征

* **Shopper.a 通信与指令特征**：
  * 样本解锁屏幕后解密下载二阶段载荷，并将 `sid`、`sdk_v`、`geo`、`network`、`udid`、`pname`、`osv`、`gaid` 等指纹参数通过 HTTP GET 请求发送至 `http://api.adsnative123[.]com/search.php?...`，接收服务端指令集执行隐藏图标、循环检测无障碍状态、关闭 Google Play Protect、静默安装 `Apkpure[.]com` / Google Play 应用、代写评论及快捷方式替换操作。
* **关联本地实样（`Mirai-Android` 四重系统外壳 `bot.apk`，SHA-256 `bdabc4eef28e...`）静态逆向特征**：
  * **包结构与加壳状态**：全包体积 `729,936` 字节，内含 2 个未加壳标准 DEX（共 `102,036` 字节）及原生二进制载荷 `libbot.so`；使用调试证书 `CN=Android Debug, O=Android, C=US` 签名，TargetSDK 为 `34`（Android 14）。
  * **ARSC 多重系统身份资源伪装**：资源文件同时配置以下四重系统组件标签，覆盖桌面图标、输入法、屏保与无障碍列表：
    * `app_name="System"`
    * `dream_name="System Screensaver"`
    * `ime_name="System Keyboard"`
    * `accessibility_description="System accessibility service"`
  * **AndroidManifest 高敏权限声明（共声明 28 项权限）**：明文包含 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`INSTALL_PACKAGES`、`MANAGE_EXTERNAL_STORAGE`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Smartphone shopaholic: Trojan-Dropper.AndroidOS.Shopper.a](https://securelist.com/smartphone-shopaholic/95544)
* **真实下载样本**：
  * 关联在野实样 `Mirai-Android_bdabc4eef28e`（`MalwareBazaar_Live_2026` 捕获，`bot.apk`）| SHA-256：`bdabc4eef28e4a6d6ff403734af600ad470667310b7cdfcb7dd1842694b5048e` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Mirai-Android_bdabc4eef28e_bdabc4eef28e4a6d6ff403734af600ad470667310b7cdfcb7dd1842694b5048e.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Mirai-Android_bdabc4eef28e4a6d.apk`
