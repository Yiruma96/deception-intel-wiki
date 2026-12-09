# [事件] BadBox_2.0未认证安卓电视盒预装后门与关闭PlayProtect住宅代理僵尸网络

* **攻击类型**：高危权限诱导 · 固件供应链预装后门 + 诱导关闭 Google Play Protect 并侧载非官方“邪恶双生（Evil Twin）”应用构建僵尸网络
* **活跃时间与地区**：2024 年春季至 2025 年 6 月（2024 年春监测到新 C2 测试版本，HUMAN Satori 于 2025-03-05 发布完整技术披露，FBI 于 2025-06-05 发布 `I-060525-PSA`） · 覆盖全球 **222 个国家和地区**（超三分之一感染终端位于巴西，其次为美国、墨西哥、阿根廷与哥伦比亚） · 全球感染量超过 **100 万台**（其中 MoYu 团伙管理的 20 个“channel”控制着逾 **83,000** 台活跃节点；隐藏广告欺诈峰值达每周 **50 亿次**虚假竞价请求）
* **涉事软件与样本**：
  * **威胁团伙与基础设施**：`SalesTracker Group`（延用首代 `BADBOX` 伪装模块命名并搭建新版 C2）、`MoYu Group`（运营 `IpMoYu` 住宅代理，以每 5 GB 流量 `$13.64` 售价售卖节点）、`Lemon Group`（关联 `Dove Proxy`、`KCreativeInfo com` / 合肥乐堂 `Hefei Letang Technology Co., Ltd.` 及 `Joy Meng` / `Joy More` / `JoyeTV` 别名）、`LongTV`（马来西亚 `Longvision Media` 旗下品牌，预装启动器通过 `file.long[.]tv` 侧载应用）
  * **核心后门与组件**：`BB2DOOR` 后门（由 `com.hs.app` 加载篡改的 `libanl.so` 并释放 `/.p.jar` 与 `/.q.jar`，与 `vo1d` 存在关联）、代理组件 `com.debby.devour`、隐藏 WebView 刷量模块 `com.mz.sdk`
  * **诱饵与“邪恶双生”应用**：官方商城外重打包的 200 余款热门应用；24 款与 Google Play 共享包名的 Evil Twin 应用（对应 Play 商店“诱饵双生”如 `Earn Extra Income`、`Pregnancy Ovulation Calculator` 等，部分展示超 50,000 次下载却无一条评价）；C2 目录中按 `AppStore`、`HiCast`、`Launcher`、`MirrCast`、`PadLauncher`、`Update` 命名的设备专用 APK
  * **代表受影响终端型号**：`TV98`、`X96mini`、`X96Q`、`X96Max_Plus2`、`LongTV_GN7501E`、`MX10PRO`、`TX3mini`、`Transpeed`、`Projector_T6P`、`Orbsmart_TR43`、`iSinbox I96` 等未获 Google Play Protect 认证的白牌 AOSP 电视盒、平板、数字投影仪及车载信息娱乐终端
  * **主要 C2 与变现域名**：`catmore88[.]com`、`ipmoyu[.]com`、`admoyu[.]com`、`moyu88[.]xyz`、`file.long[.]tv`、`long[.]tv`、`app-goal[.]com`、`ads-goal[.]com`、`ai-goal[.]com`、`cpbheback[.]com`、`randomhow[.]com`、`bullet-proxy[.]com`、`bltproxy[.]com`、`petrel-ip[.]com` 等（另有数百个 HTML5 游戏变现域名）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：廉价未认证终端营销与非官方市场引流

* **行为序列与强迫交互**：
  1. 攻击团伙针对巴西、北美及拉美等地区消费者对廉价联网娱乐终端的需求，通过白牌厂商将未认证 AOSP 设备（部分广告宣称“已解锁”或“免费观看流媒体内容”）推向市场。
  2. 同时在非官方第三方应用商店上架逾 200 款重打包热门应用，以及以 `LongTV` 渠道分发的 24 款“邪恶双生”应用（在 Google Play 上留有同名却不含恶意代码的“诱饵双生”应用占位背书），诱骗普通 Android 用户下载。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 通用电视流媒体终端以“已解锁”或“支持访问免费流媒体内容”为卖点吸引购买，非官方市场应用以免费流媒体内容诱导下载（"Generic TV streaming devices advertised as unlocked or capable of accessing free content"）。

#### 阶段 2：开机引导下载、诱导关闭 Play Protect 与三途径植入后门

* **行为序列与强迫交互**：
  1. 恶意后门 `BB2DOOR` 通过三条路径进入终端：① 出厂前预装于固件/系统应用；② 设备首次开机通电后主动向 C2 回连下载并激活；③ 由用户在初始化配置阶段或日常使用中从非官方应用市场手动侧载安装。
  2. FBI 警报同时指出，此类感染设备存在要求用户手动关闭 Google Play Protect 防护设置及从可疑市场装包的特征。由于预装了投屏软件（如 `HiCast`、`MirrCast`）或启动器在前端均可正常完成投屏等预期功能，受害者极难察觉后门已经落地。

![阶段 2 实景（报告原图）：BADBOX 2.0 预装后门、首次开机拉取与第三方市场重打包三条感染分发路径](../../../../assets/report_screenshots/p1_perm/www-humansecurity-com-4bce3899c2_0b3fa0f2.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：后台持久化驻留与动态拉取远控载荷

* **行为序列与强迫交互**：
  1. 设备激活后，隐藏在源码中的 `com.hs.app` 加载原生库 `libanl.so` 并解密配置字符串，在本地释放并加载 `/.p.jar`（负责从 C2 拉取新模块）与 `/.q.jar`（负责防卸载与持久化驻留）。
  2. 后门随即向 `catmore88[.]com` 等 MoYu C2 节点报到上线，根据分配的 `channel` 编号动态接收并运行各类欺诈模块或任意指定 APK 载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：住宅代理转售、隐藏广告与伪装有机流量点击变现

* **行为序列与强迫交互**：
  1. **住宅代理与下游攻击**：`com.debby.devour` 与新增第二代理组件将受害家庭宽带接入 `IpMoYu`（定价 `$13.64 / 5 GB`）等代理池对外转售，导致外部黑产发起的账号接管（ATO）、批量注册虚假账号、DDoS 与 OTP 盗窃流量均从受害者真实家庭 IP 发出。
  2. **隐蔽广告欺诈（Hidden Ads）**：设备预装的 `LongTV` 启动器连接 C2（如 `file.long[.]tv`）静默侧载 24 款“邪恶双生”应用，在后台不可见状态下以合法应用包名发起海量虚假广告请求，峰值达每周 50 亿次。
  3. **隐藏 WebView 与点击欺诈**：`com.mz.sdk` 模块在不可见窗口中拉取 C2 下发的数百套 JavaScript 行为“播放列表”，模拟滚动、点击 Cookie 同意按钮，并通过 `app-goal[.]com` 获取搜索关键词先访问搜索引擎洗白来源（Referer），随后跳转数百个高频弹窗的 HTML5 游戏站或低质量站点点击赞助广告与页面横幅完成变现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **原生加载与双 JAR 持久化结构（`BB2DOOR`）**：
  * 相较于首代 BADBOX 直接篡改 `libandroid_runtime.so`，`BADBOX 2.0` 改由 `com.hs.app` 加载修改后的 `libanl.so`（Android Native Library），解密内嵌加密字符串后分别通过 `DexClassLoader` 装载 `/.p.jar`（入口 `com.hs.cld.Main`）和 `/.q.jar`（入口 `com.hs.q.Main`），实现远程载荷拉取与防清理驻留分离。
* **跨团伙模块化组件命名**：
  * **机型定向后缀**：C2 暴露的 APK 列表以功能前缀（`AppStore`、`HiCast`、`Launcher`、`MirrCast`、`PadLauncher`、`Update`）拼接硬件型号标识（如投影仪 `713M`、电视盒 `TP3002O`）构建。
  * **住宅代理与刷量包名**：复用 `com.debby.devour` 并叠加独立端口的新代理模块；采用 `com.mz.sdk` 统一注入隐藏 WebView 行为策略及外部 JS 交互脚本，并在部分 H5 站点子域名部署无游戏内容的伪装页面以规避广告平台审核。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [HUMAN Security: Satori Threat Intelligence Disruption — BADBOX 2.0 Targets Consumer Devices (2025-03-05)](https://www.humansecurity.com/learn/blog/satori-threat-intelligence-disruption-badbox-2-0)
  * [FBI Public Service Announcement I-060525: Home Internet Connected Devices Facilitate Criminal Activity (2025-06-05)](https://www.fbi.gov/investigate/cyber/alerts/2025/home-internet-connected-devices-facilitate-criminal-activity)
* [HUMAN Security: BadBox 2.0 Disruption](https://www.humansecurity.com/learn/blog/badbox-2-0-the-sequel-no-one-wanted)
