# [事件] Xamalicious安卓后门伪装健康计步与星座占卜应用诱导开启无障碍接管设备案

* **攻击类型**：高危权限诱导（无障碍服务滥用） · 跨平台后门与广告点击欺诈
* **活跃时间与地区**：2020 年中期起在 Google Play 潜伏分发，2023 年 12 月 22 日由 McAfee Labs 公开披露（第三方应用市场持续活跃） · 美洲（美国、巴西、阿根廷为主）及欧洲（英国、西班牙、德国） · 涉及约 25 款恶意应用，仅 Google Play 累计安装量至少 327,000 次（另含第三方市场持续感染）
* **涉事软件与样本**：恶意家族 `Android/Xamalicious`（与 2019 年上架的广告欺诈应用 `Cash Magnet` (`com.uicashmagnet`) 同源）；伪装载体涵盖健康计步、星座占卜、游戏及工具类应用，代表性样本包括 `Essential Horoscope for Android`（`com.anomenforyou.essentialhoroscope`，10 万次安装，`dfdca848aecb3439b8c93fd83f1fd4036fc671e3a2dcae9875b4648fd26f1d63`）、`3D Skin Editor for PE Minecraft`（`com.littleray.skineditorforpeminecraft`，10 万次安装，`e694f9f7289677adaf2c2e93ba0ac24ae38ab9879a34b86c613dd3c60a56992d`）、`Logo Maker Pro`（`com.vyblystudio.dotslinkpuzzles`，10 万次安装，`1bfc02c985478b21c6713311ca9108f6c432052ea568458c8bd7582f0a825a48`）、`Count Easy Calorie Calculator`（`com.lakhinstudio.counteasycaloriecalculator`，1 万次安装，`899b0f186c20fdbfe445b4722f4741a5481cd3cbcb44e107b8e01367cccfdda3`）、`Numerology: Personal horoscope & Number predictions`（`com.Ushak.NPHOROSCOPENUMBER`，1,000 次安装，`acb5de2ed2c064e46f8d42ee82feabe380364a6ef0fbfeb73cf01ffc5e0ded6b`）、`Step Keeper: Easy Pedometer`（`com.browgames.stepkeepereasymeter`，500 次安装，`117fded1dc51eff3788f1a3ec2b941058ce32760acf61a35152be6307f6e2052`），以及关联的 `Cash Magnet` 隐匿马甲 `LetterLink`（`com.regaliusgames.llinkgame`，1,000 次安装，`6953ba04233f5cf15ab538ae191a66cb36e9e0753fcaeeb388e3c03260a64483`）与 `Dots: One Line Connector`（`com.orlovst.dots`）；高危权限为 Android 无障碍服务（Accessibility Services）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商店伪装上架与诱骗下载

* **行为序列与强迫交互**：
  1. 攻击者使用开源跨平台框架 Xamarin 构建约 25 款伪装应用，冒充健康计步、卡路里计算、星座占卜、游戏及效率工具，自 2020 年中期起陆续上架 Google Play 并同步扩散至第三方应用市场。
  2. 关联马甲应用（如 `LetterLink`、`Dots: One Line Connector`）借游戏或益智外观隐藏 `Cash Magnet` 广告欺诈内核；原版 `Cash Magnet` 在应用商店以“被动挂机收益”吸引用户安装，被下架后改以虚假截图与马甲游戏持续引流。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（关联应用商店宣传文案）】**
> * 原版 `Cash Magnet` 在商店描述中宣称其为被动收入应用，声称用户可通过运行自动广告每月赚取最高 30 美元，并承诺累计积分可兑换零售礼品卡或加密货币（其余健康计步与占卜伪装应用的商店描述原文未披露逐字原话）。

#### 阶段 2：首次启动强迫诱导开启无障碍服务

* **行为序列与强迫交互**：
  1. 受害者安装并首次打开伪装应用（以 `Numerology: Personal horoscope & Number predictions` 为代表）后，应用不提供正常业务功能，而是立刻弹出权限引导界面。
  2. 界面声称必须开启系统无障碍服务才能正常运行，并提供分步操作指引，诱导受害者忽略 Android 系统连续弹出的高危权限风险提示，手动完成无障碍服务授权。
* **真实诱骗原话 / 界面文案**：

> **【应用首次启动权限引导文案】**
> * 引导弹窗以 `"correct work"`（保证正常运作）为由要求受害者启用系统无障碍服务，并给出逐步开启指引以绕过系统风险告警。

#### 阶段 3：设备环境探测与二阶段载荷精准投递

* **行为序列与强迫交互**：
  1. 获取无障碍权限后，恶意程序在后台静默采集硬件指纹、运营商与 SIM 卡信息、IP 归属地、已安装应用列表，以及 Root、ADB 调试与模拟器环境指标并加密回传 C2 服务器。
  2. C2 服务端对设备真实性进行严格筛查——若检测到设备已 Root、开启 ADB 连接或缺少 SIM 卡，则拒绝下发后续载荷；仅对通过校验的真实受害设备返回定制加密的二阶段程序集。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：内存动态加载接管设备与欺诈变现

* **行为序列与强迫交互**：
  1. 一阶段样本将服务端下发的二阶段程序集解密并动态加载至内存运行，依托已获得的无障碍服务接管屏幕观测与交互能力，同时具备静默自更新主 APK 的能力。
  2. 结合与 `Cash Magnet` 的强关联，攻击者可在受害者无感知状态下自动点击广告、静默安装推广应用及执行联盟营销欺诈变现，亦保留拓展为间谍软件或银行木马的后门控制能力；部分隐匿马甲（如 `Dots: One Line Connector`）启动后则脱离商店游戏截图直接弹出登录凭据输入框。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Xamarin 跨平台封装隐蔽性**：不同于常规 Java/DEX 或原生 ELF 恶意软件，Xamalicious 采用 .NET/C# 编写并经 Xamarin 编译为动态链接库（常见 `core.dll` 与特定包名 DLL），经 LZ4 压缩嵌入 APK `/assemblies` 目录或 BLOB 资源中，借助打包形态与代码混淆长期规避传统安全引擎查杀。
* **多层加密通信与设备绑定载荷**：客户端与 C2 路径 `/Updater` 的交互在 HTTPS 之外叠加 JWE 加密封装；二阶段载荷采用对称加密传输，其解密密钥由目标设备的唯一标识及机型参数动态派生，大幅提高离线静态提取与重放分析门槛。
* **动态反射加载与团伙同源特征**：样本在本地落地二阶段模块（如 `cache.bin`，内含混淆的 `MegaSDKXE` 类）后通过 .NET 反射机制动态载入内存执行；逆向确认 `LetterLink`、`Dots: One Line Connector` 与 Xamalicious 样本复用相同的核心库、C2 架构及硬编码加密密钥参数，构成与 `Cash Magnet` 开发者同源的直接技术证据。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Stealth Backdoor Android/Xamalicious Actively Infecting Devices | McAfee Labs](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/stealth-backdoor-android-xamalicious-actively-infecting-devices)
