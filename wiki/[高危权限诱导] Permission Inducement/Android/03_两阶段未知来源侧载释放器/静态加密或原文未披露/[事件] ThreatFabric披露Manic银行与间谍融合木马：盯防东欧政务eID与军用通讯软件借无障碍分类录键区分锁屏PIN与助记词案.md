# [事件] ThreatFabric披露Manic银行与间谍融合木马：盯防东欧政务eID与军用通讯软件借无障碍分类录键区分锁屏PIN与助记词案

* **攻击类型**：高危权限诱导 / Android 银行木马与间谍软件融合型设备接管（DTO）攻击（涉及诱导侧载、无障碍服务与通知访问权滥用、透明按键捕获及离网中继窃密）
* **活跃时间与地区**：2026年2月20日（首批基础设施注册）至2026年8月20日（ThreatFabric 公开披露），其间于2026年5月27日出现首批带预订类应用诱饵的封装器及载荷，2026年7月7日至28日迭代升级并上线第二套面板与 API · 重点针对乌克兰，波及俄罗斯、波兰、捷克、斯洛伐克、奥地利、德国、法国、西班牙、荷兰、爱沙尼亚、立陶宛、英国及全球金融科技与加密服务用户 · 共盯防 169 个敏感应用包名（其中政务 eID 覆盖乌、波、德、爱、立、捷、斯 7 国）
* **涉事软件与样本**：恶意家族 `Manic`（`Manic.A`）；采用「封装器（Wrapper）+ 投放植入体（Implant）」双阶段形态，伪装为预订类应用及主流硬件厂商系统组件包名，代表性样本包括：
  * 5月封装器：`org.honor.secure.helper`（SHA-256: `2884108b35eba7b8099087405653c1b23c3839f0d5058c4d61341fc31cfc6040`）
  * 5月植入体：`dev.huawei.media.helper`（SHA-256: `2fb5b01ea5a483d60b659e85327a53c6661bdd630d4afd93dc5fe0941d3ccbbe`）
  * 7月封装器：`tech.intel.dialer.updater`（SHA-256: `80be0942d0e20b5006e240434f42512c8b3cd0d54eee858a25663c1a4224a576`）
  * 7月投放植入体：`org.lenovo.storage.processor`（SHA-256: `feea425cde1223fe7afdd7a1ea631678ec6282f6cc20c3d3c0fb97cdbcf65b9b`）
  * 主植入体：`tech.apple.dialer.scheduler`（SHA-256: `e7abc375f24d0dd2419e0bce4686c7301b3ee82ae38906c67d3481580f6c648e`）
  * 同源植入体：`io.motorola.secure.executor`（SHA-256: `7c12f1237090e32c18583f66f1a9e44b029ad7c1e61179e1d524fb3093abd59a`）
  * 核心滥用权限：`AccessibilityService`（无障碍服务）、`Notification Access`（通知监听）、悬浮窗覆盖、短信/通话/通讯录与全文件访问、定位及 `MediaProjection` 录屏权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：钓鱼引流与伪装封装器侧载

* **行为序列与强迫交互**：
  1. 攻击者通过钓鱼网站分发伪装为预订类应用（booking-app lure）或设备系统服务更新的 APK 封装器，诱导乌克兰及欧洲多国安卓用户绕过官方商店侧载安装。
  2. 安装后由封装器释放并安装恶意植入体；7月新版植入体进一步隐藏桌面启动图标，改由封装器或深度链接（deep link）触发激活，降低受害者察觉概率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Manic 2026年2月至7月基础设施演进与预订应用诱饵封装器投放时间线](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-6e18b0ba40_b211de79.png)

#### 阶段 2：端内诱导授予无障碍与扩展高危权限

* **行为序列与强迫交互**：
  1. 植入体运行后诱导受害者开启无障碍服务（`AccessibilityService`）与通知监听权限（`Notification Access`）。
  2. 获得无障碍控制权后，木马可借自动化界面交互自动推进权限扩张流程，依次申请运行时权限、全文件访问、悬浮窗、电池优化豁免与定位开关，同时尝试通过界面自动化关闭 Google Play Protect 并阻断用户卸载。
  3. 在敏感权限确认或后台操作期间，木马可弹出遮罩层掩盖系统权限提示框。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：正版应用内透明按键捕获与语义分类录键

* **行为序列与强迫交互**：
  1. 木马持续监控内置的 169 个目标包名，涵盖欧洲及乌俄主流银行、P2P/BNPL 支付、中心化交易所、加密钱包、2FA 认证器、7国政务 eID 应用、浏览器/邮箱及商业与军用通讯软件。
  2. 区别于传统全屏钓鱼覆盖层，当受害者在正版银行应用调出数字键盘时，木马仅在键盘区域叠加透明坐标捕获层（`pinPadOverlay`）：先记录点击位置与邻近界面控件，随即短暂关闭触控拦截并通过无障碍在原坐标复现点击，使用户在毫无异常感知的情况下完成正版应用输入。
  3. 同步将无障碍服务用作具备语义分类能力的 UI 键盘记录器，在落盘前自动区分锁屏密码、助记词候选词、4–6 位短信验证码、密码、长消息、邮箱登录凭据与普通文本，并标注来源包名、时间戳及是否来自自动填充。
  4. 结合短信读取与通知监听，完整截获双因素认证流程及商业/军用通讯软件消息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：遮罩掩护下的设备接管与离网中继回传

* **行为序列与强迫交互**：
  1. 攻击者利用窃取的锁屏凭据配合自动化解锁机制（`autoEnterPin`）在锁屏界面尝试自动解锁设备，并通过 WebRTC 实时投屏/前摄流与无障碍远控能力实施交互式设备接管（DTO），直接操作正版金融、加密或政务应用。
  2. 远控实施期间，木马在屏幕表面覆盖黑屏、伪造界面或系统更新遮罩屏以隐匿后台操作。
  3. 窃取的凭据、通讯录、短信、定位与本地文件加密暂存本地队列；若受害设备离线或无法直连 C2，木马自动借助近场无线通道将加密数据包交由周边其他受感染设备多跳中继外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Manic 核心攻击能力与设备接管/离网回传框架概览](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-6e18b0ba40_40e97222.png)

---

### 真实样本静态逆向与代码对抗特征

* **双阶段加载与反分析对抗**：7月新版封装器引入更强的模拟器与插桩环境检测机制，并采用内存级 DEX 动态加载以规避静态扫描；植入体通过隐藏桌面图标及深度链接拉起维持隐蔽性，并借助后台任务调度、闹钟与无障碍/通知服务实现每 10–15 分钟周期性持久化驻留。
* **无障碍透明击键重放与语义分流**：在正版金融应用内通过局部透明覆盖层（`pinPadOverlay`）实现「截获—透传重放」闭环，避免仿冒界面引发用户警觉；锁屏端则以 `autoEnterPin` 复现已窃凭据或手势图案。
* **离网 Mesh 存储转发回传**：采集数据以 AES-GCM 加密入队，设备断网时依次探测 Wi-Fi Direct、Bluetooth RFCOMM 与 BLE GATT 邻近受感染节点，默认支持最多 4 跳存储转发至具备联网条件的网关设备再回传 C2。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Manic: Blend Between Android Banking Malware & Spyware Targeting Gov/eID, Military Messengers & UI-Classified Keylogging - ThreatFabric](https://www.threatfabric.com/blogs/manic-blend-between-banking-malware-and-spyware)
* [Manic：ネットワーク隔離を無力化する新種のハイブリッド型Android悪性ウェア - Constella Security Japan](https://constella-sec.jp/blog/hobokomo-securitynews/tips-1266)
* [Manic Malware Blends Mobile Banking Fraud & Spyware Capabilities via Accessibility Automation - Zimperium Mobile Threat Watch](https://zimperium.com/blog/mobile-threat-watch/manic-malware-blends-mobile-banking-fraud-and-spyware-capabilities)
