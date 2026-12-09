# [事件] Ostorlab剖析BeatBanker与BTMOB安卓银行木马（2026-04）：独立MediaProjection实时投屏诱饵套件与无障碍双链控屏

* **攻击类型**：高危权限诱导 + 多阶段银行木马 / RAT / 加密挖矿混合平台（木马化开源工具 `Lumolight` + `AccessibilityService` 无障碍控屏 + 独立 `MediaProjection` 实时投屏诱饵套件 + `WebSocket`/FCM 双通道 C2）
* **活跃时间与地区**：2026 年 3 月客户银行报告多名移动端用户受害，Ostorlab 于 2026 年 4 月 28 日发布纯静态逆向分析报告 · 面向全球金融客户（报告中受害银行客户在原机出现异常交易与凭据失窃；恶意载荷内置动态 C2 目标列表，可在运行时指向任意银行） · 定量指标：单包分 4 阶段展开（含 3 个独立 Split APK 组件及并行 XMRig 矿工），内部混淆还原出 `assets/ads.txt` 约 75,873 条广告/追踪拦截域名以隐藏 WebView 钓鱼请求（Ostorlab 未披露具体感染总设备数与涉案金额）
* **涉事软件与样本**：
  * 恶意家族：`BeatBanker / BTMOB` 战役集群（Ostorlab 归因确认）
  * 伪装外壳应用：`LumoLight`（开源手电筒/快捷设置应用 `BitMavrick/Lumolight` 的木马化分支，`TV_V_23.apk`）
  * 样本标识与哈希：
    * 外壳包名：`com.bitmavrick.lumolight`（`TV_V_23.apk`）
    * SHA-256：`5686a80c1e66c468cbc36fab816f8fa2a28538beddcc1f9846a1c1d6aaa2855c`
    * MD5：`6160d680280c07af0cbee782f423be2f`
  * 下游分阶段包名与组件：
    * Stage 1 引导 DEX：`stage1_bootstrap_loader.dex`（SHA-256 前缀 `58e39152...`，解码自 `assets/vyh3u73x8mp5elng`）
    * Stage 2 隐藏编排器（Orchestrator）：`com.yqzg.parrnell`（解码自 `assets/s3h8m8q8kb38a4iy/ksqzvp1v`）
    * Stage 3 持久保活与矿工助手：`com.sywo.chelingas`（释放 `libmine-arm64.so` / `libmine-arm32.so`）
    * Stage 4 交互式远控连接器（Split APK 集合）：`connector.predictor.messenger`（由 `picaroons`、`pellagroid`、`gaitskell` 三个分包组成）
  * C2、Firebase 与矿池基础设施：
    * Firebase 项目：`waking-21b04`（App ID `1:39848184100:android:c44d4f602ecf40683bcbb1`，API Key `AIzaSyDDRPszQIVKnbIBw9nZuuhferi4-I0xwXU`，Sender ID `39848184100`，Bucket `waking-21b04.firebasestorage.app`）
    * 主 WebSocket C2（硬编码回退地址）：`ws://195.160.221.203:8080/`（主地址支持运行时经 C2 配置动态下发替换）
    * HTTP 辅助与遥测端点：`http://45.149.114.40/yaarsa/private/log_error.php`、`http://45.149.114.40/yaarsa/private/yarsap_80541.php`、`https://famelack.com/`、`https://aptabase.jesfeoqrj3.xyz:8443`、`https://aptabase.khwdji319.xyz:8443`（App Key `A-SH-2776504097`）
    * 矿工下载与矿池：`https://accessor.fud2026.com/`、`https://accessor.fud2026.org/`、`pool.fud2026.com`、`pool.fud2026.com:8443`、`pool-proxy.fud2026.com:8443`
  * 高危权限与 API：`BIND_ACCESSIBILITY_SERVICE`、`FOREGROUND_SERVICE_MEDIA_PROJECTION`（配合 `VirtualDisplay` + `ImageReader`）、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`MANAGE_EXTERNAL_STORAGE`、`CAMERA`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WAKE_LOCK`、`USE_EXACT_ALARM` / `SET_ALARM`、`POST_NOTIFICATIONS`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：木马化开源手电筒应用投递与原生生命周期劫持

* **行为序列与强迫交互**：
  1. 攻击者通过社会工程学手段向受害银行客户投放名为 `TV_V_23.apk` 的侧载安装包，其外壳直接复刻开源手电筒项目 `BitMavrick/Lumolight`（`com.bitmavrick.lumolight`），完整保留正常亮度调节、闪光灯开关及快捷设置磁贴功能（`FlashTileActivity`、`LumolightTileService`），使受害者安装后校验“软件能否正常使用”时毫无察觉。
  2. 攻击者在原工程基础上注入 4 个恶意组件：`LumolightApp`、`IonisedConvincing`（加载原生库 `libmetaspermousdevitrifiednoiseful.so`）、`UnablyBrattain`（纯原生 Activity），并篡改 `MainActivity` 在正常 UI 初始化后立即调用 `startActivity(new Intent(this, UnablyBrattain.class))`。
  3. `LumolightApp` 将最早生命周期入口 `attachBaseContext()` 与 `onCreate()` 声明为 `native`，在 UI 绘制前即把执行流转入原生库，利用重复 XOR 解密 `assets/vyh3u73x8mp5elng` 得到 `stage1_bootstrap_loader.dex`，再通过反射修改 `dexElements` / `makeInMemoryDexElements` 纯内存加载由 `AES-CBC/PKCS5Padding`（密钥为 `SHA-1("ksqzvp1v")[:16]`、零 IV）解密出的 Stage 2 编排器 `com.yqzg.parrnell`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术（外壳呈现真实可用手电筒界面）。

![阶段 1 实景（报告原图）：木马化 LumoLight 手电筒应用前台真实可用界面](../../../../assets/report_screenshots/p1_perm/blog-ostorlab-co-89d079c744_c5e27667.png)

#### 阶段 2：伪造系统更新界面掩护后台释放 Split APK 与电池保活

* **行为序列与强迫交互**：
  1. Stage 2 编排器 `com.yqzg.parrnell` 驻留内存运行后，立即向恶意 Firebase 项目 `waking-21b04` 注册 FCM（Firebase Cloud Messaging）通道以建立经由 `fcm.googleapis.com` 的隐蔽远程唤醒能力，并调用 `android.settings.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 诱导用户确认忽略电池优化。
  2. 编排器从本地 `assets` 解密内嵌安装引擎 `stage2_installer_bundle.zip`（约 4.6 MB DEX `plectrumsplanchnomegalia` 及对应 ABI 原生库）与 `stage2_installer_assets.zip`，分包释放独立安装的 Stage 3 助手 `com.sywo.chelingas` 及 Stage 4 连接器 `connector.predictor.messenger`（三片 Split APK）。
  3. 在后台释放下游 APK 期间，编排器在前台渲染伪造的“系统初始化/应用更新”界面吸引受害者注意力，降低随后申请无障碍与录屏权限时的心理警惕；同时 Stage 3 助手以伪造的 `"Update Now"` 前台服务通知驻留，并循环播放 `output8.mp3` 媒体文件与持续申请 `WAKE_LOCK` 防止进程被系统回收。
* **真实诱骗原话 / 界面文案**：

> **【Stage 3 伪造系统更新前台通知原文】**
> * 通知标题：`"Update Now"`（立即更新）
> * 通知正文：`"The system is being updated, please keep the phone on."`（系统正在更新，请保持手机开机。）

#### 阶段 3：本地 HTML 诱饵套件分段诱导开启无障碍与独立 MediaProjection 录屏

* **行为序列与强迫交互**：
  1. Stage 4 连接器 `connector.predictor.messenger` 内置一套加密 HTML 社会工程学诱饵套件（运行时解码渲染），采取多步骤连续工作流而非单次突兀弹窗来套取两项独立的高危系统授权。
  2. **无障碍诱导流程（`acs_mi`、`acs_sm`、`acs_els`）**：在伪造更新流程中嵌入高仿系统设置指引页，以红点指示引导用户进入 `Accessibility -> Installed apps`，亲手开启恶意无障碍服务 `posvvhbqnqa`。
  3. **独立投屏权限诱导（`vpn_required`、`up_require`、`launcher`、`s1s2s3s4`）**：利用「需要开启 VPN 安全通道 / 系统初始化」等紧迫性借口，独立拉起 Android `MediaProjection` 系统授权对话框，诱导受害者点击确认授予 `FOREGROUND_SERVICE_MEDIA_PROJECTION` 整屏捕获权限。
  4. **高仿真锁定界面（`1.decoded`、`2.decoded`、`3.decoded`）**：配套准备仿冒服务登录框与设备锁屏 PIN/密码输入页，结合设备震动反馈（`VIBRATE`）制造真实系统交互错觉。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 依据 Ostorlab 分析，Stage 4 通过内置 HTML 诱饵套件分步实施社工欺骗：利用 `acs_mi`/`acs_sm`/`acs_els` 伪造必须开启无障碍的设置指南（如引导点击 `Accessibility -> Installed apps` 红点入口），并以 `vpn_required` 等虚假 VPN 强制画面制造紧迫感，使受害者在“完成常规更新步骤”的语境下连续授予无障碍权限与 `MediaProjection` 录屏权限。

![阶段 3 实景（报告原图）：BeatBanker/BTMOB 诱骗套件内置的高仿 Accessibility -> Installed apps 引导页](../../../../assets/report_screenshots/p1_perm/blog-ostorlab-co-89d079c744_1992b2f8.png)

#### 阶段 4：WebSocket 实时控屏与双链协同盗刷、并行 XMRig 挖矿

* **行为序列与强迫交互**：
  1. **动态目标匹配与双链监控**：受害者每次切换前台应用时，无障碍服务 `posvvhbqnqa` 将当前包名与浏览器 URL 比对 C2（WebSocket 命令 Case 4 或 FCM `TRK` 字段）下发的动态目标表（未在静态代码中硬编码任何银行）；若非主动钓鱼目标，服务仍抓取其 144×144 PNG 图标并在 800 ms 后上报应用活跃态势。
  2. **三模叠加与无覆盖层原机盗刷**：当目标金融 App 处于前台且激活模式 `'G'` 时，连接器可执行三类攻击——加载全屏 WebView（`cofsbfpmyxowwuea`，内嵌去广告过滤列表 `ads.txt`）、叠加伪造凭据/PIN 弹窗（`dhsesufepsplsmqcghx`），或**完全不使用覆盖层**而直接由无障碍服务操控真机银行 App 自动填表与确认转账，令银行风控侧看到的所有会话与设备指纹均源自受害者本人合法认证的手机。
  3. **冗余实时屏流与拦截阻断**：即使无障碍读取受限，独立的 `MediaProjection` + `VirtualDisplay` + `ImageReader` 流水线仍可通过 `OkHttpClient` 持久 WebSocket 通道向操作员直播受害者整屏画面（含图形密码/短信验证码）；同时 `blker` 状态机阻断来电与短信、读取 OTP 短信，全量支援操作员指令（`screen`/`scread`、`bot`、`brows`、`clip`、`sms`、`mic`、`loc`、`calf` 等）。
  4. **并行加密挖矿变现**：无论网银窃密是否得手，Stage 3 助手均从 `accessor.fud2026.com` / `.org` 拉取并解密运行 XMRig 分支矿工（`libmine-arm64.so` / `libmine-arm32.so`），通过 `--tls` 连入 `pool.fud2026.com:8443` 持续消耗受害设备 CPU 与电量获利。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **七层反分析与防拆包手法**：
  * **ZIP 头局部畸形对抗（家族强指纹）**：仅针对 `resources.arsc`（压缩方法伪标 `0x598F`）与 `AndroidManifest.xml`（压缩方法伪标 `0x8DCF`）将本地文件头标记为加密且声明压缩后大小为 `0`，但紧随其后存放原始字节；`apktool` 与 `aapt` 解析报错失败，而 Android 运行时加载器容忍并正常安装。
  * **双阶段纯原生生命周期接管**：Stage 1（`LumolightApp` → `libmetaspermousdevitrifiednoiseful.so`）与 Stage 3（`c6xmV4.java` → `liblixhokfsmav.so`）均将 `attachBaseContext` 与 `onCreate` 置于原生库：
    ```java
    public class c6xmV4 extends Application {
        public Object eeHugaithaikuu9u = null;
        static { System.loadLibrary("lixhokfsmav"); }
        @Override public native void attachBaseContext(Context context);
        @Override public native void onCreate();
    }
    ```
  * **双密钥层级字符串混淆与模拟器软切换**：高频普通字符串使用 `rf0.a()` 重复 XOR；C2 URL、命令字与目标包名等敏感字符串使用 `s00.a()`（`PBKDF2WithHmacSHA1` 65,536 次迭代派生 128-bit AES/CBC/PKCS5Padding 密钥）；`czjjzmkujkl` 调用 `p0.f0()`/`m0()`/`o0()` 校验 `Build.BRAND`，检测到模拟器时不崩溃，而是静默切换备用配置。
* **无障碍极限能力配置（`res/xml/aujijdshciyxu.xml`）**：
  * 声明 `typeAllMask`（监听全设备 UI 事件）、无包名过滤（监控所有 App）、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`canTakeScreenshot="true"`、`canRequestFilterKeyEvents="true"`，并启用 `flagRetrieveInteractiveWindows`、`flagReportViewIds`、`flagRequestEnhancedWebAccessibility`、`flagRequestTouchExplorationMode`、`flagIncludeNotImportantViews`。
* **动态目标下发与矿工启动核心逻辑**：
  * WebSocket 实时下发 JSON（`ntrk`、`ltrk`、`itrk`、`ityp`）或 FCM 读取 `TRK` 字段（`|` 分隔后 Base64 解码，再用 `[<s>]` 切分 4 字段）动态写入目标表；Stage 3 助手 `com.google.worker.work.a` 构造参数 `[-o pool, -k key, --tls, --no-color]` 通过 `ProcessBuilder` 拉起矿工并实时采集标准输出上报遥测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BeatBanker/BTMOB Androidバンキングマルウェアの解析 - Ostorlab Blog](https://blog.ostorlab.co/ja/beatbanker-btmob-tv-v-23-static-analysis.html)
* [BeatBanker/BTMOB Android Banking Malware Analysis - Ostorlab Blog](https://blog.ostorlab.co/beatbanker-btmob-tv-v-23-static-analysis.html)
