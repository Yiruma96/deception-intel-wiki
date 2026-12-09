# [事件] Zimperium披露RatHat AI驱动安卓银行木马（2026-09）：SessionInstaller绕过受限设置、AI解析XML坐标模拟点击与ADB自启无障碍链

* **攻击类型**：高危权限诱导（Android 无障碍服务滥用 + 本地无线 ADB 自配对提权 + 金融覆盖层钓鱼 + 硬件级触控窃密）
* **活跃时间与地区**：2026 年 9 月披露（2026-09-16，Zimperium zLabs） · 全球范围（瞄准多国网银、加密钱包及微信、支付宝等支付应用；报告指出其 AI 提示词等线索关联疑似位于中国的威胁行为体，原文未披露具体感染规模与涉案金额）
* **涉事软件与样本**：恶意家族 `RatHat`；钓鱼下载域名 `kingbss.com`（伪装应用 `Nexus One`）；样本亦伪装流媒体应用（如 Disney+、ZEE5）并可通过动态别名切换为 `Chrome` 等桌面图标；核心架构由 Android 主控应用（无障碍核心 `SystemHelperService`）、伪装为原生库的 Go 本地提权代理 `liblocal-service.so` 及反向代理客户端 `libmedia_codec.so`（基于 `fatedier/frp`）组成；高危权限涵盖无障碍服务、通知监听、短信拦截、录屏（MediaProjection）、设备管理器及经本地 ADB 获取的 Shell 级权限；完整 IOC 索引托管于 Zimperium GitHub 仓库（`2026-09-RatHat`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工引流与多阶段侧载绕过受限设置

* **行为序列与强迫交互**：
  1. 攻击者经短信钓鱼（Smishing）、恶意广告及第三方论坛将受害者引流至仿冒下载门户（如 `kingbss.com` 上的 `Nexus One` 下载页），或伪装为知名流媒体应用（如 Disney+、ZEE5），诱导用户手动侧载 Dropper APK。
  2. Dropper 在内存中动态释放二阶段载荷，并调用原生 `SessionInstaller` 会话安装接口释出核心木马，借此绕过 Android 受限设置（Restricted Settings）对侧载应用启用无障碍服务的阻断；后续还可借动态组件别名将图标重塑为 `Chrome` 以隐蔽驻留。
* **真实诱骗原话 / 界面文案**：

> **【仿冒应用下载门户页面文案（图 1）】**
> * `"Nexus One"` / `"Lightning-fast Experience"`（闪电般体验） / `"Safe and Stable"`（安全稳定） / `"Download & Install Now"`（立即下载并安装）
> * `"Download Now"`（立即下载）
> * `"Tap the download button to auto-select an available mirror link"`（点击下载按钮自动选择可用镜像链接）
> * `"Why Choose Us? Super Fast Download / Easy to Use"`（为何选择我们？超快下载 / 易于使用）

![阶段 1 实景（报告原图）：kingbss.com 仿冒 Nexus One 下载门户界面，诱导受害者手动侧载恶意 APK](../../../../assets/report_screenshots/p1_perm/zimperium-com-898707a971_038fe77d.png)

#### 阶段 2：本地化网页话术诱导开启无障碍服务

* **行为序列与强迫交互**：
  1. 核心应用启动后加载本地化 HTML 诱导页（`svc_config.html`，由配置项 `pageStyleConfig` 控配），向受害者强行索取无障碍服务授权。
  2. 无障碍服务 `SystemHelperService` 获批后，立即接管整机界面自动化操控能力，成为后续提权与窃密的执行中枢。
* **真实诱骗原话 / 界面文案**：

> **【应用内无障碍诱导文案（原文摘引与转述）】**
> * `"due to network restrictions"`（“由于网络限制”——报告指出其在部分国家/地区宣称因网络受限需开启权限，并辅以金融利益诱饵诱导授权）

#### 阶段 3：无障碍自动启用无线调试与本地 ADB 自配对提权

* **行为序列与强迫交互**：
  1. `SystemHelperService` 利用合成点击自动进入系统设置，连续点击“版本号” 7 次解锁开发者选项，并开启无线调试（Wireless Debugging）。
  2. 木马从系统配对弹窗中抓取 6 位 Wi-Fi 配对码与动态端口（若缺失节点 ID 则遍历全页文本节点回退提取），随后调用内置本地 ADB 组件向本机守护进程完成自配对认证，突破应用沙箱取得 Shell 级执行上下文。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外欺诈文案（木马直接通过无障碍自动操作 Android 原生“Developer options”与“Wireless debugging”界面）。

![阶段 3 实景（报告原图）：木马借无障碍自动开启开发者选项与无线调试，并从“Pair with device”弹窗提取 6 位配对码及端口](../../../../assets/report_screenshots/p1_perm/zimperium-com-898707a971_26a4288a.png)

#### 阶段 4：AI 驱动界面操控、凭据覆盖窃取与硬件级触控录密

* **行为序列与强迫交互**：
  1. 借助本地 ADB Shell，木马在 `/data/local/tmp` 部署独立 Go 提权代理（`liblocal-service.so`）与反向代理客户端（`libmedia_codec.so`），配置电源休眠豁免并打通不受 NAT/防火墙限制的持久化远控隧道。
  2. 在界面交互控制上，木马将实时无障碍节点树序列化为 XML，交由外部生成式 AI 模型（报告架构图注为 `gemini-2.5-flash-lite`）动态解析目标元素中心坐标、还原屏幕原文及输出滚动导航指令，从而免硬编码适配多款银行与钱包应用。
  3. 凭据窃取采用三线协同：监测目标网银、加密钱包及微信、支付宝等支付应用并弹出高仿 WebView 覆盖页；联动短信接收与通知监听截获 2FA/OTP 及浏览器地址栏；借助 Shell 权限读取内核原始触控坐标并匹配多品牌按键布局映射（`locateValues.json`），绕过 `FLAG_SECURE`、定制安全键盘与锁屏防护还原 PIN 码及图案锁。
* **真实诱骗原话 / 界面文案**：原文未披露银行及支付覆盖页中的具体逐字文案（报告说明其按目标应用加载攻击者下发的仿冒登录 HTML 或内置支付 PIN 窃取界面）。

![阶段 4 实景（报告原图）：RatHat 整体架构与七阶段运作流，展示流媒体伪装侧载、无障碍提权、本地无线 ADB 自配对、AI 界面自动化与 FRP 反向隧道保活](../../../../assets/report_screenshots/p1_perm/zimperium-com-898707a971_86893646.png)

#### 阶段 5：卸载拦截与跨生命周期静默自愈

* **行为序列与强迫交互**：
  1. 当受害者尝试卸载恶意应用时，木马拦截卸载确认弹窗并叠加仿冒 Google Play 失败提示以中止卸载，必要时还可请求设备管理器权限增强阻挠。
  2. 即使主应用被彻底移除，独立驻留的本地提权代理仍不受应用生命周期制约，一旦检测到应用缺失即经 Shell 权限静默重装 APK 并自动恢复运行时权限与无障碍开关；主应用亦反向维持心跳巡检，双向确保持久化驻留。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 卸载拦截触发时，界面叠加仿冒 Google Play 风格的“操作失败”遮罩提示以取消卸载流程（原文未披露逐字文本）。

---

### 真实样本静态逆向与代码对抗特征

* **四层抗静态分析与运行期反调试**：结合 ZIP 容器标记篡改（利用系统解析器与逆向工具的解析差异）、61 MB 畸形 `AndroidManifest.xml` 未知块膨胀（Manifest Bomb 致静态分析超时）、DEX 无效伪指令投毒（阻碍反汇编且不影响 ART 执行）及双重字符串加密（StringFog 叠加字节交换异或）；运行期同时实施调试器状态、原生进程附着、可调试标记、系统属性、动态插桩框架及 Root/模拟器共六类环境检测。
* **三段式架构与双通道回传**：分离“Android 控制端 + Go 提权代理 + FRP 反向代理”职责；主应用通过 HMAC 认证的 HTTP/WebSocket 回传凭据与日志，提权代理则借助本地回环接口与反向隧道独立处理离线任务队列、电池白名单豁免、无弹窗屏幕监控、安全软件禁用及自更新。
* **分层输入窃密组件**：融合无障碍文本事件还原（`UniversalInputMonitor` 处理掩码密码字段）、主流浏览器地址栏采集（`KeystrokeCapture`）以及基于 Shell 级原始触控事件与机型键盘几何映射（`AdbTouchCapture`、`locateValues.json`）的硬件级密码重建能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [RatHat: AI-Powered Mobile Threat is Here for Your Credentials & Bank Accounts - Zimperium](https://zimperium.com/blog/rathat-ai-powered-mobile-threat-is-here-for-your-credentials-bank-accounts)
  * [RatHat IOC Repository - Zimperium GitHub](https://github.com/Zimperium/IOC/tree/master/2026-09-RatHat/)
* [AIセキュリティ短信 2026年10月号 - 日本 IPA](https://www.ipa.go.jp/digital/ai/security/rcu1hd0000007gji-att/2026-4_1016.pdf)
* [RatHat Android Trojan Uses AI for Automation - SecurityWeek（IPA 3.8 节引述一次信源）](https://www.securityweek.com/rathat-android-trojan-uses-ai-for-automation/)
