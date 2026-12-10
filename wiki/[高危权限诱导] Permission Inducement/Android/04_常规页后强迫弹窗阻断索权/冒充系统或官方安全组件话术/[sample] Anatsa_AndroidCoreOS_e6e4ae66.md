# [sample] Anatsa 仿冒 Android Core OS 叠加密钥双签与 31 份淘宝/支付宝噪声资产实样（`com.wetlkemty.bjauxqirv` / `e6e4ae66`）

* **攻击类型**：高危权限诱导 · Android 银行木马仿冒系统组件、高仿无障碍图文引导与金融登录覆盖劫持
* **活跃时间与地区**：2024-01-16（MalwareBazaar 捕获 `anatsa.apk`）· 波及欧美等多国银行与金融机构客户 · 样本大小 `3,680,903` 字节
* **涉事软件与样本**：
  * **伪装应用与包名**：`Android Core OS`（包名 `com.wetlkemty.bjauxqirv`，入口类 `com.wetlkemty.bjauxqirv.KAopneaoniAoiasM`，`targetSdk=28`）
  * **签名证书**：证书 1 为 `android@android.com` AOSP 公开测试密钥（`A4:0D:A8:0A...` / `META-INF/ANDROID.RSA`）；证书 2 为 `CN=np, L=南京, ST=江苏, C=中国` NP Manager 默认证书（`49:26:82:F8...`）
  * **恶意家族**：`Anatsa` / `TeaBot`
  * **高危组件与权限**：`res/xml/asclllservizio.xml` 无障碍配置；17 项权限含 `SYSTEM_ALERT_WINDOW`、`USE_FULL_SCREEN_INTENT`、`REQUEST_PASSWORD_COMPLEXITY`、`USE_BIOMETRIC`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`QUERY_ALL_PACKAGES`
  * **掩护噪声资产**：31 份源自淘宝逛逛/支付宝（`com.alipay.android.app`、`hk.alipay.wallet`、`dinamicx`）与芒果 TV（`mgtv.com`）的配置文件及 `assets/behavior.js`
  * **SHA-256**：`e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_TeaBot_e6e4ae665101_e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_TeaBot_e6e4ae665101ec3c.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒底层系统组件名伪装与加壳落地

* **行为序列与强迫交互**：
  1. 样本将自身显示名称伪装为操作系统底层组件 `Android Core OS`，并使用随机生成的包名 `com.wetlkemty.bjauxqirv` 掩护入口组件 `KAopneaoniAoiasM`。
  2. 攻击者在包内批量混入中国头部应用配置文件以稀释银行木马特征，并使用不受常规解析器支持的压缩方式对容器进行对抗处理。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：应用内高仿系统无障碍设置页与底部提示诱导授权

* **行为序列与强迫交互**：
  1. 启动后应用内渲染出标题为 `Android Core OS` 的高仿 Android 系统无障碍设置菜单，列举 `Recommended for you`、`TalkBack`、`Spoken assistance`、`Visibility enhancements`、`Hearing enhancements`、`Interaction and dexterity`、`Advanced settings` 与 `Installed apps` 等仿系统条目，使受害者误以为正在操作原生系统设置。
  2. 在仿制页面中，底部弹出红色高亮提示条（Tooltip）及半透明悬浮大号右箭头按钮，催促并引导用户点击前往系统真实页面启用无障碍权限。
  3. 进入真实系统 `Accessibility` 设置页后，在 `DOWNLOADED APPS` 列表下可见绿色安卓图标的 `Android Core OS` 处于关闭（`Off`）状态，同时其无障碍配置文件 `res/xml/asclllservizio.xml` 将 `description` 与 `label` 均设为零描述以减少暴露意图。
* **真实诱骗原话 / 界面文案**：

> **【应用内高仿系统无障碍页面诱导文案（真机实拍提取）】**
> * 页面标题及伪装菜单：`Android Core OS` / `Accessibility` / `Installed apps`
> * 引导文字与红色底部提示条：`"You need to enable Accessibility"` / `"Tooltip: You need enable Accessibility"`（“提示：你需要启用无障碍功能”）

![阶段 2 实景 1（本机实拍）：标题为 Android Core OS 的应用内仿系统无障碍设置页，列出 TalkBack 等仿原生条目，底部弹出红色提示“Tooltip: You need enable Accessibility”并悬浮圆形右箭头引导按钮](../../../../assets/samples/android/e6e4ae665101_emu_step1.png)

![阶段 2 实景 2（本机实拍）：跳转至真实系统 Accessibility 设置页，DOWNLOADED APPS 下显示 Android Core OS 为 Off 状态](../../../../assets/samples/android/e6e4ae665101_emu_step2.png)

#### 阶段 3：动态 DEX 加载与全手势控屏及金融覆盖窃密

* **行为序列与强迫交互**：
  1. 一旦受害者在无障碍详情页开启权限，`res/xml/asclllservizio.xml` 即生效，赋予木马窗口内容读取（`canRetrieveWindowContent=true`）与模拟手势（`canPerformGestures=true`）能力。
  2. 主 DEX 通过 `dynamic_dex_loader` 加载后续载荷，并结合 `keyguard_pin_check` 探测锁屏凭据、通过 `webview_js_interface` 与 `SYSTEM_ALERT_WINDOW` / `USE_FULL_SCREEN_INTENT` 触发金融应用登录覆盖层，以及利用 SMS 权限截获短信验证码配合同机自动化转账。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **家族硬指纹与无障碍配置（`res/xml/asclllservizio.xml`）**：
  * 延续 Anatsa / TeaBot 家族特征：入口类为 `com.wetlkemty.bjauxqirv.KAopneaoniAoiasM`，配置文件 `res/xml/asclllservizio.xml` 声明 `eventTypes=0xFFFFFFFF`、`flags=0x53`、`canRetrieveWindowContent=true`、`canPerformGestures=true`，且不设置 `description` 与 `label`。
  * DEX（1 个 `classes.dex`，总条目 173 个，`so_files` 为空）中命中 `dynamic_dex_loader`、`keyguard_pin_check` 与 `webview_js_interface`。
* **双签默认证书与压缩对抗**：
  * 样本携带有 `android@android.com` AOSP 公开测试密钥（`A4:0D:A8:0A...`，`META-INF/ANDROID.RSA`）与 `CN=np, L=南京, ST=江苏, C=中国` NP Manager 默认证书（`49:26:82:F8...`）指纹；同时由于 APK 条目采用了非标准支持的压缩方法（触发 `That compression method is not supported` 解析报错），可使部分自动化静态清单解析工具无法直接读取 `AndroidManifest.xml`。
* **31 份中文 App 噪声资产投毒掩护**：
  * 在 `assets/` 与 DEX 中批量塞入 31 份与银行木马业务无关的中文客户端配置与资源，包括 `assets/lc_video_edit_plugin_*.json`、`assets/dinamicx/native_logic_dependencies/dependencies.json`、淘宝逛逛/支付宝标识（`com.alipay.android.app`、`hk.alipay.wallet`、`dinamicx`）、芒果 TV（`mgtv.com`）以及 `assets/behavior.js`，旨在稀释欧美银行木马特征并干扰依赖资源/URL 特征的扫描引擎。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本篇基于本地归档实样实测分析；关联事件档案见同目录 `[事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构.md`）
* **真实下载样本**：
  * SHA-256：`e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_TeaBot_e6e4ae665101_e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_TeaBot_e6e4ae665101ec3c.apk`
