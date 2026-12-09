# [sample] BTMobRat_com.plitto.autoscroll.autoclicker_acab58e3（BTMobRat 2026 同源一阶段 Dropper：`com.plitto.autoscroll.autoclicker` 极简桩 DEX 与异形字伪装投递）

* **攻击类型**：移动银行木马 / 远控木马（RAT） × 一阶段 Dropper 侧载投递 × 跨文字异形字品牌混淆 × 极简桩 DEX 隐蔽加载
* **活跃时间与地区**：2026-12-02 06:34:53 首次捕获（MalwareBazaar 样本池） · 巴西及葡语区（样本标签含 `BR`，以流媒体应用 `Cine TV` 为伪装主题） · 单包定性指标：`15,581,522` 字节、350 个 ZIP 条目、`classes.dex` 仅 `5,160` 字节、`targetSdk=35`
* **涉事软件与样本**：伪装应用 `'сіⲛе тѵ'`（混用西里尔与科普特异形字冒充 `Cine TV`） · 原始样本文件名 `CineTv23_stage1_acab58e34b52.apk` · 包名 `com.plitto.autoscroll.autoclicker`（冒用自动连点器/滚屏工具包名） · 恶意家族 `BTMobRat`（标签 `apk, Banker, BR, BTMOB, BTMobRat, RAT, signed`） · 权限 `REQUEST_INSTALL_PACKAGES`、`BIND_VPN_SERVICE`、`BLUETOOTH`、`BLUETOOTH_ADMIN`、`MODIFY_AUDIO_SETTINGS`、`CHANGE_WIFI_MULTICAST_STATE`、`TRANSMIT_IR`、`VIBRATE` · SHA-256 `acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e` · 本地样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/BTMobRat_acab58e34b52_acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e.zip` · `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/BTMobRat_acab58e34b52853c.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：异形字流媒体壳与连点器包名伪装投递

* **行为序列与强迫交互**：
  1. 攻击者以 `CineTv23_stage1_acab58e34b52.apk` 形态向目标投放 BTMobRat 家族一阶段安装器，应用图标名称延续同源样本的跨文字混排写法 `'сіⲛе тѵ'`，在视觉上冒充流媒体软件 `Cine TV`。
  2. 包名复用看似良性的工具类命名 `com.plitto.autoscroll.autoclicker`，目标 SDK 设为 `targetSdk=35`（`minSdk=25`），静态完全不声明 `BIND_ACCESSIBILITY_SERVICE` 权限与无障碍 XML 配置文件，避免触发安装前的高危权限告警。
* **真实诱骗原话 / 界面文案**：

> **【一阶段应用跨文字同形字伪装标识】**
> * 桌面应用名称：`"сіⲛе тѵ"`（以西里尔与科普特异形字混排视觉冒充 `"Cine TV"`）

#### 阶段 2：冷启动触发安装组件与二阶段载荷释放

* **行为序列与强迫交互**：
  1. 受害者启动 `com.plitto.autoscroll.autoclicker.MainActivity` 后，一阶段极简桩代码（仅 `5,160` 字节）调用安装引导组件 `com.plitto.autoscroll.autoclicker.InstallActivity`。
  2. 依托清单中声明的 `android.permission.REQUEST_INSTALL_PACKAGES` 权限，程序从包内大容量加密数据文件（`assets/plitto`、`assets/plitto.dat`、`assets/189c5030.x`）解密或释放二阶段主控 APK，引导受害者批准未知来源安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：二阶段提权与无障碍/VPN 能力衔接准备

* **行为序列与强迫交互**：
  1. 该一阶段样本与同家族 `93bef013` 样本呈现高度同构的双阶段投递设计：一阶段包体本身仅保留极小桩 DEX 与 `BIND_VPN_SERVICE`、`REQUEST_INSTALL_PACKAGES` 等基础声明，不直接暴露无障碍服务与本地 HTML 覆盖层。
  2. 静态关键词扫描在一阶段包内命中 `accessibility`、`pin`、`overlay`、`security` 等语义字样，指示其与二阶段远控及覆盖层模块衔接，但具体诱导界面与权限请求弹窗均封装在加密载荷或二阶段释放包中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：加密远控与银行窃密能力边界

* **行为序列与强迫交互**：
  1. 静态包内未提取到明文外联 C2 URL、TRC-20 地址、WebView 本地 HTML 资产或 UI 密码框界面，亦未使用 Flutter（`libapp.so=False`）或 UniApp 框架。
  2. 恶意载荷主体加密存储于 `assets/plitto.dat`（`6,554,904` 字节）及 `assets/plitto`（`379,744` 字节）中，需在运行期解密或安装二阶段包后方可展开远控通信与银行窃密行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简桩 DEX 与加密资产分离结构**：
  * APK 总大小 `15,581,522` 字节，共 350 个 ZIP 条目，结构与同族 `93bef013` 几乎完全一致：唯一 `classes.dex` 仅 `5,160` 字节，真正负荷封装在 `assets/189c5030.x`（32 字节）、`assets/plitto`（379,744 字节）和 `assets/plitto.dat`（6,554,904 字节）中。
* **声明组件与权限面**：
  * 核心组件：`com.plitto.autoscroll.autoclicker.MainActivity`、`com.plitto.autoscroll.autoclicker.InstallActivity`。
  * 清单权限：`android.permission.REQUEST_INSTALL_PACKAGES`、`android.permission.BIND_VPN_SERVICE`、`android.permission.BLUETOOTH`、`android.permission.BLUETOOTH_ADMIN`、`android.permission.MODIFY_AUDIO_SETTINGS`、`android.permission.CHANGE_WIFI_MULTICAST_STATE`、`android.permission.TRANSMIT_IR`、`android.permission.VIBRATE`。
  * 未注册无障碍服务（`BIND_ACCESSIBILITY_SERVICE` 缺失，无障碍 XML 配置文件无），无内置 WebView HTML 资产。
* **静态语义锚点**：
  * 明文字符串检索命中 `accessibility`、`pin`、`overlay`、`security`；未提取到明文外联 URL（外联地址加密存储）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar Sample Entry: acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e](https://bazaar.abuse.ch/sample/acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e)
* **真实下载样本**：
  * MalwareBazaar 链接：[https://bazaar.abuse.ch/sample/acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e/](https://bazaar.abuse.ch/sample/acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e)
  * SHA-256：`acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e`
  * 本地样本总库（加密归档包，密码 `infected`）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/BTMobRat_acab58e34b52_acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e.zip`
  * 本地样本总库（解包 APK）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/BTMobRat_acab58e34b52853c.apk`
