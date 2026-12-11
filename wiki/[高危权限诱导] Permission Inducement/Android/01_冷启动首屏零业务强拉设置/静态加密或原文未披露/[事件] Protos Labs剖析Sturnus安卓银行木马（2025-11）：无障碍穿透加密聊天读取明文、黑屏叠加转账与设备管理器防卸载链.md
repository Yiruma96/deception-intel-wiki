# [事件] Protos Labs剖析Sturnus安卓银行木马（2025-11）：无障碍穿透加密聊天读取明文、黑屏叠加转账与设备管理器防卸载链

* **攻击类型**：高危权限诱导（侧载银行木马 · 无障碍服务穿透加密聊天读取明文 · WebView 覆盖钓鱼 · 黑屏遮罩 VNC 盗刷 · 设备管理器防卸载）
* **活跃时间与地区**：2025 年 11 月 20 日首见厂商披露，2025 年 11 月 22 日 Protos Labs 发布情报报告 · 主要针对南欧与中欧地区移动银行用户 · 当前处于低容量早期测试与定向调优阶段（配备面向当地金融机构的区域化覆盖模板）
* **涉事软件与样本**：恶意家族 `Sturnus`（TrendMicro 检出 `TrojanSpy.AndroidOS.STURNUS.A`）；伪装应用及包名为 `com.klivkfbky.izaybebnx`（伪装 `"Google Chrome"`）与 `com.uvxuthoq.noscjahae`（标签 `"Preemix Box"`）；已核验样本 SHA-256 为 `0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d`（VirusTotal 约 24 款引擎报毒；另含厂商披露待取样哈希 `045a15df1121ec2a6387ba15ae72f8e658c52af852405890d989623cf7f6b0e5`）；C2 域名 `amoled.multicoloredhdrsupport[.]xyz`（`89.110.95.112`）与 `walnut.almondcollections[.]com`（`62.113.117.31`，归属俄罗斯莫斯科 `AS48282 / Hosting technology LTD`）；高危权限为 Android 无障碍服务（Accessibility Service）、设备管理器（Device Administrator）及悬浮窗/WebView 覆盖能力

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒浏览器与工具应用侧载投递

* **行为序列与强迫交互**：
  1. 攻击者绕过 Google Play，通过恶意广告或侧载渠道分发伪装成 `"Google Chrome"` 与 `"Preemix Box"` 等合法应用的恶意 APK。
  2. 受害者手动完成侧载安装并首次启动后，应用即刻拉起后台服务并隐藏桌面启动器图标，降低用户后续察觉与手动定位卸载的概率。
* **真实诱骗原话 / 界面文案**：

> **【伪装应用名称与标签】**
> * `"Google Chrome"`（包名 `com.klivkfbky.izaybebnx`）
> * `"Preemix Box"`（包名 `com.uvxuthoq.noscjahae`）

#### 阶段 2：索取无障碍服务与设备管理器双重高危权限

* **行为序列与强迫交互**：
  1. 恶意应用启动后迅速向用户请求 Android 无障碍服务（Accessibility Service）权限，获取全局窗口内容读取、击键记录及模拟点击/输入能力。
  2. 同步诱导用户激活设备管理器（Device Administrator）权限，以锁止卸载入口并加固设备控制权，并注册开机广播确保重启自启。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：无障碍穿透加密通讯明文与 WebView 金融覆盖窃密

* **行为序列与强迫交互**：
  1. **绕过端到端加密读取明文**：借助无障碍事件直接监听屏幕渲染后的 UI 文本与输入变更，在设备本地读取加密即时通讯应用解密呈现的聊天明文内容与敏感信息。
  2. **区域化金融覆盖钓鱼**：监测已安装应用列表，在受害者打开目标银行或通讯应用时，从本地覆盖目录加载带 JavaScript 桥接的 WebView 仿冒登录页，诱骗输入账号凭据。
  3. **环境画像与反分析检测**：同步收集机型、系统补丁级别、SELinux/ADB 调试状态、SIM 卡变动及模拟器特征，规避沙箱分析。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：黑屏遮罩掩护实时 VNC 远控盗刷

* **行为序列与强迫交互**：
  1. 攻击者通过加密 HTTPS/WebSocket（WSS）通道建立类 VNC 实时远控会话，结合像素流截屏与无障碍 UI 树交互（点击、输入、解锁 PIN 等）操控受害设备。
  2. 发起欺诈转账期间，木马通过全屏黑屏遮罩或伪装覆盖层完全隐蔽真实操作画面，使受害者无法察觉后台正在进行的金融交易。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：设备管理器锁止与无障碍自动跳离防卸载

* **行为序列与强迫交互**：
  1. 当受害者或处置人员进入系统设置尝试撤销设备管理器权限或卸载应用时，Sturnus 依托无障碍自动化监测设置界面，程序化触发返回/跳转操作强制离开撤销页面。
  2. 在常规卸载与强行停止失效的场景下，若难以撤销设备管理器权限，受感染设备往往需通过恢复出厂设置或重刷系统完成彻底清除。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **多层混淆与原生组件**：VirusTotal 对已核验样本（`0cf970d2...`）的静态标签显示其包含内嵌 ELF 二进制组件、电话模块、Java 反射调用与代码混淆，用于增加静态逆向与签名查杀难度。
* **加密通信与 WebView 覆盖机制**：据原始技术报告（ThreatFabric，Protos Labs 标注为中等置信度待原包字节级复核），样本采用 HTTPS 注册并基于 RSA 密钥交换与 AES-CBC 加密承载 HTTPS/WSS C2 信道；覆盖钓鱼通过在应用私有目录落地 HTML 模板并结合 WebView `addJavascriptInterface` 捕获表单输入。
* **高阶战术归类**：核心行为聚焦于权限提升与防御规避（Privilege Escalation / Defense Evasion）、凭据窃取（Credential Access）及远程控制与数据外传（Command and Control / Exfiltration）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Sturnus Android Banking Trojan: Analysis, IOCs, & Mitigation - Protos Labs](https://www.protoslabs.io/resources/threat-intelligence-report-sturnus-android-banking-trojan)
* [Bitdefender Protects Against the New Sturnus Android Trojan - Bitdefender](https://www.bitdefender.com/consumer/support/answer/123184)
