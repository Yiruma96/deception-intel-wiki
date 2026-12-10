# [事件] Fleckpe伪装官方商店修图壁纸应用诱授通知栏权限后台静默订购

* **攻击类型**：Android 官方商店订阅欺诈木马（Subscription Trojan / Toll Fraud） / 正规功能掩护诱授通知访问权限、离屏隐蔽 WebView 自动触发运营商代计费订阅与通知栏截码
* **活跃时间与地区**：2022 年起持续活跃，2023 年 5 月由 Kaspersky Securelist 公开披露（报道发布时涉事 11 款应用均已从 Google Play 下架，但可能仍有未发现变种） · 主要面向泰国用户（样本内置硬编码泰国 MCC/MNC 测试值，且 Google Play 评论区以泰语用户为主），Kaspersky 遥测同时显示在波兰、马来西亚、印度尼西亚和新加坡存在实际受害设备 · 定量指标：在 Google Play 发现 `11` 款感染 `Fleckpe` 的应用，累计安装量超过 `620,000` 台设备（实际感染量可能更高）
* **涉事软件与样本**：
  * **恶意家族**：`Trojan.AndroidOS.Fleckpe`（Kaspersky 检出名；继 `Jocker` 与 `Harly` 之后的新一代 Google Play 订阅木马家族）
  * **11 款已核验 Google Play 涉事包名**（伪装美颜瘦身相机、照片编辑器、GIF 制作、涂鸦及高清壁纸包）：
    * `com.impressionism.prozs.app`
    * `com.picture.pictureframe`
    * `com.beauty.slimming.pro`
    * `com.beauty.camera.plus.photoeditor`
    * `com.microclip.vodeoeditor`
    * `com.gif.camera.editor`
    * `com.apps.camera.photos`
    * `com.toolbox.photoeditor`
    * `com.hd.h4ks.wallpaper`
    * `com.draw.graffiti`
    * `com.urox.opixe.nightcamreapro`
  * **关联样本 MD5 哈希（共 22 个）**：
    * `F671A685FC47B83488871AE41A52BF4C`、`5CE7D0A72B1BD805C79C5FE3A48E66C2`、`D39B472B0974DF19E5EFBDA4C629E4D5`、`175C59C0F9FAB032DDE32C7D5BEEDE11`、`101500CD421566690744558AF3F0B8CC`、`7F391B24D83CEE69672618105F8167E1`、`F3ECF39BB0296AC37C7F35EE4C6EDDBC`、`E92FF47D733E2E964106EDC06F6B758A`、`B66D77370F522C6D640C54DA2D11735E`、`3D0A18503C4EF830E2D3FBE43ECBE811`、`1879C233599E7F2634EF8D5041001D40`、`C5DD2EA5B1A292129D4ECFBEB09343C4`、`DD16BD0CB8F30B2F6DAAC91AF4D350BE`、`2B6B1F7B220C69D37A413B0C448AA56A`、`AA1CEC619BF65972D220904130AED3D9`、`0BEEC878FF2645778472B97C1F8B4113`、`40C451061507D996C0AB8A233BD99FF8`、`37162C08587F5C3009AFCEEC3EFA43EB`、`BDBBF20B3866C781F7F9D4F1C2B5F2D3`、`063093EB8F8748C126A6AD3E31C9E6FE`、`8095C11E404A3E701E13A6220D0623B9`、`ECDC4606901ABD9BB0B160197EFE39B7`
  * **关联 C&C 服务器清单（共 31 个域名/IP）**：
    * `hxxp://ac.iprocam[.]xyz`、`hxxp://ad.iprocam[.]xyz`、`hxxp://ap.iprocam[.]xyz`
    * `hxxp://b7.photoeffect[.]xyz`、`hxxp://ba3.photoeffect[.]xyz`、`hxxp://f0.photoeffect[.]xyz`
    * `hxxp://m11.slimedit[.]live`、`hxxp://m12.slimedit[.]live`、`hxxp://m13.slimedit[.]live`
    * `hxxp://ba.beautycam[.]xyz`、`hxxp://f6.beautycam[.]xyz`、`hxxp://f8a.beautycam[.]xyz`
    * `hxxp://ae.mveditor[.]xyz`、`hxxp://b8c.mveditor[.]xyz`、`hxxp://d3.mveditor[.]xyz`
    * `hxxp://fa.gifcam[.]xyz`、`hxxp://fb.gifcam[.]xyz`、`hxxp://fl.gifcam[.]xyz`
    * `hxxp://a.hdmodecam[.]live`、`hxxp://b.hdmodecam[.]live`、`hxxp://l.hdmodecam[.]live`
    * `hxxp://vd.toobox[.]online`、`hxxp://ve.toobox[.]online`、`hxxp://vt.toobox[.]online`
    * `hxxp://54.245.21[.]104`
    * `hxxp://t1.twmills[.]xyz`、`hxxp://t2.twmills[.]xyz`、`hxxp://t3.twmills[.]xyz`
    * `hxxp://api.odskguo[.]xyz`、`hxxp://gbcf.odskguo[.]xyz`、`hxxp://track.odskguo[.]xyz`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借实用修图与壁纸工具伪装上架官方商店

* **行为序列与强迫交互**：
  1. 攻击者开发了至少 11 款具备真实基础功能（美颜相机、瘦身修图、视频剪辑、GIF 相机、涂鸦绘图及高清壁纸设置）的 Android 应用，并将经过重度混淆的恶意 Native 释放器打包进应用中，成功绕过 Google Play 上架安全检测。
  2. 凭借实用工具外观与官方商店背书，这批应用自 2022 年起在 Google Play 累计获得超过 `620,000` 台设备的安装量（泰语用户评论尤为集中）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：首次启动以“正常功能掩护”诱导授予通知栏读取权限

* **行为序列与强迫交互**：
  1. 受害者在首次启动应用时，应用直接向用户请求授予系统“通知访问权限（Notification Access）”。
  2. 在用户授权后，应用前台正常呈现并运行其承诺的合法功能——例如正常提供照片滤镜编辑或安装手机壁纸，使受害者在专注修图或设置壁纸的过程中完全察觉不到后台正在同步启动的恶意订阅流程。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 应用在首次运行时向用户请求系统通知读取权限（`"access to which was asked at the first run"`），同时前台持续向受害者提供正常的照片编辑或壁纸设置等合法功能以掩盖后续异常行为。

#### 阶段 3：读取设备运营商编码并离屏加载付费订阅页面

* **行为序列与强迫交互**：
  1. 应用启动后即刻加载一个高度混淆的 Native 原生库（`native library`），从中解密 `assets` 目录中隐藏的恶意 Payload 并投入运行。
  2. 恶意 Payload 主动连接攻击者的 C&C 服务器（如 `ac.iprocam[.]xyz`、`m11.slimedit[.]live` 等），上报受害设备的 `MCC`（移动国家代码）和 `MNC`（移动网络代码），用以精准识别受害者所属国家及移动运营商。
  3. C&C 服务器根据运营商信息下发对应的增值付费订阅页面链接，木马随即在**不可见的后台浏览器（invisible web browser / 离屏 WebView）**中加载该页面，并代表用户自动发起付费订阅流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静默截取系统通知栏验证码自动填入完成扣费

* **行为序列与强迫交互**：
  1. 当运营商增值订阅网关向受害者手机发送需要二次确认的短信验证码（confirmation code）时，木马利用阶段 2 骗取到的系统通知访问权限，直接从系统通知栏中静默读取并提取确认码。
  2. 木马将截取到的验证码自动填入不可见 WebView 中的对应输入框并提交，全程无需用户任何点击确认即完成高价增值业务订阅；而此时受害者仍在毫无察觉地使用前台的修图或壁纸功能，往往直到话费账单出现不明扣款后才发现受害。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征
* **Native 层解密加载（Dropper 架构）**：应用启动即调用高度混淆的 Native 原生库（`.so`），由 Native 释放器从 `app assets` 资源目录动态解密并加载恶意 Payload，从而有效规避传统针对 Java/DEX 层静态扫描的商店安全审计。
* **C&C 通信与运营商指纹识别**：样本向 C&C 上报 `MCC`（Mobile Country Code）与 `MNC`（Mobile Network Code）以匹配运营商扣费网关；Kaspersky 在逆向分析中发现样本内硬编码了**泰国测试用 MCC 与 MNC 值**，印证其主力测试与打击目标指向泰国移动网络用户。
* **核心逻辑向 Native 层迁移的对抗演进**：
  * 早期版本中 Payload 独立承担较完整的订阅交互；在最新演化版本中，攻击者将**绝大多数核心订阅业务代码直接迁移至 Native 方法（`Core logic inside the native method`）内部**。
  * 此时解密出来的上层 Payload 仅保留最精简的“桥梁（bridge）”职责——只负责拦截系统通知与渲染不可见网页（WebView），连接 Native 核心逻辑与 Android 系统购买组件，同时对最新版 Payload 也补充了代码混淆，以此大幅增加安全工具与分析人员的逆向难度。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kaspersky Securelist: Fleckpe Trojan Subscribers on Google Play](https://securelist.com/fleckpe-a-new-family-of-trojan-subscribers-on-google-play/109643)
