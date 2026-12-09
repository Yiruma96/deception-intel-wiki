# [事件] Haken与Joker增值拨号计费集群潜伏商店工具首屏注册通知监听器截获订阅验证码案

* **攻击类型**：官方应用商店间谍与计费木马 · 实用工具类应用潜伏驻留（`Haken` 广告点击欺诈）+ `MainActivity` 启动阶段注册 `NotificationListenerService` 截获短信验证码与隐藏 WebView 自动订阅（`Joker` 增值拨号计费）
* **活跃时间与地区**：`2019-09`（Joker 首次发现）至 `2020-02-21`（Check Point Research 披露） · 全球 Google Play 生态（Joker 样本主动规避美国 MCC `310` 与加拿大 MCC `302` 运营商网络） · Haken 涉及 **8 款**应用（**50,000+** 次下载）；Joker 此次分析 **4 款**新变种（累计 **130,000+** 次下载）；报告同期提及的 `BearClod`/`ai.type` 点击器集群波及 **47 款**应用（超 **7,800 万**次下载，C2 为 `bearclod[.]com`）
* **涉事软件与样本**：
  * **恶意家族**：`Haken` 点击器、`Joker` 间谍与增值拨号木马（另有背景对比家族 `BearClod`）
  * **开发者标识**（Haken `Compass` 商店详情截图披露）：`haken`（邮箱 `haiduongstudiopa@gmail.com`，登记地址 `68 NORTH BRIDGE ROAD #05-12 BUGIS CUBE SINGAPORE`）
  * **Haken 涉案样本（8 款）与 C2**：
    * `com.faber.kids.coloring`（10,000+，`381620b5fc7c3a2d73e0135c6b4ebd91e117882f804a4794f3a583b3b0c19bc5`）
    * `com.haken.compass`（10,000+，`30bf493c79824a255f9b56db74a04e711a59257802f215187faffae9c6c2f8dc`）
    * `com.haken.qrcode`（5,000+，`62d192ff53a851855ac349ee9e6b71c1dee8fb6ed00502ff3bf00b3d367f9f38`）
    * `com.vimotech.fruits.coloring.book`（5,000+，`f4da643b2b9a310fdc1cc7a3cbaee83e106a0d654119fddc608a4b587c5552a3`）
    * `com.vimotech.soccer.coloring.book`（5,000+，`a4295a2120fc6b75b6a86a55e8c6b380f0dfede3b9824fe5323e139d3bee6f5c`）
    * `mobi.game.fruit.jump.tower`（100+，`e811f04491b9a7859602f8fad9165d1df7127696cc03418ffb5c8ca0914c64da`）
    * `mobi.game.ball.number.shooter`（50+，`d3f13dd1d35c604f26fecf7cb8b871a28aa8dab343c2488d748a35b0fa28349a`）
    * `com.vimotech.inongdan`（50+，`a47049094051135631aea2c9954a6bc7e605ff455cd7ef1e0999042b068a841f`）
    * C2 服务器：`13[.]250.34.16`、`13[.]56.233.20`、`52[.]77.249.152`
  * **Joker 涉案样本（4 款）、投放载荷与 C2**：
    * `com.app.reyflow.phote`（100,000+，`08f53bbb959132d4769c4cb7ea6023bae557dd841786643ae3d297e280c2ae08`）
    * `com.race.mely.wpaper`（10,000+，`44102fc646501f1785dcadd591092a81365b86de5c83949c75c380ab8111e4e8`）
    * `com.landscape.camera.plus`（10,000+，`9c713db272ee6cc507863ed73d8017d07bea5f1414d231cf0c9788e6ca4ff769`）
    * `com.vailsmsplus`（10,000+，`1194433043679ef2f324592220dcd6a146b28689c15582f2d3f5f38ce950d2a8`）
    * 下发载荷 SHA-256：`95aeeae8a422e917bc555a8a7a71f35648649d95bdf9c7b46669e8f1059b6cfa`
    * C2 服务器：`3.123.204[.]12`
  * **高危权限与系统组件**：`BOOT_COMPLETED`、通知监听服务（`NotificationListenerService`）、短信发送与读取权限、动态 DEX 加载

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装正常工具与休闲应用上架 Google Play 官方商店

* **行为序列与强迫交互**：
  1. **Haken 集群**：将恶意模块植入儿童涂色书、指南针（`Compass`）、二维码工具与休闲小游戏中并正常提供前台工具功能；同期**Joker 集群**伪装为照片处理、壁纸、相机增强与短信工具，以多批小规模变种形式持续绕过商店审核上架。
* **真实诱骗原话 / 界面文案**：原文未披露应用内弹窗具体社工话术；Google Play 上架页仅展示正常工具描述与分类标签（如 `"Compass"`、`"Tools"`、`"PEGI 3"`、`"Contains ads"`）。

![阶段 1 实景（报告原图）：Haken 集群指南针应用在 Google Play 商店的前台展示与安装页](../../../../assets/report_screenshots/p1_perm/research-checkpoint-com-bc7e362257_bc0a6f35.png)

![阶段 1 实景（报告原图）：Haken 集群指南针应用在 Google Play 的开发者及安装量详情页](../../../../assets/report_screenshots/p1_perm/research-checkpoint-com-bc7e362257_4edd55fb.png)

#### 阶段 2：启动首屏注册通知监听与超范围权限初始化

* **行为序列与强迫交互**：
  1. **Joker 分支**：应用在 `MainActivity.OnCreate` 初始化阶段触发恶意流程，注册广播接收器用于启用 `NotificationListenerService`（系统通知使用权），从而具备监听全部应用及短信状态栏推送的能力。
  2. **Haken 分支**：入口接收器 `BaseReceiver` 申请与指南针等基础工具功能无关的系统权限（包括 `BOOT_COMPLETED` 开机自启），确保设备重启后即可在后台激活驻留。
* **真实诱骗原话 / 界面文案**：原文未披露权限引导界面的具体文字说明。

#### 阶段 3：运营商地理围栏校验与动态加载二阶段载荷

* **行为序列与强迫交互**：
  1. **Joker 分支**：处理器通过反射调用已下载载荷中的 `mas` 方法并启动 `DirectorAct`（调用 `chris`）；若本地无载荷或执行异常则向 C2 请求拉取。`mas` 启动后优先读取设备运营商 MCC 编码，显式过滤排除美国（`310`）与加拿大（`302`），确认命中目标地区后从 C2（`3.123.204[.]12`）下载配置及二阶段 DEX 载荷并动态加载执行。
  2. **Haken 分支**：`BaseReceiver` 加载原生库 `kagu-lib` 并调用 `startTicks` 激活 `JHandler.clm`，随后启动后台任务从 C2 拉取广告点击配置并设定定时器。
* **真实诱骗原话 / 界面文案**：本阶段均为后台校验与动态加载流程，无前端展示文案。

#### 阶段 4：隐蔽 WebView 订阅扣费截获 OTP 与广告点击欺诈

* **行为序列与强迫交互**：
  1. **Joker 增值扣费与 2FA 截获**：根据 C2 配置中的优惠订阅链接（`"Offer pages"`）列表，在屏幕不可见的隐藏 `WebView` 中自动加载订购页；待运营商或服务商下发确认短信后，利用已获批的 `NotificationListenerService` 与短信权限实时截取状态栏中的一次性确认码并回填至订购页，静默完成高额增值服务扣费。
  2. **Haken 隐蔽点击变现**：定时器触发后，将恶意逻辑注入同宿主集成的 Facebook 与 Google AdMob 等广告 SDK 的 `onCreate` 生命周期（`yzt.sta`），通过反射调用 `MotionEvent.obtain` 伪造用户点击事件骗取广告结算收益。
* **真实诱骗原话 / 界面文案**：本阶段全部扣费与点击欺诈在隐藏 `WebView` 或后台完成，未向用户呈现欺骗文本。（注：Check Point 通报后 Google Play 已下架全部涉事应用。）

---

### 真实样本静态逆向与代码对抗特征

* **Haken 原生库与广告 SDK 注入架构**：
  * 入口组件 `BaseReceiver` 脱离主业务路径单独加载原生模块 `kagu-lib`（调用 `startTicks` → `com/google/android/gms/internal/JHandler.clm`），以定时器与独立工作线程分离 C2 配置拉取与广告界面点击注入（针对 AdMob/Facebook SDK `onCreate` 及 `MotionEvent` 反射模拟）。
* **Joker 字符串混淆与分阶段加载链**：
  * 采用静态密钥异或（XOR）加密敏感字符串隐藏真实意图。
  * 在 `MainActivity.OnCreate` 完成 `NotificationListenerService` 接收器注册后，通过 Java 反射与动态 DEX 加载（`mas`、`DirectorAct`、`chris`）将运营商筛选（排除 MCC 310/302）、隐藏 WebView 订阅及通知 OTP 提取逻辑延后至云端下发，降低商店静态初筛暴露面。
* **检测排查关注点**：
  * 对实用工具或摄影/壁纸类应用在首屏启动即注册 `NotificationListenerService`、同时声明发短信能力且未关联核心功能的情况实施重点告警；关注反射调用未知外部 DEX 与无可见界面加载第三方订购页的隐藏 `WebView` 行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android App Fraud - Haken Clicker and Joker Premium Dialer](https://research.checkpoint.com/2020/android-app-fraud-haken-clicker-and-joker-premium-dialer)
