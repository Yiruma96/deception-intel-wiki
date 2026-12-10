# [APT] LianSpy 伪装支付宝与系统服务滥用Yandex Disk截屏窃密Android间谍软件

* **攻击类型**：定向移动间谍软件（Targeted Android Spyware）· 高危权限诱导（悬浮窗、通知监听与屏幕录制权限滥用）· 云盘与剪贴板隐蔽信道（Yandex Disk + Pastebin C2）· 系统隐私指示器绕过
* **活跃时间与地区**：2021 年 7 月起持续活跃至 2024 年 8 月公开披露（卡巴斯基于 2024 年 3 月发现） · 俄罗斯 Android 智能手机用户 · 原文披露为面向特定个体用户的定向窃密行动，未披露具体感染人数与经济损失金额（卡巴斯基安全网络 KSN 遥测证实存在俄罗斯受害者；报告共披露 32 个关联 APK 样本哈希与 30 个 Pastebin 凭据源链接）
* **涉事软件与样本**：
  * **恶意家族**：LianSpy
  * **伪装应用**：伪装为支付宝（Alipay）应用或 Android 系统服务（System Service）
  * **高危权限与系统能力**：屏幕悬浮窗（Screen Overlay）、通知监听（`NotificationListenerService`）、后台运行活动、读取通讯录、读取通话记录、屏幕录制（MediaProjection API）；若以系统应用运行或获取修改版 Root 权限（搜寻名为 `mu` 的改名 `su` 二进制），则自动获取所需权限并调用 `screencap` 与修改安全设置
  * **C2 与凭据基础设施**：无自建私有 C2 服务器，滥用合法俄语云盘 **Yandex Disk**（硬编码 Yandex ID 与 OAuth 令牌，按受害者建独立目录，轮询匹配 `^frame_.+\.png$` 的配置文件）及 30 个 **Pastebin** 凭据更新链接（`hxxps://pastebin[.]com:443/raw/X4CuaV5L`、`0t2c1Djz`、`8YXyQtp9`、`hm78BGe9`、`R509SydV`、`dXXcZDF7`、`81GhQUjK`、`2PmX7Bgd`、`zsY6tZLb`、`rzMhGiFp`、`85DMiWdE`、`nSZaB3hw`、`Wppem8U5`、`KRqNqNrT`、`47uLyg6q`、`tUQFWtVY`、`AgBMX16r`、`wSzsbXpg`、`e0SqYu41`、`ZBFe2b4z`、`cbLWwCbR`、`fxqART5r`、`hiAYisG8`、`459bbu4H`、`7kxADNLm`、`417svXuD`、`w4j6jNBV`、`9eQJ8uUd`、`zy8BKYyg`、`uc5Ft4z6`）
  * **样本 MD5 哈希（共 32 个）**：`084206ec8e6e5684a5acdcbd264d1a41`、`09088db5640381951e1b4449e930ff11`、`15222c61978f9133aa34b5972ce84e7e`、`1ccf5b723c38e30107d55040f10ce32a`、`22b013cfb95df6b4ba0d2d40dc4bddf4`、`23b9e5d4ab90506c6e9a42fa47164b84`、`36bc97ce040ada7142e4add4eb8cd3dd`、`38149658e5aba1942a6147b387f79d3f`、`3a4f780820043a8f855979d2c59f36f2`、`4c3e81bb8e972eef3c9511782f47bdea`、`5b16eb23a2f5a41063f3f09bc4ca47dd`、`69581e8113eaed791c2b90f13be0981a`、`707a593863d5ba9b2d87f0c8a6083f70`、`7de18a7dac0725d74c215330b8febd4e`、`842d600d5e5adb6ca425387f1616d6c4`、`86ea1be200219aca0dc985113747d5ea`、`86f7c39313500abfb12771e0a4f6d47a`、`8f47283f19514178ceb39e592324695a`、`966824d8c24f6f9d0f63b8db41f723b6`、`99d980a71a58c8ad631d0b229602bbe2`、`9f22d6bffda3e6def82bf08d0a03b880`、`a7142ad1b70581c8b232dc6cf934bda4`、`c449003de06ba5f092ee9a74a3c67e26`、`d46c5d134a4f9d3cd77b076eb8af28b3`、`d9e9655013d79c692269aeadcef35e68`、`da97092289b2a692789f7e322d7d5112`、`ec74283d40fd69c8efea8570aadd56dc`、`f13419565896c00f5e632346e5782be4`、`f37213a7ef3dc51683eec6c9a89e45af`、`f78eaca29e7e5b035dbcbabac29eb18d`、`fa3fecca077f0797e9223676d8a48391`、`fbc2c4226744c363e62fcfeaec1a47f1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装合法应用植入与初始落盘

* **行为序列与强迫交互**：
  1. 攻击者将 LianSpy 样本伪装成「支付宝（Alipay）」应用或 Android 系统服务（System Service），以混入受害者设备上的合法应用列表。
  2. 根据样本依赖改名 `su` 二进制（`mu`）获取超级用户权限的特征，卡巴斯基判断该木马极可能是攻击者在前期通过未知漏洞利用或直接物理接触目标手机后作为二阶段载荷植入设备。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意样本在应用名称与外观伪装上冒充「Alipay」应用或 Android 系统服务，原文未披露具体植入环节的社工对话或安装页面逐字文案。

#### 阶段 2：端内权限申请与反调试初始化

* **行为序列与强迫交互**：
  1. 应用启动后首先检查自身是否作为系统应用（system app）运行：若是系统应用则自动拥有所需权限；否则主动向用户端侧界面请求屏幕悬浮窗（screen overlay）、通知权限（notifications）、后台活动（background activity）、通讯录（contacts）和通话记录（call logs）等高危权限。
  2. 完成授权后，恶意程序立即检测当前是否处于调试环境。
  3. 若未发现调试器痕迹，LianSpy 将预置默认配置以键值对（整型键名）形式写入本地 `SharedPreferences` 以实现重启持久化，并在配置中保存攻击者的 Yandex ID 与 Yandex Disk OAuth 令牌。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 当未以系统应用权限运行时，应用在启动后会向用户请求屏幕悬浮窗、通知、后台运行、通讯录与通话记录等授权，原文未披露该权限申请时附带的自定义说明弹窗原文。

#### 阶段 3：隐藏图标、持久化驻留与系统隐私提醒绕过

* **行为序列与强迫交互**：
  1. 激活后，LianSpy 立即隐藏自身桌面图标，并注册内置广播接收器（`BroadcastReceiver`）监听系统事件 Intent，从而在后台触发录屏、Root 截屏、数据回传与配置更新。
  2. **绕过 Android 12+ 隐私状态栏指示器**：针对 Android 12 引入的屏幕录制/敏感权限状态栏绿点提醒，LianSpy 向 Android 安全设置参数 `icon_blacklist` 追加 `cast` 值，阻止屏幕投射/录制图标在状态栏显示。
  3. **抑制后台运行系统通知**：利用已获取的 `NotificationListenerService` 能力拦截并清除状态栏中暴露后台服务的系统通知（过滤关键词涵盖英文 `"running in the background"`、`"using battery"` 与俄语 `"в фоновом режиме"`、`"использует батарею"`、`"используют батарею"`）。
  4. **隐蔽提权截屏**：在默认 `su` 目录搜寻改名二进制 `mu` 获取 Root 权限，以绕过设备上的 Root 检测，并调用调试命令 `screencap` 实现无系统截屏痕迹的隐蔽抓图。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Yandex Disk 云盘 C2 控管与定向截屏窃密外传

* **行为序列与强迫交互**：
  1. **动态配置与凭据更新**：每 30 秒轮询一次攻击者 Yandex Disk 账号中文件名匹配正则 `^frame_.+\.png$` 的文件；若发现匹配文件则下载至应用内部数据目录，用硬编码 AES 密钥解密文件末尾附加的 overlay 数据并解析指令子串（如 `*con+`/`*clg+`/`*nrs+`/`*swl`/`*sci`/`*sbi` 等）以动态调整窃密策略。同时支持从硬编码的 Pastebin 原始文本 URL 拉取更新后的加密 Yandex Disk 凭据。
  2. **定向监听即时通讯与浏览器**：依据 `SharedPreferences` 键 `400` 中的包名子串列表（涵盖 `whatsapp`、`viber`、`skype`、`chrome`、`vkontakte`、`telegram`、`android.gm`、`gallery`、`thoughtcrime.securesms`、`facebook`、`tencent.mm`、`snapchat`、`icq`、`tencent.mobileqq`、`imoim`、`mailapp`、`instagram`、`kakao.talk`、`discord`、`internet`、`browser`、`dolphin`、`firefox`、`opera`、`safari`、`uc browser`、`maxthon`、`baidu`、`yandex`），在目标运行上述应用时按默认 5000 ms（5 秒）间隔通过 MediaProjection API 录制屏幕或通过 `screencap` 静默截屏。
  3. **混合加密与定时外传**：将采集到的设备信息、已安装应用列表、通讯录、通话记录、用户文件及截屏/录屏写入 SQLite 数据表 `Con001`（记录类型及 SHA-256 哈希）；每条数据使用安全伪随机数生成器（PRNG）生成一次性 AES 密钥加密，再用内置硬编码 RSA 公钥加密该 AES 密钥（即使分析人员从 APK 中提取出 Yandex Disk 凭据也无法识别或解密受害者数据）。随后按默认 1,200,000 ms（20 分钟）间隔将加密数据上传至 Yandex Disk 上对应受害者的独立文件夹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`SharedPreferences` 持久化配置键表**（部分核心字段及默认值）：
  * `100`：是否首次启动（`false`）；`110`：允许 Wi-Fi 下运行（`true`）；`111`：允许移动网络下运行（`true`）
  * `113`：攻击者 Yandex ID；`115`：攻击者 Yandex Disk OAuth 令牌
  * `121`：收集已安装应用列表（`true`）；`123`：收集通话记录（`true`）；`124`：收集通讯录（`true`）
  * `128`：以 Root 身份调用 `screencap` 二进制截屏（`false`）；`136`：通过 MediaProjection API 捕获屏幕（`true`）
  * `302`：截屏时间间隔（`5000` ms）；`308`：数据外传任务间隔（`1200000` ms）；`400`：目标监控应用包名子串列表；`420`：未使用；`450`：User ID
* **Yandex Disk C2 配置更新指令集**（`^frame_.+\.png$` 尾部 AES 加密载荷解出）：
  * `*con+` / `*con-`（启/停通讯录采集）、`*clg+` / `*clg-`（启/停通话记录采集）、`*app+` / `*app-`（启/停已安装应用列表采集）
  * `*rsr+` / `*rsr-`（调度/停止计划截屏）、`*nrs+` / `*nrs-`（启/停屏幕录制）、`*swl`（紧跟指令后下发新的目标录屏应用列表）
  * `*wif+` / `*wif-`（允许/禁止仅 Wi-Fi 运行）、`*mob+` / `*mob-`（允许/禁止仅移动网络运行）、`*sci`（设置截屏间隔 ms）、`*sbi`（设置外传任务间隔 ms）
* **隐私机制对抗与加密存储**：
  * **状态栏图标黑名单篡改**：修改 Android 安全设置 `icon_blacklist`，追加 `cast` 隐藏系统投屏/录屏隐私图标。
  * **通知监听关键字过滤**：借助 `NotificationListenerService` 匹配并消除包含 `running in the background`、`using battery`、`в фоновом режиме`、`использует батарею`、`используют батарею` 的系统通知。
  * **隐蔽 Root 调用**：查找默认 `su` 目录下的改名二进制 `mu`，规避常规 Root 检测；使用 `screencap` 实现无痕截屏。
  * **本地数据库与双层加密**：数据表 `Con001` 存储记录类型与 SHA-256 哈希，采用 PRNG 生成 AES 密钥 + 硬编码 RSA 公钥封装 AES 密钥的混合加密方案。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [LianSpy: Android spyware leveraging Yandex Disk as C2 - Securelist](https://securelist.com/lianspy-android-spyware/113253)
* [Kaspersky Official Blog: New LianSpy spyware targets Android smartphones](https://www.kaspersky.com/blog/new-spy-for-android-smartphones-lianspy/51923)
