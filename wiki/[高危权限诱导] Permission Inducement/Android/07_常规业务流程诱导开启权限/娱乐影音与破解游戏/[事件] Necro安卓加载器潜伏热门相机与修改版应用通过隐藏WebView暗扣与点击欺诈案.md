# [事件] Necro安卓加载器潜伏热门相机与修改版应用通过隐藏WebView暗扣与点击欺诈案

* **攻击类型**：金融欺诈 · Android 供应链/修改版（Mod）木马化植入、图像隐写多阶段载荷投递、隐藏 WebView 广告点击欺诈与潜在静默订购付费服务
* **活跃时间与地区**：2024 年 8 月下旬至 2024 年 9 月（追溯至 2019 年 CamScanner 同家族攻击） · 全球范围（俄罗斯、巴西、越南攻击量位居前三） · 原文披露定量指标：仅 Google Play 受感染应用总安装量即超过 **1,100 万台** Android 设备（`Wuta Camera` 超 **1,000 万次**下载、`Max Browser` 超 **100 万次**下载），加上第三方非官方站点的破解/修改版应用，实际受波及设备规模更大；2024 年 8 月 26 日至 9 月 15 日期间，卡巴斯基 KSN 安全网络在全球拦截超过 **10,000 次** Necro 攻击。
* **涉事软件与样本**：
  * **Google Play 涉事应用（疑似开发者接入不可信第三方广告 SDK 导致）**：
    * `Wuta Camera`（无他相机）：自 `6.3.2.148` 起感染，含 `6.3.2.148`（MD5: `4e9bf3e8173a6f3301ae97a3b728f6f1`）、`6.3.4.148`（MD5: `4c2bdfcc0791080d51ca82630213444d`）、`6.3.5.148`（MD5: `30d69aae0bdda56d426759125a59ec23`）、`6.3.6.148`（MD5: `1cab7668817f6401eb094a6c8488a90c`）；于 `6.3.7.138` 移除恶意代码
    * `Max Browser`：自 `1.2.0` 起感染，含 `1.2.0`（MD5: `b69a83a7857e57ba521b1499a0132336`）、`1.2.2`（MD5: `247a0c5ca630b960d51e4524efb16051`）、`1.2.3`（MD5: `52a2841c95cfc26887c5c06a29304c84`）、`1.2.4`（MD5: `28b8d997d268588125a1be32c91e2b92`）；Google Play 下架后仍流传于第三方渠道
  * **第三方非官方渠道涉事修改版应用（Mods）**：
    * `Spotify Plus` v18.9.40.5（包名/渠道标识 `com.spoti.plus`，`appVersion`: `1020000005`，分发站 `spotiplus[.]xyz`，MD5: `acb7a06803e6de85986ac49e9c9f69f1`）
    * WhatsApp 修改版：`GBWhatsApp` v2.22.63.16（MD5: `0898d1a6232699c7ee03dd5e58727ede`）、`FMWhatsApp` v20.65.08（MD5: `1590d5d62a4d97f0b12b5899b9147aea`），均盗用 Google Play 合法贴纸应用包名 `com.leapzip.animatedstickers.maker.android`
    * 游戏修改版：`Minecraft`、`Stumble Guys`、`Car Parking Multiplayer`、`Melon Sandbox`
  * **恶意家族与各阶段组件**：
    * 检出家族：`HEUR:Trojan-Downloader.AndroidOS.Necro.f`、`HEUR:Trojan-Downloader.AndroidOS.Necro.h`
    * 一级加载模块：`adsrun` / `Coral SDK`（含 OLLVM 混淆 Native 库 `libcoral.so`，加载 `sdk.fkgh.mvp.SdkEntry.run`）及 `SecAPK` 保护变体
    * 隐写及二级载荷：`shellPlugin`（`hxxps://adoss.spinsok[.]com/plugin/shellP_100.png.png`，提取载荷 MD5: `fa217ca023cda4f063399107f20bd123`；`hxxps://adoss.spinsok[.]com/plugin/shellE_30.png`，提取载荷 MD5: `59b44645181f4f0d008c3d6520a9f6f3`；中间载荷 MD5: `37404ff6ac229486a1de4b526dd9d9b6`）
    * 三级功能插件：`NProxy`（`Trojan.AndroidOS.Necro.g`，MD5: `ed6c6924201bc779d45f35ccf2e463bb`）、`Cube` / `Cube SDK`（`Trojan.AndroidOS.Necro.j`，MD5: `874418d3d1a761875ebc0f60f9573746`、`cfa29649ae630a3564a20bf6fb47b928`）、`Island`（`Trojan.AndroidOS.Necro.i`，MD5: `b3ba3749237793d2c06eaaf5263533f2`）、`Web` / `Lotus SDK`（`Trojan.AndroidOS.Necro.d`，MD5: `ccde06a19ef586e0124b120db9bf802e`）、`Happy SDK`（`Trojan-Downloader.AndroidOS.Necro.b`，MD5: `36ab434c54cce25d301f2a6f55241205`）、`Jar SDK`（`Trojan-Downloader.AndroidOS.Necro.b`，MD5: `1eaf43be379927e050126e5a7287eb98`）、`Tap`（`Trojan.AndroidOS.Necro.l`，MD5: `522d2e2adedc3eb11eb9c4b864ca0c7f`）
  * **C2 与远程基础设施**：`oad1.bearsplay[.]com`、`oad1.azhituo[.]com`（`https://oad1.azhituo.com:9190`）、Google Firebase Remote Config、`47.88.246[.]111`、`174.129.61[.]221`、`47.88.245[.]162`、`47.88.190[.]200`、`47.88.3[.]73`、`hsa.govsred[.]buzz`、`justbigso[.]com`、`bear-ad.oss-us-west-1.aliyuncs[.]com`
  * **高危权限与系统能力**：悬浮窗权限（在其他应用上层显示窗口）、`DexClassLoader` 动态加载、`IPC Binder` 跨进程调起安装服务（`bird_vm_msg_service`）、Java 反射实例化 `WebView` 工厂绕过进程权限校验、TCP Socket 代理转发

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方商店与第三方修改版双渠道诱装（2024 年 8 月 – 9 月）

* **行为序列与强迫交互**：
  1. **官方商店供应链投毒**：攻击者借助不可信的第三方广告集成方案，将新版 Necro 加载器嵌入 Google Play 热门应用 `Wuta Camera`（v6.3.2.148–6.3.6.148，下载量超 1,000 万次）与 `Max Browser`（v1.2.0–1.2.4，下载量超 100 万次），用户受高下载量与正常应用评分吸引直接从官方商店安装。
  2. **非官方修改版（Mod）站群引流**：同时，攻击者在 `spotiplus[.]xyz` 及多个关联页面上架名为 `Spotify Plus`（v18.9.40.5）的修改版应用，并通过非官方渠道分发 `GBWhatsApp`、`FMWhatsApp`（伪用 Google Play 合法贴纸应用包名 `com.leapzip.animatedstickers.maker.android`）以及 `Minecraft`、`Stumble Guys`、`Car Parking Multiplayer`、`Melon Sandbox` 等游戏破解版。
  3. 模组下载页以“免费解锁官方不具备的高级定制功能”“无限在线及离线收听”“已通过安全认证与官方验证”等虚假徽章与绿色醒目下载按钮诱导用户侧载 APK。
* **真实诱骗原话 / 界面文案**：

> **【Spotify Plus 修改版下载站诱导按钮与虚假安全认证标签】**
> * "Download Spotify MOD APK"（“下载 Spotify 修改版 APK”）
> * "Security Verified"（“安全已验证”）
> * "Official Certification"（“官方认证”）
>
> **【原文转述话术】**
> * 模组站点声称该修改版已通过认证、安全可靠，并免费解锁订阅权限（提供无限在线与离线收听）及诸多官方应用所没有的附加定制功能。

#### 阶段 2：启动唤醒、环境探测与 PNG 图像隐写提取二级载荷

* **行为序列与强迫交互**：
  1. 用户启动受感染应用后，自定义 `Application` 子类的 `onCreate` 方法初始化 `adsrun` SDK 并启动 `Coral SDK`（在 WhatsApp 修改版中，加载器先生成 `0–99` 随机数，按包名设定阈值 `>9` 或 `>15`，以 `84%` 或 `90%` 的概率触发恶意分支，并从 Google Firebase Remote Config 拉取配置）。
  2. `Coral SDK` 使用基于固定常量种子的标准 Java 伪随机数生成器生成替换密码表，将收集到的设备与应用指纹 JSON 加密后以 POST 请求发往 C2（`oad1.bearsplay[.]com` 或 `oad1.azhituo[.]com:9190`）。
  3. C2 返回包含 `shellP` 信息的 JSON，指向伪装 PNG 图片 URL（如 `hxxps://adoss.spinsok[.]com/plugin/shellP_100.png.png`）。模块下载 PNG 并比对 MD5（如 `F338384C5B4BC7D55681A3532273B4EB`）后，利用 `getPixel` 提取蓝色通道像素字节流：前 4 字节（小端序）为载荷长度，其后为 Base64 编码的 JAR 文件（提取 MD5 为 `fa217ca023cda4f063399107f20bd123`）。
  4. 加载器通过经 OLLVM 混淆的 Native 库 `libcoral.so`（或非 Native 直接 Base64 解码方式）利用 `DexClassLoader` 动态加载并执行 `sdk.fkgh.mvp.SdkEntry.run()`，正式激活二级恶意载荷 `shellPlugin`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面话术（全程在应用启动后于后台静默完成）。

#### 阶段 3：设备画像上报、防分析清理与特权 WebView 反射绕过

* **行为序列与强迫交互**：
  1. 二级载荷读取内置 JSON 配置（含 `hs` C2 地址组、`ps` 插件禁载替补列表、`mp` 模块参数与 `PMask` 解密种子 `159`、`rp` 服务开关），并通过 `PluginServer` 上报详尽的设备与环境信息，包括屏幕尺寸、内存、IMEI、IMSI、系统版本、是否开启 USB 调试（ADB）与开发者模式、模拟器特征以及宿主应用信息。
  2. 随后 C2 下发三级加密插件列表（支持 `new`/`enc` 替换密码、`ssd` DES 算法或 `ori` 明文），以异步广播方式下载并通过 `dex`（`DexClassLoader`）、`res`（资源更新）或 `apk`（通过 `IPC Binder` 向 `bird_vm_msg_service` 传递已下载 APK 信息以潜在静默安装任意应用）三种模式加载运行。
  3. 其中核心点击/订阅插件 `Web / Lotus SDK`（`Trojan.AndroidOS.Necro.d`）会依据 `CheckAbnormal` 标志检测调试器与 USB ADB 连接（若命中则清空 `Logcat` 日志抹除痕迹），同时检查是否拥有“在其他应用上层显示窗口（悬浮窗）”权限，并每两小时运行一次恶意任务。
  4. 为在特权进程上下文中绕过 Android 系统禁止创建 `WebView` 的默认限制，该插件直接通过 Java 反射机制实例化 `WebView` 工厂（`WebViewFactory`），绕过当前进程权限校验并创建不可见窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面话术（该阶段主要针对系统校验与分析环境的后台静默对抗）。

#### 阶段 4：隐藏 WebView 后台刷量、JS 自动点击与增值服务暗扣变现

* **行为序列与强迫交互**：
  1. **后台静默打开链接与注入 JS 点击/暗扣（`Web` / `Tap` 插件）**：`Web` 插件从 `main` URL（失败时回退至 `default`）拉取目标网页列表，在不可见 `WebView` 窗口中后台加载并处理页面交互元素；同时可下载并执行额外可执行组件以替换 `WebView` 加载的链接、在被替换链接的 URL 参数中注入额外信息（如付费订阅确认码），以及执行任意 JavaScript 代码（`Tap` 插件亦从 C2 拉取任意 JS 代码与 WebView 接口执行后台广告浏览），从而在用户毫无感知的情况下点击广告或订购付费增值服务。
  2. **高频弹窗干扰（`Island` 插件）**：生成伪随机毫秒间隔，定时向受害者设备弹出侵入式广告并交互刷量。
  3. **设备代理隧道劫持（`NProxy` 插件）**：通过自定义 TCP Socket 协议连接硬编码 C2，将受害者 Android 设备变为恶意流量转发节点（住宅代理隧道）。
* **真实诱骗原话 / 界面文案**：原文未披露欺诈广告页或付费订阅确认页内的具体网页文字（页面均在后台不可见 WebView 中加载并由 JS 自动交互，未向受害者前台展示）。

---

### 真实样本静态逆向与代码对抗特征

* **一级加载器 C2 通信加密与设备遥测载荷（`Coral SDK`）**：
  * 采用以固定常量为种子的标准 Java PRNG 生成替换密码加密 POST 请求与响应；典型上报 JSON 结构如下：
```json
{
  "appId": "REDACTED",
  "channelId": "com.spoti.plus",
  "androidId": "REDACTED",
  "isAdb": false,
  "isProxy": false,
  "isSimulator": false,
  "isDebug": false,
  "localShellVer": 0,
  "sdkVer": 116,
  "appVersion": "1020000005",
  "appVersionName": "18.9.40.5"
}
```
  * C2 典型下发隐写载荷指令 JSON：
```json
{
  "code": 0,
  "result": [{
    "md5": "F338384C5B4BC7D55681A3532273B4EB",
    "name": "shellP",
    "sdkver": 100,
    "url": "hxxps://adoss.spinsok[.]com/plugin/shellP_100.png.png"
  }]
}
```
* **PNG 蓝色通道 LSB/像素隐写提取机制**：
  * 校验图片 MD5 一致后，调用 Android `getPixel` 读取 ARGB 像素值并截取最低有效字节（Blue 通道）组成一维字节数组；前 4 字节以 Little Endian 表示隐藏载荷长度，紧随其后为 Base64 编码的恶意 JAR 包；由 OLLVM 混淆的 `libcoral.so` 通过 `DexClassLoader` 加载并执行 `sdk.fkgh.mvp.SdkEntry.run()`。
* **二级载荷 `shellPlugin` 核心 JSON 配置**：
```json
{
  "hs": {
    "server": "https://oad1.azhituo.com:9190",
    "default": "https://oad1.azhituo.com:9190",
    "dataevent": "https://oad1.azhituo.com:9190",
    "PluginServer": "https://oad1.azhituo.com:9190"
  },
  "ps": {
    "web": "canna",
    "dsp": "hatch"
  },
  "mp": {
    "PMask": "159"
  },
  "rp": {}
}
```
* **反检测、加壳与多态加载机制**：
  * **概率执行与云控 C2**：WhatsApp 修改版加载器未混淆代码但接入 `SecAPK` 保护壳，通过 `0–99` 随机数配合包名阈值（`9` 或 `15`）控制仅在 84%/90% 条件下激活，并利用 Google Firebase Remote Config 充当 C2。
  * **日志擦除与 WebView 反射绕过**：`Web` 插件（含旧版 `nicro` 配置残留）检查 `CheckAbnormal`、调试器与 USB ADB 状态并清空 `Logcat`；面对 Android 禁止高权限进程实例化 `WebView` 的限制，直接通过 Java 反射构造 `WebView` 工厂绕过检查。
  * **架构演化分支**：除模块化 `shellPlugin` 体系外，还存在将 `NProxy` 与 `web` 逻辑合并、取消外部配置并将备份 C2 硬编码在方法中的非模块化变体 `Happy SDK` / `Jar SDK`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [How the Necro Trojan infiltrated Google Play, again | Kaspersky Securelist](https://securelist.com/necro-trojan-is-back-on-google-play/113881)
  * [Necro Trojan attacks 11 million Android devices | Kaspersky](https://www.kaspersky.com/blog/necro-infects-android-users/52201)
