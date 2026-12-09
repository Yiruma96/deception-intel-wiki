# [APT] Earth Empusa水坑投递ActionSpy伪装热门视频应用Ekran诱导开启无障碍虚拟按钮窃取微信与QQ聊天案

* **攻击类型**：高危权限诱导 · 水坑网站与高仿应用商店下载页投毒、VirtualApp 双开沙箱寄生正版客户端、伪装系统内存垃圾清理服务诱导开启 Android 无障碍服务（AccessibilityService）跨应用窃取即时通讯聊天记录
* **活跃时间与地区**：ActionSpy 签名证书时间显示该家族最早可追溯至 **2017 年 7 月 10 日**（亦发现 2017 年构建的早期样本），iOS 漏洞利用链攻击自 2016 年起活跃；本次专项钓鱼与水坑行动发生于 **2020 年第一季度至 2020 年 4 月下旬**（2020 年 3 月监测到入侵网站注入，2020 年 4 月发现高仿 Ekran 下载钓鱼页，趋势科技于 **2020 年 6 月 11 日**公开披露）。定向针对与维吾尔族相关的目标群体以及西藏、土耳其（新闻网站与政党网站）和中国台湾地区（大学网站与旅行社网站）的 Android 与 iOS 用户。定量指标：高仿 Ekran 视频下载页面显示应用版本 `4.2`、体积 `25.8 MB`、日期 `2020-02-03`、伪造/展示下载量 `192254` 次；报告共披露 **15 个** ActionSpy Android 样本 SHA-256 哈希、**12 个** Earth Empusa 关联域名及 **2 个** C2 URL；ActionSpy 每 **30 秒**向 C2 上报一次设备心跳，支持 **19 个**远控窃密模块。
* **涉事软件与样本**：
  * **归因组织与恶意家族**：**Earth Empusa**（又名 **POISON CARP** / **Evil Eye**）；Android 间谍软件家族 **ActionSpy**（趋势科技检出名 `AndroidOS_ActionSpy.HRX`）。
  * **伪装载体与表面应用名称**：
    * 热门维吾尔语/西藏地区流媒体视频应用 **Ekran**（`com.omn.vvi`，内嵌正版 Ekran APK 并通过 **VirtualApp** 沙箱安装运行以完全复刻外观与观影功能）；其他伪装标签包括 `系统优化`（`com.isyjv.klxblnwc.r`）、`Service Runtime Library`（`com.isyjv.klxblnwc`、`com.ecs.esap`）、`VWechat`（`com.cd.weixin`）、`Recording`（`com.android.dmp.rec`）、`Location`（`com.android.dmp.l`）、`Camera`（`com.android.dmp.cm`）及 `Core`（`com.android.dmp.c`）。
  * **高危权限与窃取范围**：Android **无障碍服务（AccessibilityService）**（诱导开启时对外宣称为“内存垃圾清理服务”）、定位、通讯录、通话记录、短信、Wi-Fi 控制与扫描、SD 卡指定类型文件（`.txt`、`.jpg`、`.mp4`、`.doc`、`.xls` 等）、环境录音、静默拍照、截屏、微信目录结构及收发文件、跨应用实时解析 **微信（WeChat）、QQ、WhatsApp、Viber** 聊天记录。
  * **关联域名与 C2 URL**：
    * 攻击基础设施域名：`gotossl.ml`、`goforssl.top`、`geo2ipapi.org`、`appbuliki.com`、`umutyole.com`、`t.freenunn.com`、`start.apiforssl.com`、`bloomberg.com.cm`、`static.apiforssl.com`、`cdn.doublesclick.me`、`static.doublesclick.info`、`status.search-sslkey-flush.com`。
    * ActionSpy C2 地址：`http://114.215.41.93/`、`http://static.doubles.click:8082/`。
  * **全部样本哈希（SHA-256，均检出为 `AndroidOS_ActionSpy.HRX`）**：
    * `56a2562426e504f42ad9aa2bd53445d8e299935c817805b0d9b9431521769271`（`com.omn.vvi` / `Ekran`）
    * `b6e2fdbf022cd009585f62a3de71464014edd58125eb7bc15c2c670d6d5d3590`（`com.isyjv.klxblnwc.r` / `系统优化`）
    * `de6065c63f05f8cddaec2f43a3789cca7d8e16221bd04bf3ce8092809b146ebe`（`com.isyjv.klxblnwc.r` / `系统优化`）
    * `2117e2252fe268136a2833202d746d67bf592de819cc1600ac8d9f2738d8d4d6`（`com.isyjv.klxblnwc` / `Service Runtime Library`）
    * `588b62a2e0bffa8935cd08ae46255a972b0af4966483967a3046a5df59d38406`（`com.isyjv.klxblnwc` / `Service Runtime Library`）
    * `d6478b4b7f0ea38947d894b1a87baf4bed7a1ece934fff9dfc233610de232814`（`com.isyjv.klxblnwc` / `Service Runtime Library`）
    * `8d0a123e0fe91637fb41d9d9650a4b9c75b6ce77a2b51ac36f05a337da7afd80`（`com.ecs.esap` / `Service Runtime Library`）
    * `9bc16f635fde4ff0b6b02b445a706d885779611b7813c5607ab88fdff43fcc2f`（`com.cd.weixin` / `VWechat`）
    * `334dbd15289aaeaf3763f1702003de52ff709515246902f51ee87a41467a8e55`（`com.android.dmp.rec` / `Recording`）
    * `50c10ab93910a6e617c85a03f8c38a10a7c363e2d37b745964e696da8f98a93d`（`com.android.dmp.rec` / `Recording`）
    * `6575eeda2a8f76170fb6034944eeda5c88dac8009edccc880124fa729dd3c1fd`（`com.android.dmp.l` / `Location`）
    * `eff30f6cc2d5d04ce4aef0c50f1fb375fb817a803bf3e8e08c847f04658185ba`（`com.android.dmp.l` / `Location`）
    * `a0a48d7e0762ab24b2ec3ec488b011db866992db5392926fe43dd3d1c398e30d`（`com.android.dmp.cm` / `Camera`）
    * `088769a80b39d0da26c676a5a52eaccdb805dc67cba85e562785c375c642b501`（`com.android.dmp.c` / `Core`）
    * `87306b59aaaba0ea92ea6a05feb9366eeb625e8da08ed3ef6c86a5cf394fada5`（`com.android.dmp.c` / `Core`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒新闻站与水坑站点侦察定向

* **行为序列与强迫交互**：
  1. 2020 年 3 月起，Earth Empusa 在其控制的域名（如 `umutyole.com`）上架设从“世界维吾尔代表大会（World Uyghur Congress）”网站完整克隆的新闻页面（如 `umutyole.com/uyghurcongress/news20200318.html?id=31`），同时持续在维吾尔语、土耳其及中国台湾地区（大学与旅行社）的合法水坑网站中注入恶意脚本，通过社会工程学诱饵引导目标访客点击访问。
  2. 被克隆的新闻页及第三方应用商店仿冒下载页均注入了 **ScanBox** 侦察框架与 **BeEF（Browser Exploitation Framework）** 跨站脚本框架（部署于 Earth Empusa 自有域名上）。攻击者借此实时记录访客键盘输入并采集操作系统、浏览器及插件指纹，一旦识别到目标 iOS 设备（检查 HTTP 请求 `User-Agent`，例如针对 iOS `12.3`、`12.3.1`、`12.3.2`）则自动重定向至漏洞利用链框架投放 iOS 载荷；若为 Android 访客则诱导进入下载流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段对目标发送的社工引流私信原话；仿冒新闻站点直接沿用被克隆新闻网站的真实新闻正文与多语言导航菜单。

![阶段 1 实景（报告原图）：Earth Empusa 完整攻击链路示意图，涵盖 ScanBox/BeEF 侦察、水坑漏洞利用（iOS）与高仿下载页投毒（Android）及 C2 回传](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-1b3d6d7d41_00519062.png)

![阶段 1 实景（报告原图）：部署于 umutyole.com 的高仿“世界维吾尔代表大会”新闻钓鱼页，页面内暗藏加载 BeEF 攻击框架的恶意脚本](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-1b3d6d7d41_e0dd4cd3.png)

#### 阶段 2：高仿视频应用商店落地页诱导侧载安装

* **行为序列与强迫交互**：
  1. 2020 年 4 月下旬，攻击者复制某第三方 Web 应用商店的页面模板，搭建高仿热门维吾尔语/西藏地区视频应用 **Ekran**（`ئېكران قىسقا فىلىملىرى` / Ekran 短视频）的下载页面，并在页面中同时嵌入 ScanBox 与 BeEF 注入脚本。
  2. 页面展示正版应用图标、截图、版本 `4.2`、体积 `25.8 MB`、日期 `2020-02-03` 及高达 `192254` 次的下载量，并将绿色下载按钮与二维码均篡改为指向含 ActionSpy 木马的压缩安装包，诱导 Android 访客扫码或点击直接下载安装。
* **真实诱骗原话 / 界面文案**：

> **【高仿应用商店下载页（维吾尔语界面元素）】**
> * `"ئېكران قىسقا فىلىملىرى"`（页面标题：Ekran 短视频；显示版本 `4.2`、大小 `25.8 MB`、日期 `2020-02-03`、下载次数 `192254`）

![阶段 2 实景（报告原图）：伪装为第三方应用商店的 Ekran 视频应用高仿下载落地页，含二维码、绿色下载按钮及篡改后的 APK 下载入口](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-1b3d6d7d41_8a3223f8.png)

#### 阶段 3：VirtualApp 沙箱正常观影麻痹与“内存清理”无障碍诱权

* **行为序列与强迫交互**：
  1. 受害者安装并首次启动木马化的 Ekran 应用时，ActionSpy 先加载集成在其内部的 **VirtualApp** 应用级虚拟化沙箱引擎，随后将内嵌在 `assets` 目录中的**正版 Ekran APK** 静默安装并运行在虚拟沙箱环境中。受害者可正常浏览和播放视频内容，其图标、界面与全部功能与正版完全一致，借此彻底打消疑虑。
  2. 在无 Root 权限的 Android 系统中，第三方应用无法直接跨目录读取微信等应用私有聊天库文件。为此，ActionSpy 采取间接绕过策略：在界面中弹出权限引导提示，**谎称自己是“内存垃圾清理服务（memory garbage cleaning service）”**，诱导受害者手动前往系统设置开启其 **Accessibility（无障碍）服务**。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（无障碍权限诱导借口）】**
> * ActionSpy 在提示用户开启 Android 无障碍服务（Accessibility service）时，对外宣称该服务是一项“内存垃圾清理服务（a memory garbage cleaning service）”。

#### 阶段 4：事件驱动跨应用聊天抓取与多模块远控窃密

* **行为序列与强迫交互**：
  1. 一旦受害者开启无障碍服务，ActionSpy 立即在后台持续监听系统无障碍事件，重点捕获 `VIEW_SCROLLED`（视图滚动）与 `WINDOW_CONTENT_CHANGED`（窗口内容变更）两类事件。
  2. 每当事件来源属于 **微信（WeChat）、QQ、WhatsApp 或 Viber** 四款即时通讯应用时，恶意代码立即遍历解析当前界面的视图控件树，提取对话双方昵称、聊天内容及聊天时间戳，格式化后写入本地 SQLite 数据库留存。
  3. 同时，ActionSpy 每 **30 秒**向 C2 服务器（`http://114.215.41.93/` 或 `http://static.doubles.click:8082/`）发送包含 IMEI、手机号、设备厂商、电量等基础信息的心跳包，接收并执行 C2 下发的 **19 类指令模块**（包括接收 `wxrecord` 指令将 SQLite 中的微信/QQ/WhatsApp/Viber 聊天记录转换为 JSON 外传，以及通过 `wechat`、`wxfile`、`voice`、`camera`、`screen`、`location`、`sms`、`dir`、`file` 等模块全面窃取文件与环境隐私）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **VirtualApp 双开寄生与 Bangcle 加固**：ActionSpy 将正版 `Ekran` APK 直接打包在自身 `assets` 目录中，首次启动待 VirtualApp 初始化完成后在虚拟沙箱内安装拉起正版应用，实现“前台零差异观影、后台全权限驻留”；外层使用 **Bangcle（梆梆加固）** 保护以对抗静态反编译与特征查杀。
* **本地 Native 密钥与双层加密通信**：包括 C2 地址在内的 ActionSpy 核心配置均经过 **DES** 加密，且 DES 解密密钥在原生代码（Native Code / SO）中动态生成以阻碍静态分析；所有与 C2 之间的 HTTP 通信流量均经 **RSA** 算法加密传输，每 30 秒心跳轮询一次指令。
* **无障碍事件过滤与 SQLite 落盘解析逻辑**：无障碍服务回调函数过滤 `AccessibilityEvent` 类型为 `VIEW_SCROLLED` 或 `WINDOW_CONTENT_CHANGED`，匹配微信、QQ、WhatsApp、Viber 包名后解析当前 Activity 控件文本（昵称、正文、时间）并存入本地 SQLite；收到 C2 下发的 `wxrecord` 命令后将数据库记录转为 JSON 批量回传。
* **19 个远控指令模块清单**：`location`（经纬度）、`geo`（省市区街道）、`contacts`（通讯录）、`calling`（通话记录）、`sms`（短信）、`nettrace`（浏览器书签）、`software`（已安装应用）、`process`（运行进程）、`wifi connect` / `wifi disconnect` / `wifi list`（Wi-Fi 控制与热点扫描）、`dir`（采集 SD 卡 `.txt`/`.jpg`/`.mp4`/`.doc`/`.xls` 等文件列表）、`file`（上传指定文件）、`voice`（环境录音）、`camera`（静默拍照）、`screen`（截屏）、`wechat`（微信目录结构）、`wxfile`（微信收发文件）、`wxrecord`（导出微信/QQ/WhatsApp/Viber 聊天库）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Phishing Attacks from Earth Empusa Reveal ActionSpy Android Spyware](https://www.trendmicro.com/en/research/20/f/new-android-spyware-actionspy-revealed-via-phishing-attacks-from-earth-empusa.html)
