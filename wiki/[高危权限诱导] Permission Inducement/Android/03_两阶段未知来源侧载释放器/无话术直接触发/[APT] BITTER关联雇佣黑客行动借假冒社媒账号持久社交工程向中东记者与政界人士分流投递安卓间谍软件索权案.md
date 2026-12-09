# [APT] BITTER关联雇佣黑客行动借假冒社媒账号持久社交工程向中东记者与政界人士分流投递安卓间谍软件索权案

* **攻击类型**：关联 APT 组织的雇佣黑客（Hack-for-Hire）长期社交工程鱼叉钓鱼与跨端分流行动（Android 端侧载投递 `ProSpy`/`ToSpy` 间谍软件 + iOS/网页端 iCloud 凭据钓鱼与 Signal 扫码同步劫持）
* **活跃时间与地区**：至少自 2022 年持续活跃至 2026 年 4 月（Lookout 联合研究报告发布于 2026 年 4 月 8 日；Access Now 数字安全求助热线于 2025 年 8 月介入并协同归因；ESET 于 2025 年 10 月曾披露同源 `ProSpy` 与 `ToSpy` 针对阿联酋目标的攻击；Lookout 分析的 14 个 `ProSpy` 样本构建日期跨越 2024 年 8 月 7 日至 2026 年 3 月 15 日；自 2023 年起累计发现**数百个（hundreds of domains）**用于定向钓鱼与投递的域名） · 中东与北非（MENA）：已证实受害者涵盖**埃及知名记者与反对派政治人物**及**黎巴嫩**公民社会成员（其中埃及受害者身处黎巴嫩期间曾出现账号从埃及异地登录）；基于钓鱼子域名与伪装主题研判，波及范围还极可能涵盖**巴林（含巴林外交部、信息与电子政务局、国家传播中心、首相办公室、巴林国防军）、阿联酋、沙特阿拉伯、英国、埃及政府部门（如财政部）**及**美国高校或其校友（哥伦比亚大学、天普大学等）** · Lookout 以中等置信度（moderate confidence）将该雇佣黑客行动关联至南亚 `BITTER APT`（`T-APT-17`）
* **涉事软件与样本**：
  * **恶意家族**：`ProSpy`（含 ESET 所称 `ToSpy`，Kotlin 编写，代码结构与指令体系高度承袭 2022 年 `BITTER` 使用的 Java 间谍软件 `Dracarys`）
  * **伪装应用名称、包名与 SHA-1 哈希（Lookout 正文表格收录 14 个样本，末尾 File IoCs 收录其中 11 个）**：
    1. `Botim Pro` | `com.chatbot.botim` | SHA-1: `92dd37a709cbc7379e2804fe63d61a7d9846f934`（2026-03-15）
    2. `ToTok Pro` | `com.chat.connect` | SHA-1: `bebd8af44329037c34c1d5812ada26bc2230f50d`（2026-02-19）
    3. `Botim Pro` | `the.messenger.bot` | SHA-1: `af7ab9213eaa20a6b1a4fb5be6e6b2e56160c746`（2026-02-05）
    4. `ToTok Pro` | `al.totok.chat` | SHA-1: `8152b06537853e90103ed956653e446453e80293`（2025-11-17）
    5. `Signal Encryption Plugin` | `org.thoghtcrime.securesms` | SHA-1: `50c7cab6221b24636f0d053679b843a194d8f4a1`（2025-10-02）
    6. `Signal Encryption Plugin` | `org.thoghtcrime.securesms` | SHA-1: `38174544c6d6e127bbfee0bab031c2370e0a1bec`（2025-09-28）
    7. `ToTok Pro` | `al.totok.chat` | SHA-1: `ae60794c6f1d4893a20009437ebf96d790985a7c`（2025-08-26）
    8. `Botim Pro` | `im.thebot.mesenger` | SHA-1: `02ee423f1cd1a123169ef1e4e7d40dbb2139d86b`（2025-08-17）
    9. `ToTok Pro` | `ae.totok.chat` | SHA-1: `6339add91eb118831571e30801a28a40b2c304a0`（2025-08-14）
    10. `Signal Encryption Plugin` | `org.thoghtcrime.securesms` | SHA-1: `154d67f871ffa19dce1a7646d5ae4ff00c509ee4`（2025-06-16）
    11. `Signal Encryption Plugin` | `org.thoghtcrime.securesms` | SHA-1: `26fa78ccf9dbe970a4bc2911592ec99db809ffe5`（2025-05-06）
    12. `ToTok Pro` | `ae.totok.chat` | SHA-1: `43f4dc193503947cb9449fe1cca8d3feb413a52d`（2024-12-28）
    13. `ToTok Pro` | `ae.totok.chat` | SHA-1: `ffaac2fdd9b6f5340d4202227b0b13e09f6ed031`（2024-08-07）
    14. `ToTok Pro` | `ae.totok.chat` | SHA-1: `579f9e5db2befccb61c833b355733c24524457ab`（2024-08-07）
  * **C2 服务器域名**：`sgnlapp[.]info`、`treasuresland[.]cc`、`relaxmode[.]org`、`track-portal[.]co`、`totokapp[.]info`、`totok-pro[.]io`、`clubline[.]cc`、`regularsports[.]org`
  * **恶意分发与鱼叉钓鱼域名**：
    * APK 分发/跳转域名：`join-secure-call[.]ai-ae[.]io` → `totok-pro[.]ai-ae[.]io/ca9bCVSI.php`（自动下载 `totok-release_v1.9.13.457_signed_14_12_25.apk`）、`totok-pro[.]ae`、`encryption-plug-in-signal[.]com-ae[.]net`、`botim-app[.]pro`（自动下载 `botim_s_v3.9.2.apk`）、`totok-pro[.]io`
    * 基础设施关联域名：`com-ae[.]net`（FOFA 指纹关联至 BITTER 2022 年 `Dracarys` C2 `youtubepremiumapp[.]com`）；另有数百个覆盖 Zoom、Microsoft Teams/Office 365、Live Webmail、Yahoo、Hotmail、Google/Play/Drive、Apple/iCloud/iTunes、Signal、ToTok、Botim、Telegram、WhatsApp、Haven、FaceTime、T-Mobile、CITI、Chase、DHL、Reuters、The Guardian、Jerusalem Post、“Gaza Report”、Nottingham Events、Columbia University、Temple University、巴林外交部/首相办/国防军及埃及财政部等主题的钓鱼子域
  * **高危权限与窃密范围**：外部/内部存储文件访问（`MediaStore.Files.getContentUri("external")`）、读取通讯录、读取短信、收集设备硬件与软件指纹，遍历文档（Office/PDF/JS）、图片、音频、视频、压缩归档（zip/rar/tar/7z/jar/apk/json）及第三方应用备份文件（如 `backup` 及 ToTok 备份扩展名 `ttkmbackup`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒账号持久社交工程铺垫与定制鱼叉链接投递

* **行为序列与强迫交互**：
  1. 攻击者预先建立长期存活的一级钓鱼域名（可维持活跃数月），针对特定目标按需动态生成仿冒各类通信或机构服务的子域名（常见两种结构：一是以仿冒目标服务如 Zoom 视频会议作为子域名，搭配双字母地区/语言标识与顶级域名构成一级域名；二是将子域名尾部与一级域名首部拼合组成完整诱饵词如 `information`）。
  2. 行动人员运营高度拟真的恶意傀儡账号（sockpuppet personas），在 LinkedIn 等社交媒体与职业社交网络上主动接触埃及知名记者、反对派政治人物及中东公民社会成员，或在 iMessage 等即时通讯应用中直接冒充 `Apple Support`（苹果官方支持）发起对话，通过持久、耐心的社交工程互动逐步建立人际信任。
  3. 待关系铺垫成熟后，攻击者向目标施压，促使其点击精心定制的鱼叉钓鱼链接（如邀请加入安全视频会议的 `https://join-secure-call[.]ai-ae[.]io`、快递包裹追踪、简历/求职申请或身份验证通知）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者通过 LinkedIn 等平台上的假冒同行账号，或在 iMessage 等即时通讯工具中冒充「Apple Support（苹果客服）」与高戒心目标长期沟通，随后以邀请参加视频通话（如伪装 Zoom 会议或安全通话链接）、账号安全校验、快递追踪或文档查阅等理由，催促受害者点击鱼叉钓鱼链接。

#### 阶段 2：按终端平台分流（iOS 凭据钓鱼与 Signal 扫码 / Android 隐蔽跳转自动下载 APK）

* **行为序列与强迫交互**：
  1. 目标点击钓鱼链接后，攻击者根据目标所使用的移动设备类型执行差异化投递：
     * **若为 iOS 设备**：由于缺乏可靠的免交互 iOS 漏洞利用与载荷投递能力，攻击者将受害者导向高仿 **iCloud**（或 Microsoft、Google 等）凭据钓鱼页面，企图窃取账号密码并进一步访问其移动设备云端备份；针对 Signal 等端到端加密（E2EE）通讯软件，则展示带有完整阿拉伯语操作步骤的 **Signal 关联设备二维码（Link Device QR Code）** 钓鱼页，诱导受害者扫码将自己的 Signal 账号同步关联至攻击者桌面端。
     * **若为 Android 设备**：当受害者访问类似 `https://join-secure-call[.]ai-ae[.]io` 的视频通话邀请页时，页面提示目标必须先更新 `ToTok`、`Botim` 或安装 `Signal` 加密插件方可继续。
  2. 当 Android 目标点击页面上任意按钮后，请求会被重定向至带有随机化 PHP 路径的真实二阶段着陆页（例如 `https://totok-pro[.]ai-ae[.]io/ca9bCVSI.php`；若直接访问主域名而不携带该随机 PHP 路径，页面仅显示包含 `"Loading..."` 的空白内容，以此隐藏真实分发站点并规避安全爬虫侦测）。
  3. 这些专门针对单款通讯软件设计的简练单页着陆站点（支持英语与阿拉伯语双语，如 `totok-pro[.]ai-ae[.]io`、`botim-app[.]pro`）在页面加载完成后即**自动触发下载**恶意 APK 文件（例如 `https://totok-pro[.]ai-ae[.]io/totok-release_v1.9.13.457_signed_14_12_25.apk` 与 `https://botim-app[.]pro/botim_s_v3.9.2.apk`）。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼分发主域名占位隐藏文本】**
> * `"Loading..."`（正在加载……）
>
> **【原文转述话术】**
> * 面向 Android 目标的视频通话诱饵页面提示用户需先更新 `ToTok` 应用（或下载 `Botim Pro`、`Signal Encryption Plugin` 加密插件）方可进入安全通话；面向 Signal 网页版同步劫持的页面则使用阿拉伯语分步指导受害者扫描二维码以关联设备。

#### 阶段 3：以“Pro 增强版 / 加密插件”名义诱导手动侧载并索取敏感权限

* **行为序列与强迫交互**：
  1. 尽管埃及记者与反对派人士等高敏目标普遍高度警惕 Predator、DarkSword 等耗资数百万美元的零点击商业间谍软件，但面对来自“熟人/客服”长期社工铺垫后的常见通讯软件增强版（`Botim Pro`、`ToTok Pro`）或安全组件（`Signal Encryption Plugin`），仍极易在浏览器/下载完成界面手动确认侧载安装恶意 APK。
  2. 应用启动后，围绕通讯与文件传输场景向系统申请外部存储访问、短信读取及通讯录读取等权限（样本 `ConstantsKt.permissions` 集中定义权限集合），目标在“更新通讯软件/启用加密插件”的心理预期下点击允许，使攻击者在零漏洞利用的纯应用层条件下完成驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Worker 任务调度、MIME 全盘扫描与第三方加密聊天备份窃密

* **行为序列与强迫交互**：
  1. `ProSpy` 启动后通过 `initWorkerHashMap()` 初始化一套基于面向对象设计的 Kotlin `Worker` 工作类映射表，可按固定周期调度运行，或响应 C2 服务器下发的编号指令立即触发采集。
  2. 植入物使用 Retrofit HTTP 库与 C2 服务器上以 `/v3/` 开头的端点通信：定期访问 `v3/getType` 轮询获取 `0` 到 `9` 号指令（依次对应：`0 (DOCS)` 文档、`1 (NEWFILES)` 最近修改文件、`2 (BACKUP)` 备份文件、`3 (ARS)` 压缩归档、`4 (OTHERS)` 其他文件、`5 (IMAGES)` 图片、`6 (AUDIOS)` 音频、`7 (VIDEOS)` 视频、`8 (SMS)` 短信、`9 (CONTACTS)` 通讯录），同时通过 `v3/setEvent` 与 `v3/setStatus` 向 C2 回传执行状态及调试报错信息。
  3. 执行采集时，恶意软件将通讯录、短信内容及设备软硬件信息封装为 JSON 文件上传；通过 `MediaStore.Files.getContentUri("external")` 遍历内外置存储并按 MIME 类型精确筛选文件（涵盖 Word/Excel/PowerPoint、PDF 与 JavaScript 文档，zip/rar/tar/7z/jar/apk/json 压缩归档，以及图片、音视频等，经对应 `v3/images`、`v3/videos` 等接口上传）；`BackupFileWorker` 专门搜寻文件名含 `"backup"` 或 `"ttkmbackup"`（ToTok 应用备份文件扩展名）的第三方应用备份；近期新增的 `NewFilesWorker` 则专挑最近修改过的文件实施增量窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：ProSpy 反编译代码中 initWorkerHashMap() 注册的 14 个数据采集与上传 Worker 工作类](../../../../assets/report_screenshots/p1_perm/www-lookout-com-b793d6bdf7_44efd9c8.png)

![阶段 4 实景（报告原图）：ProSpy 在 ConstantsKt 中定义的权限数组、文档/归档 MIME 类型集合及 MediaStore.Files 外部存储遍历字段](../../../../assets/report_screenshots/p1_perm/www-lookout-com-b793d6bdf7_831f50f8.png)

---

### 真实样本静态逆向与代码对抗特征

* **模块化 Kotlin Worker 架构（`initWorkerHashMap()`）**：样本反编译代码中定义了高度工程化的 `al.totok.chat.data.worker.*` 系列工作类，包括 `ArFilesWorker`、`AudioWorker`、`BackupFileWorker`、`ContactsFileWorker`、`DeviceInfoWorker`、`DocFilesWorker`、`ExtFileUploadWorker`、`FileUploadWorker`、`ImagesWorker`、`MainSyncWorker`、`NewFilesWorker`、`OtherFilesWorker`、`SMSFileWorker` 与 `VideoWorker`，分别对应 0–9 号 C2 编号指令。
* **存储与备份文件精细遍历（`ConstantsKt`）**：
  * 使用 `MediaStore.Files.getContentUri("external")` 配合投影字段 `{"mime_type", "_data", "_display_name", "_size", "date_modified"}` 检索本地及外置存储文件。
  * 在 `extraDocumentMimeTypes` 中显式纳入 `application/pdf`、`application/msword`、`application/vnd.ms-excel`、`application/vnd.ms-powerpoint`、OpenXML 文档格式及 `application/javascript`；在 `archiveMimeTypes` 中覆盖 `application/zip`、`application/octet-stream`、`application/json`、`application/x-tar`、`application/x-rar-compressed`、`application/x-7z-compressed`、`application/x-gzip`、`application/java-archive` 及 `application/vnd.android.package-archive`。
  * `BackupFileWorker` 针对性扫描路径或文件名含 `"backup"` 与 `"ttkmbackup"` 的应用备份文件；`NewFilesWorker` 依据 `date_modified` 筛选近期变更文件。
* **Retrofit `/v3/` 接口与 `Dracarys` 代码血缘**：`ProSpy` 使用 Retrofit 框架通信，指令与反馈端点为 `v3/getType`、`v3/setEvent`、`v3/setStatus` 及各类型上传端点（`v3/images`、`v3/videos` 等）。尽管分别采用 Kotlin 与 Java 编写且相隔数年，其 Worker 类命名体系、编号式 C2 指令逻辑、端点命名习惯（`Dracarys` 使用 `/r3/`，而 `ProSpy` 使用 `/v3/`）以及使用 `"pro"`/`"premium"` 仿冒加密通讯软件（`Signal`、`Telegram`、`Briar` vs `Signal`、`ToTok`、`Botim`）均与 2022 年 BITTER 归因家族 `Dracarys` 高度同源；同时借助 JARM 指纹、ASN 及响应体特征查询，将分发域 `com-ae[.]net` 关联至 `Dracarys` 2022 年 C2 域名 `youtubepremiumapp[.]com`。
* **分发链路反分析隐藏**：二级分发域名主路径仅返回 `"Loading..."` 空白页，仅在通过中间诱饵站跳转并携带随机 PHP 文件名（如 `/ca9bCVSI.php`）时才渲染真实双语下载页面并自动下发 APK。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Beyond BITTER: MENA Civil Society Targeted in Persistent Social-Engineering Android Spyware Operation - Lookout](https://www.lookout.com/threat-intelligence/article/bitter-hack-for-hire)
