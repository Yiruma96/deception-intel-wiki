# [事件] Octo2借仿冒Chrome与NordVPN叠加Zombinder诱装plugin插件黑屏远控

* **攻击类型**：Android 银行木马（Malware-as-a-Service）· 多阶段 Dropper 封装（Zombinder）+ Android 13+ 受限设置绕过 + 无障碍服务（AccessibilityService）滥用 + 设备管理器（DeviceAdmin）防卸载 + 通知拦截（`block_push_apps`）+ 低画质灰阶 VNC（`SHIT_QUALITY`）设备接管（Device Takeover / ODF）
* **活跃时间与地区**：家族溯源 2016 年（Exobot）→ 2019 年（ExobotCompact）→ 2021 年（ExobotCompact.B / Coper）→ 2022 年（Octo）→ 2024 年源码泄露及 **2024 年 9 月**原作者（网名 `Architect`）发布 **Octo2**；在野实样延续至 **2025 年 2 月** · 首发波及**意大利、波兰、摩尔多瓦、匈牙利**等欧洲多国，历史活动及目标覆盖欧洲、美国、加拿大、中东、新加坡及澳大利亚
* **涉事软件与样本**：
  * **ThreatFabric 披露 Octo2 在野伪装应用与样本**：
    * `NordVPN`（包名 `com.handedfastee5`，SHA-256：`83eea636c3f04ff1b46963680eb4bac7177e77bbc40b0d3426f5cf66a0c647ae`；另有同伪装变体 `com.eui_connectivity3`、`com.handedfastee5`、`com.nfont_systemh`）
    * `Europe Enterprise` / `Enterprise Europe Network`（包名 `com.xsusb_restore3`，SHA-256：`6cd0fbfb088a95b239e42d139e27354abeb08c6788b6083962943522a870cb98`）
    * `Google Chrome`（包名 `com.havirtual06numberresources`，SHA-256：`117aa133d19ea84a4de87128f16384ae0477f3ee9dd3e43037e102d7039c79d9`；另有同伪装变体 `com.eimoverbroadcast64`、`com.adapters_gesturalaf8`、`com.macatwatch89`、`com.pipservice2_supervision`、`com.handed_calculatorj7`）
  * **恶意家族与投递载体**：`Octo2` / `Octo`（`ExobotCompact` / `Coper` 演进分支）+ 一阶段投递封装器 `Zombinder`
  * **关联本地实测样本（均已落盘归档）**：
    * `Chrome`（包名 `com.palm.grab`，SHA-256：`09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490`，2025-02-26 捕获，`1,716,166` 字节，签名 `META-INF/ANDROIDD.RSA` 公开调试证书，内含四架构 `libvixt.so` 及加密资产 `assets/xBI.json`、`assets/MathMenu.js`、`assets/HelpDialog.js`）
    * `Chrome`（包名 `com.sense.cruel`，SHA-256：`6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b`，2025-02-08 捕获，签名 `META-INF/TESTKEY.RSA` AOSP 测试密钥，内含四架构 `libvixt.so` 及加密 JS 资产 `assets/astmediationmanager.js`）
    * `Google Chrome`（包名 `com.travelabout8`，SHA-256：`3504d9f2a2fdf021a382be4e2603acbdb5550ac2ddf26f62da1c2227b1f7f400`，`1,847,115` 字节，未加壳单 DEX `1,724,916` 字节，声明 35 项权限含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`WRITE_SETTINGS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`，无障碍服务 `com.travelabout8.p040l`，原生库 `libgiyW.so` + 密文 `raw/sloaaugs`）
  * **关键 C2 与通信机制**：基于日期的专有域名生成算法（DGA）动态生成 C2 域名，按每次请求携带随机盐（Salt）派生独立加密密钥

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒高可信应用投递与 Zombinder 一阶段伪装诱导

* **行为序列与强迫交互**：
  1. 2024 年 Octo 初代源码在地下泄露后，原作者 `Architect` 向原有 Octo1 租户免费升级开放 **Octo2**，在意大利、波兰、摩尔多瓦和匈牙利等地投放伪装为 **Google Chrome**、**NordVPN** 与 **Enterprise Europe Network（Europe Enterprise）** 的恶意安装包。
  2. 在 ThreatFabric 捕获的战役中，攻击者采用 **Zombinder** 作为第一阶段封装投递器（Dropper）：受害者下载并启动伪装成常用工具的 Zombinder 宿主后，宿主并非直接提供功能，而是在界面中弹窗要求受害者立即安装一个附加“插件（plugin）”。
  3. 该附加“plugin”即真实的 Octo2 银行木马载荷，借此分阶段安装模式引导用户绕过 Android 13+ 对侧载应用开启敏感权限的“受限设置（Restricted Settings）”拦截。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（ThreatFabric 报告披露 Zombinder 诱导文案）】**
> * 启动后，Zombinder 会在前台请求用户安装一个附加的 `"plugin"`（插件），从而将真实的 Octo2 载荷作为下一阶段安装包推入安装流程（`"upon launch, Zombinder will request the installation of an additional 'plugin' which is, in fact, Octo2"`）。

![阶段 1 实景（报告原图）：ThreatFabric 披露的 Octo2 欧洲战役伪装应用图标、应用名、包名与 SHA-256 列表（涵盖 NordVPN、Europe Enterprise 与 Google Chrome）](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-9af514c978_e9a1dc1e.png)

#### 阶段 2：运行时权限申请与仿 Chrome/Google Chrome 双语诱导无障碍授权

* **行为序列与强迫交互**：
  1. 在本地实测的 Chrome 伪装变体（`com.palm.grab` / `09dcc7dc` 与 `com.sense.cruel` / `6316ca68`）中，恶意应用桌面图标与标签均伪装为 `Chrome`，冷启动后即弹出系统标准运行时权限框索取通话管理权限，为后续监听与外呼铺路。
  2. 在本地实测的另一在野 Chrome 伪装样本 `com.travelabout8`（`3504d9f2`，显示名 `Google Chrome`）中，应用冷启动后由原生库 `libgiyW.so` 解密 `raw/sloaaugs`（459,352 字节）中的核心载荷与 WebView 引导页 `p021c`，同时顶部状态栏持续弹出西班牙语通知横幅施压，主界面展示分步引导卡片要求前往系统设置找到 `Google Chrome` 并打开无障碍开关。
  3. 受害者若在“下载的应用”列表中点开 `Google Chrome` 无障碍服务详情页，会看到开发者附带的西班牙语安全恐吓说明，诱导其认为开启该项即可“完全保护移动设备”。
  4. **拒权回环逼宫（真机 UTG 实测）**：若受害者在系统警告弹窗点击 `Deny` 拒绝授权并返回应用，仅约 2 秒后 `p021c` 引导页与顶部通知横幅即被再次强行拉起，形成拒权后循环施压（`RELAUNCHED_LURE_DIALOG`）。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Chrome 运行时权限弹窗（`com.palm.grab` / `com.sense.cruel` 实拍）】**
> * `"Allow Chrome to make and manage phone calls?"`（是否允许 Chrome 拨打和管理电话？——附 `Allow` / `Deny` 按钮）
>
> **【仿冒 Google Chrome 无障碍引导 WebView 与顶部通知（`com.travelabout8` 实拍）】**
> * 顶部持续施压通知：`"Habilite el servicio / Google Chrome"`（请启用服务 / Google Chrome）
> * 主引导页卡片：`"Enable Accessibility Service"` / `"• Find 'Google Chrome'"` / `"• Set switch ON"` / 按钮 `"Open Settings"` / 底部按钮 `"Activar Servicio Google Chrome"`（激活 Google Chrome 服务）
> * 系统无障碍服务详情页描述文案：`"Habilite esta opción para proteger totalmente su dispositivo móvil"`（启用此选项以完全保护您的移动设备）

![阶段 2 实景（本机实拍）：`com.palm.grab`（`09dcc7dc`）桌面伪装 Chrome 图标并弹出通话权限请求](../../../../assets/samples/android/09dcc7dcdb48_emu_step1.png)

![阶段 2 实景（本机实拍）：`com.sense.cruel`（`6316ca68`）浅色主题下以 Chrome 名义弹出通话权限请求](../../../../assets/samples/android/6316ca685bcf_emu_step1.png)

![阶段 2 实景（本机实拍）：`com.travelabout8`（`3504d9f2`）的 `p021c` 无障碍引导页与顶部西班牙语通知横幅](../../../../assets/samples/android/3504d9f2a2fd_raw_frame.png)

![阶段 2 实景（本机实拍）：`com.travelabout8`（`3504d9f2`）真机 9 帧完整 UTG 流转（p021c 引导 → 系统无障碍列表 → 服务详情西语恐吓 → Deny 拒权后 2 秒重拉对话窗）](../../../../assets/samples/android/3504d9f2a2fd_utg_storyboard.png)

#### 阶段 3：DGA 接入 C2、通知截获（`block_push_apps`）与反分析载荷解密

* **行为序列与强迫交互**：
  1. 样本安装并获权激活后，Octo2 首先通过原生加解密链路释放第二层原生库，由该库在内存中完成主恶意载荷解密、会话加密密钥生成以及基于日期的专有 DGA 域名计算，从而在无需重新打包的情况下动态切换 C2 地址。
  2. 每次向 C2 发送数据时，Octo2 不再沿用旧版静态硬编码密钥，而是为每一次请求单独派生密钥，并将加密盐值（Salt）随请求报文一并发送给 C2 服务器，供服务端同步派生密钥解密。
  3. 初始化配置阶段，Octo2 从 C2 接收名为 `block_push_apps` 的目标应用包名列表：一旦监测到列表内目标银行或金融应用弹出推送通知，木马立即在系统侧将其截获并阻断展示，防止受害者察觉异动或收到安全提醒。

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面诱骗文案（静默后台交互与通知屏蔽）。

#### 阶段 4：低画质灰阶 VNC（`SHIT_QUALITY`）黑屏接管与端内资金盗转

* **行为序列与强迫交互**：
  1. 操作员通过 C2 发起远程设备接管（Device Takeover / ODF）会话，在受害者设备上实施实时远程点击、输入与银行应用操作，绕过新设备登录风控。
  2. 针对移动网络带宽受限场景，Octo2 开发者新增了名为 `SHIT_QUALITY` 的远程会话参数：操作员启用该参数后，木马会将屏幕截图每个像素的编码字节数减半、转为灰度图像（gray tones）并大幅降低 JPEG 压缩质量后再回传 C2，以牺牲画质换取弱网环境下的低延迟与连接稳定性，确保远程控屏操作不中断。
  3. 配合通知截获、短信读写（`READ_SMS`/`RECEIVE_SMS`）以及遮罩/覆盖层攻击，操作员在受害者无感知的情况下窃取交易验证信息并直接在受害者本机完成银行账户资金划转。

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体覆盖层诱骗原话。

---

### 真实样本静态逆向与代码对抗特征

1. **家族演进与 C2/加密对抗（ThreatFabric 实证）**：
   * 2016 年 Exobot → 2019 年轻量版 ExobotCompact → 2021 年 ExobotCompact.B（又称 Coper）→ 2022 年以“Octo”品牌在地下论坛运营（`Architect` 宣称持有）→ 2024 年 Octo 源码泄露导致大量分叉（Forks）出现，随后原作者推出 Octo2（对 Octo1 老客户同价优先开放）。
   * **多层原生解密与动态密钥派生**：主体代码在运行时先解密并动态加载额外原生库，再由该原生库负责解密恶意主载荷、按每次请求配合报文内 `Salt` 派生临时通信密钥，并执行专有日期型 DGA 算法生成 C2 域名。
   * **低带宽远程控屏配置项**：引入 `SHIT_QUALITY` 开关参数与初始化字段 `block_push_apps`，分别用于灰阶低码率 VNC 传输优化和定向屏蔽银行 App 推送通知。

![家族演进实景（报告原图）：ThreatFabric 绘制的 ExobotCompact 到 Octo2（2016–2024）演进时间线](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-9af514c978_54f4645e.png)

2. **本地在野实样静态指纹对照**：
   * **未加壳明文 DEX 实样（`com.travelabout8` / `3504d9f2`）**：含 1 个未加壳 DEX（`1,724,916` 字节），Manifest 明文声明 35 项权限，命中 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`；无障碍服务注册为 `com.travelabout8.p040l`（配置资源 `res/xml/phpnse.xml`，全局通配未限定 `packageNames`），内嵌 15 份 HTML/JS 资产，并通过 `libgiyW.so`（符号 `Java_com_travelabout8_ULKkhHuxzPtRfGp_pRGFNbuT`）解密 `raw/sloaaugs`（`459,352` 字节）。
   * **原生加密壳与混淆资源实样（`com.palm.grab` / `09dcc7dc` 与 `com.sense.cruel` / `6316ca68`）**：两者均伪装显示名为 `Chrome`，内嵌 `arm64-v8a`、`armeabi-v7a`、`x86_64`、`x86` 四架构 `libvixt.so`；其中 `09dcc7dc` 仅解出 `META-INF/ANDROIDD.RSA` 调试签名块，且 `assets/MathMenu.js`、`assets/HelpDialog.js` 带有口令加密压缩保护导致常规解压中断；`6316ca68` 使用 `META-INF/TESTKEY.RSA` AOSP 测试密钥签名，并在 `assets/astmediationmanager.js` 处存在同款口令加密中断特征，配合广告/桥接 JS 资产（`apn_omsdk.js`、`native-bridge.js`）混杂干扰静态解析。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: Octo2 European Banks Under Attack](https://www.threatfabric.com/blogs/octo2-european-banks-already-under-attack-by-new-malware-variant)
* **真实下载样本**：
  * `com.palm.grab`（`Chrome`）：SHA-256 `09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Octo_09dcc7dcdb48_09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_09dcc7dcdb4827bc.apk`（[本地样本分析](../../01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%A6%96%E5%B1%8F%E7%9B%B4%E8%B7%B3%E7%B3%BB%E7%BB%9F%E8%AE%BE%E7%BD%AE/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Octo_com.palm.grab_09dcc7dc.md)）
  * `com.sense.cruel`（`Chrome`）：SHA-256 `6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Octo_Coper_6316ca685bcf_6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_Coper_6316ca685bcf327e.apk`（[本地样本分析](../../../%E5%85%B6%E4%BB%96%E5%B9%B3%E5%8F%B0%E4%B8%8E%E8%B7%A8%E7%AB%AF/Android%E9%9D%9E%E6%97%A0%E9%9A%9C%E7%A2%8D%E5%85%B6%E4%BB%96%E6%9D%83%E9%99%90/%5Bsample%5D%20Octo_com.sense.cruel_6316ca68.md)）
  * `com.travelabout8`（`Google Chrome`）：SHA-256 `3504d9f2a2fdf021a382be4e2603acbdb5550ac2ddf26f62da1c2227b1f7f400` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_3504d9f2a2fdf021.apk`（[本地样本分析](../../02_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%98%BB%E6%96%AD%E4%B8%94%E6%8B%92%E6%9D%83%E6%AD%BB%E5%BE%AA%E7%8E%AF%E6%8B%89%E8%AE%BE%E7%BD%AE/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Octo_GoogleChrome_es_3504d9f2.md)）
* 同案合并归档补充哈希（源自合并前同实例条目 `[事件] Octo2伪装NordVPN与Zombinder插件绕受限设置及弱网灰度VNC木马.md`）：`4fb5c7cafc9eea1117fe8fe205e92789fc68d1b91c36b20ebaa73e4db32985fd`、`80592121882b2213e44149d3fd155c0ee9565bbc85a3a3f62db0c07693a6c1be`、`92569006d7dac7c2cebb9f7d5ce3a81505392e1364fb4061d011053a7e1967c3`、`c44a4a35a693037e4a2da1ff9896c9bed000dee87261b8f3334d22b3d87cfe40`、`da37ef5fc9e3fbfe8e54fb0d52825b049795428490a276644a3b6b5e77be2d69`
