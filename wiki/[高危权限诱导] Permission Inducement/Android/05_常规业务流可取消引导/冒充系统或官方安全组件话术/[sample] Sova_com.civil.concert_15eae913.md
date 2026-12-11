# [sample] Sova（`com.civil.concert` / `15eae913`）假 Chrome 更新三步图文教学与 APK 签名块载荷隐藏窃密样本剖析

* **攻击类型**：Android 移动银行覆盖层木马 · APK Signing Block 42 隐藏载荷 + 假 Chrome 更新三步图文诱导 + 拒权死困循环
* **活跃时间与地区**：2023 年（样本捕获年份 `2023`） · 面向俄语及多语区投放（HTML 内嵌 Google Translate `pageLanguage:'ru'` 自动翻译脚本，界面默认展示英语引导页） · 原文未披露具体发案数量与涉案金额
* **涉事软件与样本**：外显应用与无障碍服务名称 `Chrome` / `Chrome services` | 包名 `com.civil.concert`（解密后内部组件命名 `com.tapston.burgerking.*`） | 大小 `4,976,443` 字节 | 所属恶意家族 `Sova` | 核心混淆入口 `PFuBnIfGmAcCqRcZmPfQcFdRjXxAnZdOeBfAfTtYhGoLoGi#attachBaseContext`、无障碍服务 `com.tapston.burgerking.service.AppAccessibilityService`、`OverlayService` | 高危权限：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES` 等 | SHA-256：`15eae9134dac9268cbf005c23299c88dd5c5176a240201da751691a543375360` | 本地样本归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_15eae9134dac9268.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：三重错配身份伪装与签名块载荷解密释放

* **行为序列与强迫交互**：
  1. 攻击者以随机双词包名 `com.civil.concert` 打包分发木马，安装后在桌面与系统服务列表中伪装为 `Chrome`（或 `Chrome services`），而内部实际解密运行的类命名沿用 `com.tapston.burgerking.*`（汉堡王应用外壳）。
  2. 为规避静态扫描，样本明文 DEX 中缺失核心银行木马逻辑，改由高度混淆的 Application 类 `PFuBnIfGmAcCqRcZmPfQcFdRjXxAnZdOeBfAfTtYhGoLoGi` 在 `attachBaseContext` 阶段从 APK Signing Block ID 42 中动态解密装载恶意载荷并激活引导界面。
* **真实诱骗原话 / 界面文案**：原文未披露安装前分发页面的具体引流话术。

#### 阶段 2：假 Chrome 更新引导页、12 张分步图文教学与拒权死困闭环

* **行为序列与强迫交互**：
  1. 载荷装载后直接启动 `AccessibilityGuideActivity`，加载本地明文资产 `assets/chrome.html` 或 `assets/unique.html`，向用户呈现“Chrome 浏览器已成功更新”的伪造欢迎页面，并给出 3 步开启系统无障碍的指令清单，同时顶部持续悬挂 `"Update app accesses / Enable access for \"Chrome\""` 通知横幅。
  2. 在 `unique.html` 分支中，界面展示 `"Get Accessibility"` 提示并提供 `View training` 按钮（通过 `ticker=7` 轮播 `assets/qidao/img_0.png` 至 `img_11.png` 共 12 张分步系统设置截图教学），底部仅保留单一绿色按钮 `Give rights`（绑定 `onclick="Android.finishInject();"`）将用户直接推入系统无障碍设置列表。
  3. 跳转系统无障碍列表与服务详情页后，木马的服务说明（`android:description`）刻意伪装为系统无障碍诊断工具，弱化权限风险感知。
  4. 真机实测表明，若用户在系统无障碍页点击拒绝授权并返回，应用在 +2.0 秒、+5.5 秒及 +10.5 秒后均会强制退回并死锁在 `AccessibilityGuideActivity` 诱导页面（`TRAPPED_ON_LURE_SCREEN`），不存在跳过或正常进入应用的降级路径。
* **真实诱骗原话 / 界面文案**：

> **【仿 Chrome 更新引导页（`assets/chrome.html` 与真机实拍）】**
> * `"Welcome to Chrome"`（欢迎使用 Chrome）
> * `"Browser updated successfully"`（浏览器已成功更新）
> * `"To use this application, click the \"Continue\" button and then enable Chrome services."`（要使用此应用，请点击“继续”按钮，然后启用 Chrome 服务。）
> * `"1 Open settings / 2 Select Accessibility / 3 Slide the switch to enable / CONTINUE"`（1 打开设置 / 2 选择无障碍 / 3 滑动开关以启用 / 继续）
>
> **【通知栏催权横幅（真机实拍）】**
> * `"Update app accesses"`（更新应用访问权限）
> * `"Enable access for \"Chrome\""`（为“Chrome”启用访问权限）
>
> **【图文教学引导分支（`assets/unique.html`）】**
> * `"To work correctly, your application requires Accessibility rights. See how to make them. / View training / Give rights"`（为使应用正常运行，您的应用需要无障碍权限。查看如何开启。/ 查看教程 / 授予权限）
>
> **【系统无障碍服务详情页伪装描述（真机实拍与 `res/xml/accessibilityservice.xml`）】**
> * `"Service allows Accessibility for Android to scan your device for accessibility issues."`（服务允许 Accessibility for Android 扫描您的设备以排查无障碍问题。）

![阶段 2 实景（本机实拍）：真机 UTG 8 帧流转图展示 `AccessibilityGuideActivity` 假 Chrome 更新引导、系统无障碍 `Chrome` 服务开启页（含合规扫描伪装描述）及拒权返回后持续困死在诱导页的过程](../../../../assets/samples/android/15eae9134dac_utg_storyboard.png)

![阶段 2 实景（本机实拍）：真机单帧高清画面展示顶部 `Update app accesses / Enable access for "Chrome"` 通知横幅叠加在 `Welcome to Chrome / Browser updated successfully` 三步引导页上方](../../../../assets/samples/android/15eae9134dac_raw_frame.png)

#### 阶段 3：全局窗口监听与手势自授权铺垫

* **行为序列与强迫交互**：
  1. 无障碍服务 `com.tapston.burgerking.service.AppAccessibilityService` 获权后，凭借 `canRetrieveWindowContent=true`、`canPerformGestures=true` 及 `typeAllMask` 全局事件监听能力，持续监控屏幕窗口内容与前后台应用切换。
  2. 结合 `BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 与 `REQUEST_INSTALL_PACKAGES` 等权限维持后台持久驻留与防卸载控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外界面话术。

#### 阶段 4：金融覆盖层注入与短信拦截收割

* **行为序列与强迫交互**：
  1. 通过内置 `OverlayService` 与无障碍窗口监控能力，在检测到目标金融应用切至前台时准备注入覆盖层界面窃取登录凭据。
  2. 利用 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE` 及 `READ_CONTACTS` 权限同步截取或转发短信动态验证码并外传通信录与凭据数据。
* **真实诱骗原话 / 界面文案**：原文未披露远端动态下发网银覆盖层页面的具体逐字文案。

---

### 真实样本静态逆向与代码对抗特征

* **DEX 体积与隐藏装载机制**：APK 总大小 `4,976,443` 字节，含 2 个未加壳 DEX（合计 `2,309,276` 字节）。核心业务逻辑 `com.tapston.burgerking.*` 未直接暴露于明文 DEX 中，而是由混淆类 `PFuBnIfGmAcCqRcZmPfQcFdRjXxAnZdOeBfAfTtYhGoLoGi#attachBaseContext` 从 APK Sig Block 42 中动态解密加载。
* **Manifest 与无障碍配置（`res/xml/accessibilityservice.xml`）**：声明 `AppAccessibilityService` 具备 `canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False` 及 `typeAllMask` 全局监听位；同步申请 `CALL_PHONE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN` 等权限。
* **本地 HTML/图文资产与多语适配**：包内保留 4 份 HTML/JS 资产及 12 张步进教程图片 `assets/qidao/img_0.png`–`img_11.png`。关键代码锚点包括 `assets/unique.html#L97-L101,L449`（通过 `Android.finishInject()` 跳转系统设置）和 `assets/chrome.html#L243`，并内嵌 Google Translate 脚本（`pageLanguage:'ru'`）实现按地区自动机翻适配；真机运行 `AccessibilityGuideActivity` 页面顶部亦残留长串 Base64 密文文本块。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部网页报告（本篇基于本地捕获样本静态逆向与真机动态实测归档，关联事件见 [Sova v5 防卸载 Cookie 窃取与勒索加密 Android 银行木马](<./[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md>)）。
* **真实下载样本**：
  * SHA-256：`15eae9134dac9268cbf005c23299c88dd5c5176a240201da751691a543375360`
  * 本地样本总库路径（APK 载荷）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_15eae9134dac9268.apk`
