# [事件] Mandrake 间谍软件潜伏 Google Play 文件共享应用 AirFS 两年借会话式安装绕过受限设置并诱导悬浮录屏案

* **攻击类型**：高危权限诱导 · 官方应用商店多阶段潜伏投递 + Native 层解密加载 + `PackageInstaller.Session` 会话式安装绕过 Android 13 受限设置 + 悬浮窗覆盖与屏幕录制窃密
* **活跃时间与地区**：2022-02-27 至 2024-03-15（Google Play 上架潜伏约两年，2024-03 下架，2024-04 发现、2024-07-30 公开披露） · 波及加拿大、德国、意大利、墨西哥、西班牙、秘鲁、英国等多国（主要下载量来自上述 7 国） · 5 款恶意应用累计安装超 32,000 次（总计 32,091 次：AirFS 30,305 次、CryptoPulsing 790 次、Astro Explorer 718 次、Brain Matrix 259 次、Amber 19 次）；截至 2024 年 7 月在 VirusTotal 呈零检出
* **涉事软件与样本**：
  * **恶意家族**：`Mandrake`（`ricinus` 分支，Kaspersky 检测名 `HEUR:Trojan-Spy.AndroidOS.Mandrake.*`）
  * **Google Play 伪装应用与开发者**：
    * `AirFS`（包名 `com.airft.ftrnsfr`，开发者 `it9042`，2022-04-28 发布、2024-03-15 最后更新，MD5 `33fdfbb1acdc226eb177eb42f3d22db4`，下载 30,305 次）
    * `Astro Explorer`（包名 `com.astro.dscvr`，开发者 `shevabad`，2022-05-30 发布、2023-06-06 最后更新，MD5 `31ae39a7abeea3901a681f847199ed88`，下载 718 次）
    * `Amber`（包名 `com.shrp.sght`，开发者 `kodaslda`，2022-02-27 发布、2023-08-19 最后更新，MD5 `b4acfaeada60f41f6925628c824bb35e`，下载 19 次）
    * `CryptoPulsing`（包名 `com.cryptopulsing.browser`，开发者 `shevabad`，2022-11-02 发布、2023-06-06 最后更新，MD5 `e165cda25ef49c02ed94ab524fafa938`，下载 790 次）
    * `Brain Matrix`（包名 `com.brnmth.mtrx`，开发者 `kodaslda`，2022-04-27 发布、2023-06-06 最后更新，下载 259 次）
  * **二/三阶段组件名**：`ricinus_airfs_3.4.0.9.apk`、`ricinus_dropper_core_airfs_3.4.1.9.apk`、`ricinus_amber_3.3.8.2.apk`
  * **C2 基础设施（域名注册地指向俄罗斯）**：IP `45.142.122[.]12`；域名 `ricinus[.]ru`、`ricinus-ca[.]ru`、`ricinus-cb[.]ru`、`ricinus-cc[.]ru`、`ricinus[.]su`、`toxicodendron[.]ru`
  * **报告披露相关 MD5 哈希**：`141f09c5d8a7af85dde2b7bfe2c89477`、`1b579842077e0ec75346685ffd689d6e`、`202b5c0591e1ae09f9021e6aaf5e8a8b`、`31ae39a7abeea3901a681f847199ed88`、`33fdfbb1acdc226eb177eb42f3d22db4`、`3837a06039682ced414a9a7bec7de1ef`、`3c2c9c6ca906ea6c6d993efd0f2dc40e`、`494687795592106574edfcdcef27729e`、`5d77f2f59aade2d1656eb7506bd02cc9`、`79f8be1e5c050446927d4e4facff279c`、`7f1805ec0187ddb54a55eabe3e2396f5`、`8523262a411e4d8db2079ddac8424a98`、`8dcbed733f5abf9bc5a574de71a3ad53`、`95d3e26071506c6695a3760b97c91d75`、`984b336454282e7a0fb62d55edfb890a`、`a18a0457d0d4833add2dc6eac1b0b323`、`b4acfaeada60f41f6925628c824bb35e`、`cb302167c8458e395337771c81d5be62`、`da1108674eb3f77df2fee10d116cc685`、`e165cda25ef49c02ed94ab524fafa938`、`eb595fbcf24f94c329ac0e6ba63fe984`、`f0ae0c43aca3a474098bd5ca403c3fca`
  * **高危权限与敏感机制**：`Draw Overlays`（`SYSTEM_ALERT_WINDOW`）、后台运行豁免（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）、`PackageInstaller.Session` 会话式安装、屏幕录制、WebView 覆盖与自动化点击滑动
  * **关联本地同类机制实样（2026 零无障碍会话投放器）**：家族 `SVLT-Dropper-2026`，伪装应用名 `TikTok18+`（字符串嵌入四类零宽控制符 `U+200B/U+200C/U+200D/U+2060`），包名 `store.pandaac.task9d`（`targetSdk=36`，62 项权限含 `REQUEST_INSTALL_PACKAGES`、`BIND_VPN_SERVICE`、`BIND_JOB_SERVICE`、`DUMP`，零 `BIND_ACCESSIBILITY_SERVICE` 声明），SHA-256 `a1416a250bf7219f95961f484421dda844b5013b5561c4a40591489dcfcdd384`，本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SVLT-Dropper-2026_a1416a250bf7219f.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方商店正常工具外衣潜伏与 Native 层隐蔽加载

* **行为序列与强迫交互**：
  1. 攻击者将包含第一阶段投放器（Dropper）的 `AirFS`（Wi-Fi 文件共享工具）等 5 款应用上架 Google Play，利用正常实用功能与长期未触发高危行为的策略潜伏约两年，累计吸引逾 32,000 次真实用户安装（部分商店评论区曾出现用户反馈应用无法正常工作或怀疑窃取数据）。
  2. 第一阶段将恶意加载逻辑从常规 DEX 迁移至经过 OLLVM 混淆的原生库 `libopencv_dnn.so`，启动时通过 `.init_array` 触发环境检查：检测 Frida 注入线程/管道名与内存库 CRC 校验（每 5 秒检查一次），同时排查 `su`、`SuperUser.apk`、Busybox、Xposed、Magisk、Saurik Substrate、系统分区只读挂载状态、开发者选项/ADB 状态以及 Google 账号与 Google Play 客户端存在性。
  3. 仅在真实常规用户设备中，通过原生导出函数从 `assets/raw` 目录解密加载第二阶段（Loader）DEX 至内存并调用 `dex_load` 启动主服务与 Activity（`com.shrp.sght` 则将 Loader 与 Core 合并为单一二阶段 APK）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（商店上架页以文件共享、浏览器或工具类正常产品描述作为掩护）。

#### 阶段 2：设备画像回传与通知诱导悬浮窗/后台驻留权限

* **行为序列与强迫交互**：
  1. 第二阶段加载原生库 `libopencv_java3.so`，从 `assets/raw/cart.raw` 解密内置客户端证书，通过证书固定（Certificate Pinning）与 C2（优先连接硬编码 IP `45.142.122[.]12`，失败后回退至域名列表）建立加密通信，上报设备型号、网络状态、外部 IP、电池优化状态、悬浮窗权限、ADB 状态及已安装应用列表。
  2. 在启动第二阶段或收到 C2 下发的 `over` / `opt`（`1022`）指令后，应用在状态栏弹出通知，诱导用户授予“显示在其他应用上层（Draw Overlays）”悬浮窗权限与忽略电池优化/后台运行白名单权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 第二阶段启动后立即展示系统通知，诱导用户批准「显示在其他应用上层（Draw Overlays）」权限及后台运行权限。

#### 阶段 3：仿 Google Play 安装通知与会话式安装绕过受限设置

* **行为序列与强迫交互**：
  1. 当 C2 评估受害设备为高价值目标后，下发 `core` 或 `apk`（`1010`）指令下载独立的第三阶段核心（Core）APK 文件（如 `ricinus_dropper_core_airfs_3.4.1.9.apk`）。
  2. 应用向用户发送一条外观高度仿冒 Google Play 系统提示的应用安装通知，诱导受害者点击该通知触发后续安装流程。
  3. 为绕过 Android 13 起针对侧载应用禁止直接申请高危权限的「受限设置（Restricted Settings）」机制，Mandrake 调用 Android `PackageInstaller.Session`（会话式包安装器）完成后续阶段 APK 的投递安装。
  4. 在关联的 2026 年本地同类零无障碍会话投放器实样（`SVLT-Dropper-2026` / `a1416a250bf7`）中，亦可观察到类似诱骗载体：`UpgradeActivity` 伪造 Google Play 的「Update Available」升级界面，以修补严重安全漏洞及性能改进为由诱导用户点击 `Update`，并依托 `PackageInstaller$Session` 释放二阶段载荷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（AirFS / Mandrake）】**
> * 收到 `apk` 指令下载新组件 APK 后，向用户推送外观酷似 Google Play 通知的软件安装通知，诱导点击以启动会话式安装流程。
>
> **【关联本地实样（`a1416a250bf7`）伪造 Google Play 更新页实采文案】**
> * `"Google Play — Update Available"`（Google Play — 有可用更新）
> * `"To use this app, download the latest version."`（要使用此应用，请下载最新版本。）
> * `"We are always making changes and improvements to this app. To make sure you do not miss a thing, just keep your Updates turned on. • Bug fixes and performance improvements. • Critical security vulnerability patch."`（我们会持续改进本应用。为确保不错过任何更新，请保持开启自动更新。• 错误修复与性能提升。• 严重安全漏洞补丁。）

![阶段 3 实景（本机实拍 · 关联同类机制实样 `a1416a250bf7`）：`SVLT-Dropper-2026` 在 `UpgradeActivity` 中伪造 Google Play「Update Available」升级提示页诱导点击 Update 以推进会话式安装](../../../../assets/samples/android/a1416a250bf7_utg_storyboard.png)

#### 阶段 4：隐藏图标、WebView 覆盖钓鱼与全程屏幕录制控机

* **行为序列与强迫交互**：
  1. 第三阶段 Core 激活后，可通过 `hide`（隐藏桌面图标）或 `1027`（切换为默认图标或 Wi-Fi 服务图标）指令在桌面隐藏真实踪迹。
  2. 收到 `start_v` 指令后，应用创建内置自定义 JavaScript 接口的 WebView 覆盖层加载目标 URL，同时建立 WebSocket 通道定时截取页面画面编码为 Base64 回传（开发人员称之为 `vnc_stream`），接收 C2 下发的坐标滑动、缩放、桌面/移动视图切换、JS 开关及 Cookie 导入导出等远程交互指令。
  3. 收到 `start_i` / `start_d` 指令时，WebView 覆盖层将页面录屏保存至本地视频文件，等待受害者在伪造/目标网页输入账号密码后窃取凭证与 Cookie；收到 `start_a` 时可拉取远端自动化脚本在页面上下文中执行点击、滑动等操作；最终通过 `upload_i` / `upload_d` 指令将录屏文件回传 C2。
* **真实诱骗原话 / 界面文案**：原文未披露第三阶段钓鱼网页内的具体文字内容。

---


![阶段 3 实景（本机实拍 · 同行为序列机制参照）：Android 系统「允许安装未知应用（Install unknown apps / Allow from this source）」授权流转参照，展示应用触发安装拦截后引导用户进入系统未知应用设置开关放行并弹出安装确认框的典型交互序列](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

### 真实样本静态逆向与代码对抗特征

* **Native 层加壳混淆与加密算法**：
  * 第一阶段 `libopencv_dnn.so` 经 OLLVM 控制流与符号混淆，并在 `.init_array` 挂载自研/开源 `DetectFrida` 逻辑（计算加载库 CRC 并每 5 秒轮询检查内存篡改及 Frida 管道/线程名）。
  * 第二阶段 `libopencv_java3.so` 混合明文与加密字符串；解密时先异或加密数组前 3 字节获取长度，再以前 2 字节作为自定义 XOR 密钥还原字符串；`assets/raw/cart.raw` 与载荷文件则分 16 字节块以 OpenSSL `AES-CFB128` 解密。
* **自定义序列化与指令操作码（1000–1058）**：
  * C2 报文采用定制类 JSON 链式节点格式（如 `node#1 { uid"..."; request"1000"; data_1"..."; dt...; next#2; }`），通过客户端证书完成 TLS 双向/固定校验，并将本地报文额外 AES 加密存储。
  * 同一数字操作码在请求与响应中含义不同（如请求 `1000` 上报设备信息、`1003` 上报已安装应用列表；响应 `1010` 安装下一阶段 APK、`1022` 请求后台运行权限、`1027` 切换图标为 Wi-Fi 服务图标）。
* **核心指令集（二/三阶段）**：
  * 第二阶段包含 `stat`、`apps`、`accounts`、`core`、`clean`、`over`、`opt`、`hide`、`unload` 等基础侦察与激活指令；第三阶段扩展了 `duid`、`apk`、`start_v`/`stop_v`（交互式 WebView 远程屏幕流）、`start_a`（自动化操作）、`start_i`/`start_d`/`stop_i`（WebView 覆盖录屏）、`upload_i`/`upload_d`（回传录屏）等控机指令。
* **关联本地实样（`a1416a250bf7219f`）静态对抗特征**：
  * `store.pandaac.task9d`（`TikTok18+`，`targetSdk=36`）Manifest 零 `BIND_ACCESSIBILITY_SERVICE` 声明，仅声明 `REQUEST_INSTALL_PACKAGES`、`BIND_VPN_SERVICE`、`BIND_JOB_SERVICE`、`DUMP` 等权限，DEX 命中 `PackageInstaller$Session`、`VpnService.prepare`、`WebView.addJavascriptInterface`，并以模板 URL `hxxps://appassets[.]shelltemplate[.]internal/upgrade-template/index[.]html` 渲染伪装升级界面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New Mandrake Android Spyware Version Discovered on Google Play - Kaspersky Securelist](https://securelist.com/mandrake-apps-return-to-google-play/113147)
  * [New Mandrake Spyware Found in Google Play Store Apps After Two Years](https://thehackernews.com/2024/07/new-mandrake-spyware-found-in-google.html)
* **真实下载样本**：
  * 关联同机制零无障碍会话投放实样（`SVLT-Dropper-2026` / `store.pandaac.task9d`）SHA-256：`a1416a250bf7219f95961f484421dda844b5013b5561c4a40591489dcfcdd384`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SVLT-Dropper-2026_a1416a250bf7219f.apk`（关联仓库样本档案：`wiki/[高危权限诱导] Permission Inducement/samples/[sample] Android_Unattr2026_TikTok18_SDK36_ZeroA11y_50Aliases_a1416a25.md`）
* 样本标识：`Mandrake` / `com.airft.ftrnsfr`（`AirFS`）
* 完整 SHA-256：`31fdbea5531b06d44932bebf215a0282969c0c367827cd19f58df12dbacd8a16`
* 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Mandrake_31fdbea5531b_31fdbea5531b06d44932bebf215a0282969c0c367827cd19f58df12dbacd8a16.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Mandrake_31fdbea5531b06d4.apk`（关联仓库样本档案：`wiki/[高危权限诱导] Permission Inducement/samples/[sample] Mandrake_com.airft.ftrnsfr_31fdbea5.md`）
* 本案未附带独立外部抓取网页链接，分析依据卡巴斯基（Kaspersky）2024 年 7 月关于 Mandrake 重返 Google Play 的公开披露及本地落盘样本实测拆包数据整理。
* 本地样本总库归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Mandrake_31fdbea5531b_31fdbea5531b06d44932bebf215a0282969c0c367827cd19f58df12dbacd8a16.zip`
* 本地样本总库载荷：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Mandrake_31fdbea5531b06d4.apk`
* 本地样本总库归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Mandrake_31fdbea531b_31fdbea5531b06d44932bebf215a0282969c0c367827cd19f58df12dbacd8a16.zip`
* 本地样本总库载荷：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Mandrake_31fdbea531b06d4.apk`
