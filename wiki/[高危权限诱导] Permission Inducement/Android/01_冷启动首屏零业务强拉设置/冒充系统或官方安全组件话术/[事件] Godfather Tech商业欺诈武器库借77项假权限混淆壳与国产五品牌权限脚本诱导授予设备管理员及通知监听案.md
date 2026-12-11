# [事件] Godfather Tech商业欺诈武器库借77项假权限混淆壳与国产五品牌权限脚本诱导授予设备管理员及通知监听案

* **攻击类型**：高危权限诱导（77 项随机假权限混淆释放器、ZIP 伪加密标志位隐藏载荷、华为/三星/小米/OPPO/vivo 分品牌权限引导脚本、设备管理员与通知监听诱导、覆盖层与假支付 PIN 盘及远控接管）
* **活跃时间与地区**：2025 年 7 月起代码演进（Telegram 频道收集窗口为 2025 年 9 月 3 日至 2026 年 11 月 9 日，CloudSEK 于 2026 年 11 月 26 日披露） · 覆盖 **全球 56 个国家与地区**（目录配置仿冒 **182 家银行** 及 **38 家加密货币交易所、钱包与支付平台**，仅反映既定攻击目标清单而非相关机构遭入侵）；Galaxy V6 站点提供中文、英文、日文、法文、阿拉伯文、韩文 6 种命名语言包及「全球版（global）」构建
* **涉事软件与样本**：
  * **恶意商业卖家与同源六品牌**：Telegram 中文卖家 `教父科技（Godfather Tech）`（频道 2026 年 10 月末 998 订阅、11 月增至 1,037 订阅，导出 1,443 条消息；关联 TON 钱包余额由 0.50 GRAM 增至 3.79 GRAM / 约 4.49 美元；注意与早年同名 Android 银行木马 `Godfather` 并非同一体系）。同源共享 `飞鹰（Flying Eagle）` 代码库的六大品牌：`飞鹰（Flying Eagle）`、`章鱼出海（Octopus Goes Overseas）`、`星河（Galaxy）V6`、`Fisher`、`PandaV7`、`雄鹰2.0（Mighty Eagle 2.0）`（暴露文件夹中另有竞争面板 `中国龙C2` 与克隆项目 `墨影v2 / REF Device Suite`）
  * **伪装应用与 8 类 APK 载荷家族**（镜像目录共含 149,000+ 文件、11,856 个 Android RAT 相关文件及 33 个 APK，去重后分 8 组）：
    * `source.apk`（V6 完整载荷模板，包名 `com.node.quick.pure` v2.0.7，自签名 `CN=Test, O=Dev, C=CN`）：SHA-256 `f55c4621bf09b497b71beb55da8fa16ed1a7c8b5f60b2274f9289f4de4166ffe`
    * `kiss_template.apk`（轻量模板，包名 `com.tool.move.good` v5.8.7，自签名）：SHA-256 `749a7ad0e6135b08ec594a1b909563e850b443bf6a20c3f890b6296bbb77b7ca`
    * `ghost_template.apk`（Flutter 释放器外壳，包名 `com.ninja.magic.safe` v557.949.821，公开调试密钥 `android@android.com`）：SHA-256 `b5c1612bb553597105ad39c2bdb8f29daf94563c54889731cd0b6ee2aff05a13`
    * `migrator_full.apk`（木马化正版 `PicsArt`，包名 `com.acjvxogy.dfmtdk` v1.6.1，自签名 `CN=App, O=Company, C=CN`）：SHA-256 `fd813ab6570c596784b460e8d4006041b0480df29aef6b331c75d47f73d6b4d2`（关联 `migrator.apk`：`136752b4546400eae540bb594173fe1b71938cc607f5ec5e454c510512b7617b`）
    * `パルス.apk`（"Pulse" 第二类释放器，包名 `net.mobile.gateway.sn55` v3.9.85，公开调试密钥，总体积 59 MB 含 56.6 MB 高熵加密资产 `assets/nx0M`）
    * `apkstub base.apk`（面板存根，包名 `com.icontrol.protector` v3.31.165）及 `apkstub.zip`（SHA-256 `93015d97897b2eb2be35c5b9c787515a0531aacaf4f2da3987272dbcdfe689b3`）、`apkstubg.zip`（全球存根模板，SHA-256 `ac07c0ad02590d74f101072fe7d2ab6625ebade71b15b8fc882978c13f1c04c2`）
    * `com.se.lfi.p00–p11`（配置壳系列，共享 397 字节 DEX 与 `assets/config.json`）：`p01` SHA-256 `6395097d1684d2e738b7356c7c8f444faccf2252643dc1037525c13897c49a3c`；`p11` SHA-256 `4a41cbd3afee7bf08f3538f606f454035f04424a1f6174a26bcc47daf75416f`
    * `labagent`（Ink Shadow v2 克隆项目代理，包名 `com.ref.labagent` v1.0，未签名构建产物）；另有测试机中伪装应用名 `"SysService"`
  * **辅助工具与加密壳哈希**：`EaodEnvCheck.exe`（143,872 字节 x64 安装辅助程序，含疑似私自收集上传买家文件字符串，`1f77ddbbd4ebcb4903661e5b35027efa6e15bccfdf33ddaf8f1279b213c53b12`）；`dpt-shell.zip`（加壳器，`d897e6d47118827018056034070c142cf6861edcf8209627ddf7d551009d10ef`）；`eagle.js`（雄鹰远控面板前端，`b5dd0095e1dd5cf2f770139d9057b037b20c0c56a53c6a0966735243682811df`）
  * **C2 与诱饵基础设施**：工作区镜像服务器 `14.128.50.149`、`14.128.50.253`；面板与 C2 域名 `ts5025[.]cc`（`wss://ts5025[.]cc/ws/session`）、`s95[.]cn`、`mc.333[.]autos`、`xfxf.liconsinc[.]top`、`admins.xiongmaodaxia[.]top`、`beta666888[.]cc`；诱饵与下载域名 `esou[.]bond`（编号子域 `1–102`）、`alidown3[.]com`、`zj410wtg7.apkdown1[.]lol`、`*.blf[.]cc`、`www.yaxin000[.]com`（YAXING 赌博站点）；（敌对/竞争面板非教父科技归属：`中国龙C2` `a2.xlopz[.]cn` / `103.43.11.143`，面板页哈希 `2fe250590004f6130ff551c8a3b89d1dfad7c4fc8383a73c6e135f8d3833c643`）
  * **高危权限**：`BIND_DEVICE_ADMIN`、无障碍服务 `AccessibilityService`、通知监听 `NotificationListenerService`、`MEDIA_PROJECTION`、`READ/RECEIVE_SMS`、`RECORD_AUDIO`、`CAMERA`、`SYSTEM_ALERT_WINDOW`、`DISABLE_KEYGUARD`、`WRITE_SECURE_SETTINGS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`RECEIVE_BOOT_COMPLETED`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（102 套多主题诱饵模板引导断网忽略警告下载）

* **行为序列与强迫交互**：
  1. 购买套件的威胁行为者利用生成器定制应用名称、图标、包名与回连服务器，并从打包的 **102 套仿冒下载页模板**（复制自 `esou[.]bond` 的 `1–102` 号子域名）中选择分发页面，经由 `alidown3[.]com`、`zj410wtg7.apkdown1[.]lol` 或 `*.blf[.]cc` 投递恶意 APK。
  2. 诱饵页面涵盖成人、交友、流媒体与赌博题材（以及 YAXING 赌博站前端），同时仿冒 `Chrome`、`Google Play`、`UnionPay（银联）`、`TradingView` 等主流软件名称与图标。
  3. 页面横幅不仅提供下载链接，还主动教授受害者对抗手机安全防护：要求访客忽略系统安全警告，并**断开网络连接（开启飞行模式）**完成安装，以规避云端查杀与联网核验。
* **真实诱骗原话 / 界面文案**：

> **【下载模板横幅引导话术（CloudSEK Figure 1 原文转述）】**
> * 模板打包内置的引导横幅明确告诉用户忽略系统弹出的安全警告，并在安装过程中断开设备网络连接（飞行模式下安装）。

#### 阶段 2：伪装壳投递与反审查侧载（77 项随机假权限、伪加密 ZIP 与正版应用重打包）

* **行为序列与强迫交互**：
  1. 受害者通过三条混淆路径之一完成初始 APK 安装与二阶段载荷加载：
     * **路径 A（77 项假权限 Flutter 混淆壳 `ghost_template.apk`）**：应用清单（Manifest）中填充 **77 条随机命名权限**（例如大量类似 `CAMERA_HANDLER_QBLUAS` 的伪造自定义权限），将真实核心权限 `REQUEST_INSTALL_PACKAGES` 掩埋其中以迟滞人工审查，启动后动态拉取第二阶段恶意载荷。
     * **路径 B（低权限伪加密 DEX 投放器 `パルス.apk` / Pulse）**：总体积 59 MB 中包含单一 56.6 MB 最大信息熵（8.0 bits/byte）的加密资产 `assets/nx0M`，仅申请 `QUERY_ALL_PACKAGES` 与 `REQUEST_INSTALL_PACKAGES` 等 6 项权限且故意将 `targetSdkVersion` 设为老旧的 `28` 以伪装无害；资源路径使用不可读的组合字符混淆，且 DEX 条目携带**虚假 ZIP 加密标志位**（常规解压工具拒绝对其解包，而 Android 系统仍可正常安装）。
     * **路径 C（重打包合法应用 `migrator_full.apk`）**：将 RAT 覆盖层、短信与录屏代码直接嫁接进正版 `PicsArt` 应用中，共 4 个 DEX、23 项权限，诱导用户像使用正常工具一样侧载运行。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段具体界面诱骗话术（以降低安装期权限告警感知及伪装正版软件 `PicsArt`、`SysService` 等形式为主）。

#### 阶段 3：端内分品牌强迫引导（国产五品牌 + 三星权限脚本与连环高危授权）

* **行为序列与强迫交互**：
  1. 应用安装后立即请求生存保活权限：`com.se.lfi` 系列配置壳通过读取 `assets/config.json`（仅 397 字节固定 DEX 配合买家勾选参数，无需重编代码），按本机 ROM 品牌调用内置的**华为（Huawei）、三星（Samsung）、小米（Xiaomi）、OPPO、vivo** 专属分步权限诱导脚本（整体持久化能力亦覆盖荣耀与传音 Transsion 旗下 Tecno、Infinix、itel）。
  2. 在 PandaV7 动态实测中，载荷资源内置高清分步图文向导，第一步即引导受害者进入系统「电池使用情况（battery usage）」，手动放开电池优化限制并开启**后台运行（background activity）**与**自启动（auto-launch）**开关，确保进程被强杀后能自动重启。
  3. 随后的交互链连续诱导并联动激活以下高危系统特权：**无障碍服务（AccessibilityService）**、**通知读取权（NotificationListenerService）**、**设备管理员绑定（`BIND_DEVICE_ADMIN`）**、**短信读写（`READ/RECEIVE_SMS`）**、**禁用锁屏保护（`DISABLE_KEYGUARD`）**、**修改安全设置（`WRITE_SECURE_SETTINGS`）** 及 **`MediaProjection` 屏幕录制投影**；同步隐藏桌面应用图标并开启基于 `libkeepalive_engine` 的防卸载常驻。
* **真实诱骗原话 / 界面文案**：

> **【载荷内置分品牌保活图文向导话术（CloudSEK Figure 7 原文转述）】**
> * 载荷资源内置的分步引导图片指示受害者打开手机应用电池设置（battery usage），并手动开启后台活动（background activity）与自启动（auto-launch）权限，以防止应用运行中断。

#### 阶段 4：枚举应用、182 家银行/38 家加密平台覆盖层与 14 家支付商假 PIN 盘

* **行为序列与强迫交互**：
  1. 受控手机在数秒内向操作员控制台（如 Ink Shadow v2 或 PandaV7 面板）上线注册，面板卡片实时显示设备型号（如 Android 13 测试机上的 `"SysService"`）、网络制式（如 `5G`）、电量（如 `96%`）、锁屏类型、无障碍授权状态与注入次数。
  2. RAT 利用 `QUERY_ALL_PACKAGES` 将本机已装应用清单回传面板，与工具库预设的 **56 国 182 家银行** 及 **38 家加密货币交易所/钱包/支付应用** 目录进行精准比对（目录同时预设对应钱包所需的助记词单词数量、验证码位数等细节以提升拟真度）。
  3. 当受害者打开任一匹配目标 App（或操作员从后台即时推送指令）时，RAT 无需篡改原银行 App，直接在真实页面顶层绘制高仿登录页、加密货币钱包「验证」助记词页面或 OTP 弹窗；涉及付款环节时，弹出仿冒 **14 家主流支付服务商**（含中国内地银行与支付服务、印度 PhonePe 与 Google Pay 及多家葡萄牙品牌）的**假支付 PIN 键盘**。
  4. 受害者输入的账密、卡号、支付 PIN 码、验证码与钱包助记词全部被直接转发至攻击面板；与此同时，RAT 同步通过短信监听与 `NotificationListenerService` 截获 OTP 与动账通知，批量扫描相册（Photo-album scan / OCR）提取银行卡与身份证件信息（含姓名与身份证号字段），并可采集通讯录及**前置活体校验视频（liveness video）**用于绕过银行人脸识别。
* **真实诱骗原话 / 界面文案**：

> **【银行/加密钱包覆盖层与假 PIN 盘诱导文案（CloudSEK Figure 11 & 正文披露）】**
> * 加密钱包仿冒覆盖页标题/提示词：`"verification"`（英文直译：「验证」，页面要求受害者输入精确对应位数的钱包助记词/恢复词）
> * **【原文转述话术】**：当受害者打开目录内的银行、钱包或支付应用时，覆盖层在真应用上方弹出仿冒登录页、验证码输入框或仿冒 14 家支付品牌样式的假支付 PIN 键盘，诱导输入登录凭据、银行卡号、支付 PIN 码、短信 OTP 或钱包恢复助记词。

#### 阶段 5：黑屏/假更新遮罩远控盗刷、AI 财富评估与跨面板转卖

* **行为序列与强迫交互**：
  1. 账户接管阶段，操作员通过基于 per-device FRP 反向隧道的 `MediaProjection` + `minicap` 实时屏幕流与远程触控注入直接在受害者真实银行会话内操作。
  2. 若设备处于锁屏状态，攻击者可关闭生物识别解锁，并调用此前窃取的锁屏 PIN 码或图案实施「一键解锁（one-click unlock）」；操作过程中面板提供 **3 种黑屏模式**、一键「拉黑（pull black）」以及**虚假「系统更新（system update）」全屏遮罩**隐藏本机欺诈活动。
  3. 后端集成「AI 财务分析（AI financial analysis）」功能，支持填入大模型 API 密钥，自动将窃取的受害者短信内容发送至配置的 LLM，估算其个人资产状况以便优先收割高净值目标（此外卖家频道在 2026 年还曾宣称提供 AI 生成假页面与 AI 读屏自动操作引擎，但 CloudSEK 指出该部分属于未核验的卖家宣传）。
  4. 完成后操作员可通过面板的「防卸载开关」「自毁（self-destruct）」命令擦除痕迹，或通过「设备转移（device transfer）」功能将已感染肉鸡转卖至其他控制面板/服务器。
* **真实诱骗原话 / 界面文案**：

> **【远控期虚假升级遮罩文案（CloudSEK 正文披露）】**
> * 虚假系统更新遮罩提示：`"system update"`（英文直译：「系统更新」，与纯黑屏模式交替用于遮蔽后台盗刷屏幕画面）

---

### 真实样本静态逆向与代码对抗特征

* **同源核心类名与动态加壳对抗**：
  * `飞鹰（Flying Eagle）` 存根模板（如未受保护的 `ts5025` 面板存根 `com.icontrol.protector`）明文保留四大核心功能类名：`RecordPayPassword`（支付密码窃取）、`LiveKeysStrok`（无障碍击键记录）、`Webjector`（网页注入与覆盖层）及 `CameraCap`（相机捕获）。
  * 正式分发构建使用 `dpt-shell.zip` 加壳器对 DEX 进行保护（上述四大类名在成品字节码中不可见），并集成原生辅助库：`libshadowhook`（内联 Hook 库）与 `libkeepalive_engine`（防卸载保活引擎），用于运行时解包与抗移除。
* **8 组样本静态剖析对比（CloudSEK 实测）**：
  * `source.apk`（`com.node.quick.pure` 2.0.7）：6 DEX + arm64/arm32 Native，声明 76 项权限，v1+v2+v3 自签名，配置 `wss://ts5025[.]cc/ws/session` 及 `s95[.]cn`。
  * `kiss_template.apk`（`com.tool.move.good` 5.8.7）：6 DEX + arm64/arm32 Native，声明 45 项权限，配置打包隐藏无明文 C2。
  * `ghost_template.apk`（`com.ninja.magic.safe` 557.949.821）：1 DEX + Flutter（`libapp.so`、`libloader.so`），声明 77 项权限（绝大多数为如 `CAMERA_HANDLER_QBLUAS` 的伪造随机权限名），实际核心仅请求 `REQUEST_INSTALL_PACKAGES`，运行时拉取二阶段载荷。
  * `migrator_full.apk`（`com.acjvxogy.dfmtdk` 1.6.1）：4 DEX、无 Native，将木马代码嫁接至正版 `PicsArt`，声明 23 项权限。
  * `パルス.apk`（`net.mobile.gateway.sn55` 3.9.85）：1 DEX + 56.6 MB 高熵加密资产 `assets/nx0M`（熵值 8.0 bits/byte），仅 6 项权限，目标 SDK 28，DEX 条目含虚假 ZIP 加密标志，资源名含不可读组合字符。
  * `apkstub base.apk`（`com.icontrol.protector` 3.31.165）：4 DEX，18 项权限，未加壳，明文暴露 `LiveKeysStrok`、`Webjector`、`CameraCap`。
  * `com.se.lfi.p00–p11`：3–10 KB 配置壳，共享完全一致的 397 字节 DEX，通过 `assets/config.json` 切换 `beta666888[.]cc` 服务器、隐藏图标、`black` 反模拟器模式、防卸载开关及华为/三星/小米/OPPO/vivo 分品牌权限脚本。
  * `labagent`（`com.ref.labagent` 1.0）：1 DEX（~24 KB），24 项权限，为 `Ink Shadow v2（墨影v2）` 克隆项目未签名构建代理。
* **服务端架构、生成器与后门特征**：
  * 服务端技术栈由 `nginx`、`PHP`（暴露 47 个接口，含 `api/EaodLogin.php`、`api/login_request.php`、`api/login_decision.php`、`api/EaodAllDevices.php`、`api/GetPhoneById.php`、`api/UpdatePhoneStatus.php`、`api/Ping.php`、`api/SubAccount.php`、`api/build-apk.php`、`private/ApkBuilder.php`、`private/Eaod91328.php`、`private/Eaod57561.php`、`private/check_expired_accounts.php`）、`Node.js WebSocket`、`Mosquitto MQTT`、`Redis`、`MySQL` 与 `Python autoban` 组成。
  * APK 构建链调用 `apktool`、`smali/baksmali`、`apksigner`、自定义脚本与 `dpt-shell`；套件自身亦疑似带后门——维护笔记记录了隐藏管理员账号，且捆绑的 Windows 安装工具 `EaodEnvCheck.exe`（143,872 字节 x64 可执行文件）包含收集并上传买家本地文件的字符串特征。
* **关联 MITRE ATT&CK 映射**：`T1660`、`T1624.001`、`T1541`、`T1626.001`、`T1628.001`、`T1629.001`、`T1406`、`T1516`、`T1417.001`、`T1417.002`、`T1517`、`T1418`、`T1426`、`T1513`、`T1512`、`T1429`、`T1636.004`、`T1636.003`、`T1533`、`T1437.001`、`T1663`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [182 Banks, 38 Crypto Platforms, One Toolkit: The Godfather Tech Android Fraud Arsenal - CloudSEK](https://www.cloudsek.com/blog/182-banks-38-crypto-platforms-one-toolkit-the-godfather-tech-android-fraud-arsenal)
