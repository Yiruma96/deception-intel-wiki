# [事件] 东南亚MMRat假政务应用Protobuf双模控屏与中东WhatsApp零点击图像木马LANDFALL

* **攻击类型**：仿冒政务/公用事业应用侧载与无障碍远程控屏（高危权限诱导）、网银应用运行期篡改、移动端零点击图像解码漏洞利用
* **活跃时间与地区**：2023-06 至 2026-02 · 东南亚（印度尼西亚、越南、泰国、菲律宾）、南非及中东（伊拉克、伊朗、土耳其、摩洛哥） · **定量指标**：Group-IB 于 2024-10 至 2025-12 在亚太地区发现逾 300 个篡改网银样本（波及 27 款原版银行应用、30 家金融机构），印尼约 2,200 台感染设备，关联恶意样本逾 3,000 个、累计感染超 11,000 例；2025-07 至 2026-01 印尼假 `Coretax` 税务季攻击新检出 228 个样本（`Gigabud.RAT` 211 个、`MMRat` 6 个、`Taotie` 11 个），共享基础设施同时冒用逾 16 个印尼政企品牌及 996 个跨国钓鱼 URL，仅 2026-01 `Coretax` 损失预估 33 万–34 万美元、印尼全品牌影响 150 万–200 万美元、全球年化影响约 600 万美元；`LANDFALL` 自 2024 年中活跃至 2025-04 三星修补 `CVE-2025-21042` 之前，定向针对三星 Galaxy S22/S23/S24/Z Fold4/Z Flip4 终端
* **涉事软件与样本**：
  * **东南亚 `GoldFactory` 移动木马集群**：`MMRat`（包名 `com.mm.user`，Trend Micro 检出名 `AndroidOS_MMRat.HRX`；`Coretax` 变体 SHA-1 含 `3f018345d993d0d8fd778c7f6f4667cc0e974dd4`、`49acba8d46b57fdd324f32735e0052750f51b844` 等）、`Gigabud.RAT`（SHA-256 `4b6211de6a9b8b780537f4d0dcac7f5ba29af597b4b416d7ad40dbd5e6d3e360`）、`Remo`（`d3752e85216f46b76aaf3bc3f219b6bf7745fe0195076e991cf29dcc65f09723`）、`Gigaflower`（`d75ca4b69e3ad9a6f2f4168f5713a049c310fee62ee0bba037ba4c24174d25c4`）、`Taotie`（SHA-1 如 `fd09c9c916436e13da1c204f1f4c276c159f198a`）；二阶段篡改网银家族 `FriHook`、`SkyHook`（SHA-256 `0de69fad50b9e0800ba0120fe2b2f7ebb414e1ae335149a77dae3544b0a46139` 等）与 `PineHook`（`d47246c9bd4961f692cef6e3d8cdc5aa5f64e16946104cc9c194eb47077fd897`）；仿冒实体涵盖印尼税务总局 `Coretax`/`M-Pajak`、人口局 `Disdukcapil`（`IKD Kependudukan`）、越南国家电力 `EVN`/省级卫生部门、泰国地方电力局 `PEA` 等；代表钓鱼与分发域名含 `pajak.crxind[.]com`、`pajak.abfigo[.]cc`、`coretax-pajak[.]online`、`ykkadm[.]icu`、`dgpyynxzb[.]com`、`evnspccskh[.]com`；核心高危权限为 Android 无障碍服务、`MediaProjection` 录屏、`READ_CONTACTS`、`READ_SMS` 与悬浮窗
  * **中东商业级间谍软件 `LANDFALL`**：利用三星图像库 `libimagecodec.quram.so` 零日漏洞 `CVE-2025-21042`（三星编号 `SVE-2024-1969`）；伪装 WhatsApp 图片的畸形 DNG 样本（如 `WhatsApp Image 2025-02-10 at 4.54.17 PM.jpeg`，SHA-256 `9297888746158e38d320b05b27b0032b2cc29231be8990d87bc46f1e06456f93`；`IMG-20240723-WA0000.jpg`，SHA-256 `b45817ffb0355badcc89f2d7d48eecf00ebdf2b966ac986514f9d971f6c57d18`）；嵌入组件为加载器 `b.so`（SHA-256 `ffeeb0356abb56c5084756a5ab0a39002832403bca5290bb6d794d14b642ffe2` 等）与 SELinux 策略操作组件 `l.so`（SHA-256 `69cf56ac6f3888efa7a1306977f431fd1edb369a5fd4591ce37b72b7e01955ee`，驻留 `/data/data/com.samsung.ipservice/files/`）；C2 域名包括 `brightvideodesigns[.]com`、`hotelsitereview[.]com`、`healthyeatingontherun[.]com`、`projectmanagerskills[.]com` 及 IP `194.76.224[.]127`、`91.132.92[.]35`、`92.243.65[.]240`、`192.36.57[.]56`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：政企冒充定向引流与畸形图像投递

* **行为序列与强迫交互**：
  1. **东南亚 `GoldFactory / MMRat` 社工引流线**：攻击者事先掌握部分受害人身份信息，在印尼报税季或常规政务场景中冒充印尼税务总局（DJP，借仅提供网页版而无官方 App 的 `Coretax` 平台设局）、印尼人口局（`Disdukcapil`）、越南国家电力（`EVN`）及省级卫生部门，或泰国地方电力局（`PEA`），通过 WhatsApp、Zalo 与语音电话（Vishing）叠加施压。
  2. **跨平台强迫换机**：在 2025 年活动变化中，若发现目标受害人使用 iOS 设备，诈骗分子不再推送定制 iOS 木马，而是直接口头要求受害人向家人或亲属借用一台 Android 手机继续办理。
  3. **中东 `LANDFALL` 零点击投递线**：攻击者将尾部附加 ZIP 压缩载荷的畸形 DNG 图像伪装为标准 JPEG 文件名（如 `WhatsApp Image 2025-02-10 at 4.54.17 PM.jpeg`），直接经 WhatsApp 投递至中东地区三星 Galaxy 目标设备，无需诱导点击或安装任何 APK。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（越南 EVN / 卫生部门与印尼人口局 / 税务局冒充场景）】**
> * 冒充越南 `EVN` 人员致电称受害人电费逾期，要求添加 Zalo 好友并警告若不立即按指引安装应用并绑定账户将被立刻停电。
> * 冒充越南卫生部门人员联系餐饮商户并经 Zalo 发送高仿官方红头与印章的检查通知，称食品安全检查组即将上门核查，要求访问指定网站下载应用并提交信息。
> * 冒充印尼 `Disdukcapil` 官员致电称全体公民必须立即将实体身份证升级为“Digital KTP”，以免受到行政处罚，要求安装所谓官方工具“IKD Kependudukan”。
> * 冒充印尼税务局（DJP）官员通过假 WhatsApp 账号发送假 `Coretax` 下载链接，并随后致电施压要求立即缴清所谓欠税；遇 iOS 用户则指示向亲属借用 Android 手机继续流程。

#### 阶段 2：高仿应用商店落地页侧载与零点击解析触发

* **行为序列与强迫交互**：
  1. **东南亚高仿应用商店侧载**：受害人点开链接后进入高仿官方应用商店页面（越南语如 `Liên Kết Thông Minh`、泰语如 `PEA`、印尼语如 `Coretax`/`IKD Kependudukan`），页面伪造 `4.9` 高分与榜单排名，并在蓝色提示框内展示“安装技巧”诱导跳过系统限制、侧载恶意 APK（当官方商店提示“不兼容”时直接跳转外部站下载）。
  2. **中东 `LANDFALL` 静默解包执行**：目标三星设备接收并解析畸形 DNG 文件时触发 `libimagecodec.quram.so` 漏洞（`CVE-2025-21042`），在无需用户交互的条件下自动从内嵌 ZIP 中提取并执行核心后门 `b.so` 与 SELinux 策略组件 `l.so`。
* **真实诱骗原话 / 界面文案**：

> **【MMRat 越南语仿冒应用商店页面文案（报告实景截图原文）】**
> * `"Appie instellation tips"`（“Appie 安装提示”——原文拼写失误）
> * `"1. Tối ưu hóa chi tiết và mở ứng dụng mượt mà hơn"`（“1. 优化细节，打开应用更流畅”）
> * `"2. Giao diện mới, trải nghiệm người dùng tốt hơn."`（“2. 全新界面，更好的用户体验。”）
>
> **【MMRat 泰语仿冒地方电力局 PEA 应用商店页面文案（报告实景截图原文）】**
> * `"เคล็ดลับการติดตั้ง Appie"`（“Appie 安装提示”）
> * `"1. คลิก Allow เพื่อกลับสู่เดสก์ท็อปหลังจากติดตั้งฟรี"`（“1. 免费安装后点击 Allow 返回桌面”）
> * `"2. คลิก Mobile Settings >> General >> Describe file >> แล้วติดตั้ง!"`（“2. 点击手机设置 >> 通用 >> 描述文件 >> 然后安装！”）

![阶段 2 实景（报告原图）：MMRat 越南语高仿应用商店落地页（Liên Kết Thông Minh），含伪装安装优化提示](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-8ba174315e_5f5c4901.png)

![阶段 2 实景（报告原图）：MMRat 泰语高仿应用商店落地页（仿冒泰国地方电力局 PEA），分步诱导放行安装](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-8ba174315e_1f5629a3.png)

#### 阶段 3：端内无障碍提权、黑屏遮罩与二阶段网银挂钩部署

* **行为序列与强迫交互**：
  1. **MMRat 自动批权与双模屏控**：恶意应用启动后加载仿冒登录 WebView 掩人耳目，诱导开启 Android 无障碍服务。获权后自动匹配系统弹窗中的“确定/允许”类关键词连点放行 `READ_CONTACTS`、`MediaProjection` 录屏等权限；同时启用 `OPEN_BLACK_MASK` 黑屏遮罩冻结界面拖延受害人反应，并持续记录全量按键操作与锁屏解锁图案。
  2. **二阶段网银篡改植入**：GoldFactory 通过 `MMRat`、`Gigabud.RAT` 或 `Remo` 作为初始投放器，进一步下发并诱导安装经过运行期挂钩改造的真假一体网银应用（`SkyHook` / `FriHook` / `PineHook`），并配合假“系统更新 / PIN 验证 / 人脸核验”覆盖层诱导受害人主动录入敏感信息或拍摄身份证件。
  3. **LANDFALL 内存策略提权**：`LANDFALL` 的 `l.so` 动态修改运行中 SELinux 策略以放宽权限与驻留限制，并针对 WhatsApp 媒体目录与应用路径建立隐蔽持久化。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（GoldFactory 端内伪装界面文案）】**
> * 在 `Gigaflower` 与 `Coretax` 场景下，木马通过内置的伪造系统更新、应用登录、PIN 解锁、指纹/人脸核验及“身份核实 / 安全检查”覆盖层界面，配合通话中的假客服逐步诱导受害人拍摄身份证件并提交网银密码与短信验证码。

#### 阶段 4：夜间静默解锁洗钱自毁与全量情报窃取

* **行为序列与强迫交互**：
  1. **MMRat 夜间免打扰盗刷与自毁**：待设备处于夜间或闲置状态时，攻击者通过自定义 Protobuf 指令远程唤醒屏幕（`WAKE_UP_DEVICE`）并回放窃取的锁屏密码/图案解锁（`UNLOCK_SCREEN`），同步启用 RTSP 实时视频流或每秒抓取无障碍窗口节点树的“文本终端模式”（绕过银行 `FLAG_SECURE` 防截屏）完成大额转账，最后下发 `UNINSTALL_APP` 自动卸载清除痕迹。
  2. **LANDFALL 持续监控与数据外传**：驻留完成后，`LANDFALL` 对目标三星设备实施通话与环境录音、定位追踪以及照片、联系人、短信、通话记录与应用数据窃取，通过加密 JSON 经非常规端口 HTTPS 回传至中东/欧洲 C2 节点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Trend Micro 披露的 MMRat 完整端到端银行欺诈与自毁攻击链路](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-8ba174315e_4b579be7.png)

---

### 真实样本静态逆向与代码对抗特征

* **`MMRat` 协议栈与绕过架构**：采用单服务器多端口职责分离（`8080` HTTP 数据外传、`8554` RTSP 视频流、`8887` 基于 Netty + Protobuf 的定制双向指令通道），并通过 1×1 像素 Activity 监听开关机与重启广播维系后台驻留。其屏控采用双模设计：一方面借助 `rtmp-rtsp-stream-client-java` 调用 `MediaProjection` 推流（若 30 秒无指令则自动停流隐蔽），另一方面通过“user terminal state”模式每秒递归导出窗口无障碍文本节点树，有效规避银行客户端 `FLAG_SECURE` 限制。
* **`GoldFactory` 运行期网银挂钩对抗**：`FriHook`、`SkyHook` 与 `PineHook` 均基于正版网银 APK 二次打包，通过修改清单 `AppComponentFactory` 或劫持 `Application` 启动入口在原逻辑运行前抢先加载原生挂钩库（分别依托 Frida Gadget、DobbyHook、Pine ART 框架），并在运行期拦截包签名校验、文件访问及系统查询接口，用以隐藏无障碍服务状态、屏蔽录屏与侧载来源检测、伪造正版签名并绕过完整性校验；`SkyHook` 还保留了通过 Android Binder AIDL 服务与 `Gigabud` 跨进程协同的接口设计。此外，印尼 `Coretax` 分发站前端源码中遗留中文调试注释（`// 或者 append 到任何需要的父元素`、`console.error('获取数据失败:', error);`），`Gigaflower` 预发布样本亦开始转向 WebRTC 低延迟远控并集成越南身份证 OCR 与二维码解析能力。
* **`LANDFALL` 漏洞载荷与反分析特征**：畸形 DNG（TIFF 衍生格式）文件尾部追加 ZIP 压缩载荷，利用 `libimagecodec.quram.so` 解码漏洞释放 ARM64 ELF 加载器 `b.so`（106 KB，调试字符串称自身为 `"Bridge Head"`）与 XZ 压缩的 SELinux 策略操作库 `l.so`（解压路径 `/data/data/com.samsung.ipservice/files/l.so`，导出动态解析并改写内存策略的引擎接口）。`b.so` 具备针对 Frida、Xposed 等插桩调试框架的环境检测机制，且 C2 通信启用了证书绑定（Certificate Pinning）与非标准临时 TCP 端口 HTTPS 封装。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Trend Micro: MMRat Carries Out Bank Fraud Via Fake App Stores (2023/2024)](https://www.trendmicro.com/en_us/research/23/h/mmrat-carries-out-bank-fraud-via-fake-app-stores.html)
  * [Group-IB: Hook for Gold — Inside GoldFactory's Campaign That Turns Apps Into Goldmines (2025)](https://www.group-ib.com/blog/turning-apps-into-gold)
  * [Palo Alto Unit 42: LANDFALL — New Commercial-Grade Android Spyware Targeting Samsung Devices (2025)](https://unit42.paloaltonetworks.com/landfall-is-new-commercial-grade-android-spyware)
  * [Group-IB: Beyond Tax Returns — How Shared Malware Infrastructure Scales Brand Abuse In Indonesia (2026)](https://www.group-ib.com/blog/indonesia-tax-impersonation-goldfactory-malware)
  * [三星设备零点击漏洞（CVE-2025-21042）可通过恶意DNG图像传播LANDFALL间谍软件-安全KER - 安全资讯平台](https://www.anquanke.com/post/id/313094)
