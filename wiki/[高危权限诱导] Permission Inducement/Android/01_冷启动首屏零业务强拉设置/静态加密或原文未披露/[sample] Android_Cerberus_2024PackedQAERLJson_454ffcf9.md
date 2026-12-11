# [sample] 2024年 Cerberus 加密载荷实样：伪装 Chrome 零描述无障碍与伪 JSON 资产 qAERL.json 反射装载

* **攻击类型**：Android 银行木马 / 无障碍权限诱导与加密二阶段载荷反射加载
* **活跃时间与地区**：2024 年捕获（MalwareBazaar 2022–2026 样本池）；无障碍服务与应用名称均冒充英文 `Chrome`，包内混杂中文第三方 SDK 残留网页；具体感染量、地区分布与涉案金额未披露。
* **涉事软件与样本**：
  * **恶意家族**：`Cerberus`
  * **伪装身份**：桌面显示名与无障碍服务名均冒充 `Chrome`（Google Chrome 浏览器）
  * **包名与版本**：`crack.base.hawk`（`versionName=1.0`、`versionCode=1`、`targetSdk=29`）
  * **签名证书主题**：泄露的 AOSP 测试密钥（`Email: android@android.com, CN=Android, OU=Android, O=Android, L=Mountain View, ST=California`）
  * **关键加密载荷与组件**：`assets/qAERL.json`（677 KB 高熵二进制载荷，非明文 JSON）；无障碍服务类 `supreme.fee.merit.oxehxewpkoyayan`；设备管理器接收器 `supreme.fee.merit.kmzdy`
  * **高危权限与能力位**：`AndroidManifest.xml` 实测声明 29 项权限（核心权限摘要记为 20 项），含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`，并声明 `android.app.role.SMS` 角色；无障碍配置声明 `canRetrieveWindowContent=true`、`flagReportViewIds`、`typeWindowContentChanged|typeWindowStateChanged`，全局通配监听
  * **文件体积与哈希**：APK 体积 `3,611,460` 字节（宿主 `classes.dex` 大小为 `4,533,320` 字节）；APK SHA-256：`454ffcf9ef438d5d3eee894d0b2f21326935857da76d5720a8dc0eeda8280f59`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_454ffcf9ef438d5d.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充 Chrome 侧载投递与宿主 Application 劫持启动

* **行为序列与强迫交互**：
  1. 攻击者将桌面显示名设为空壳 `Chrome` 并使用泄露的 AOSP 测试密钥重签打包，包名却为无关联的 `crack.base.hawk`，通过非官方渠道侧载投递。
  2. 用户点击桌面图标启动入口 `supreme.fee.merit.uktwfcvalo`（`MAIN`/`LAUNCHER`）前，系统首先回调宿主 `Application` 类 `crack.base.hawk.WPlHpDgOdIaFgTz.attachBaseContext()`。
  3. 宿主在 `attachBaseContext()` 阶段即调用解密与加载器，从 `assets/qAERL.json` 动态解密二阶段载荷，利用反射替换 `Application` 上下文并完成内存类装载，接管后续全部界面与行为控制权。
* **真实诱骗原话 / 界面文案**：

> **【桌面启动器应用名称】**
> * `"Chrome"`（冒充 Google Chrome 浏览器）

#### 阶段 2：无界面隐形中转与二阶段诱导页面加载

* **行为序列与强迫交互**：
  1. Manifest 中预置多枚无标题、无界面的隐形中转 Activity（`tjzreoxto` 设 `label=""`、`Theme.NoDisplay`、`excludeFromRecents`；`axdimtlo`、`tukwybhoegzlkxj` 设 `label=""`、`noHistory`/`NoDisplay`），用于在后台静默转发跳转，避免用户在最近任务列表中察觉异常。
  2. 样本随包内嵌 15 份静态 HTML/JS 文件（`assets/doc/*.htm` 等第三方 SDK 残留页面，如微信「连Wi-Fi使用帮助」静态说明页）与大量 `tiles_*` / `.png` / `.plist` 资源混淆静态检测视野，真正的权限诱导窗口、弹窗或 WebView 引导文案完全由解密后的 `qAERL.json` 在运行期动态渲染（静态审计未解密 `qAERL.json` 内容）。
* **真实诱骗原话 / 界面文案**：诱导界面文案完全隐藏于加密载荷 `assets/qAERL.json` 中，静态未明文还原（包内明文 `assets/doc/*.htm` 为第三方 SDK 残留，非无障碍诱导文案）。

![阶段 2 实景（本样本包内实提静态资源 · SHA-256 前缀 `454ffcf9ef43`）：APK 内嵌的第三方 SDK 静态残留网页「微信连Wi-Fi使用帮助」，用于混杂包内 HTML 资产；本样本真正用于诱导无障碍权限的界面载荷则加密隐藏于 `assets/qAERL.json` 中](../../../../assets/samples/android/454ffcf9ef43_apk_webview_overlay.png)

#### 阶段 3：跳转系统无障碍设置页并隐藏用途说明

* **行为序列与强迫交互**：
  1. 二阶段载荷在运行期驱动跳转系统 `android.settings.ACCESSIBILITY_SETTINGS`（或结合后台保活/顶部通知跨窗压栈催权）。
  2. 在系统「无障碍 → 已下载的服务」列表中，恶意无障碍服务 `supreme.fee.merit.oxehxewpkoyayan` 显示名称同样伪装为 `Chrome`。
  3. 其服务配置 `res/xml/bgebtkpacvv.xml` 彻底省略 `android:description` 字段，导致系统授权界面不显示任何服务用途说明，弱化用户对「读屏与界面内容获取」高危能力的警觉。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表伪装条目】**
> * `"Chrome"`（系统无障碍列表项显示名称，且 `android:description` 为空）

![阶段 3 实景（同行为序列跨窗催权态参照）：Android 系统无障碍列表与后台运行授权页并发叠加顶部通知卡片（`Update / Attention required`）的典型催权诱导界面参照](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：获权后全局读屏与设备管理器防卸载对抗

* **行为序列与强迫交互**：
  1. 一旦受害者启用无障碍服务 `Chrome`，`res/xml/bgebtkpacvv.xml` 声明的 `canRetrieveWindowContent="true"` 与 `flagReportViewIds` 立即生效，通过监听 `typeWindowContentChanged|typeWindowStateChanged` 事件读取任意前台应用的窗口文本与控件 ID。
  2. 同时，Manifest 已注册高优先级设备管理器接收器 `supreme.fee.merit.kmzdy`（`BIND_DEVICE_ADMIN`，`priority=136`，监听 `DEVICE_ADMIN_DISABLED` 与 `DISABLE_REQUESTED`）、通知监听服务（`NotificationListenerService`）及短信/开机广播接收器（`BOOT_COMPLETED` / `SMS_RECEIVED`，`priority=993`），配合短信默认角色声明实施短信验证码拦截、开机自启与防卸载对抗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **伪 JSON 加密载荷与宿主 Application 替换**：
  * 宿主 APK 的 `classes.dex`（4.5 MB）中 `supreme.fee.merit`、`oxehxewpkoyayan`、`AccessibilityService` 字符零命中——Manifest 声明的核心恶意组件全数不在宿主 DEX 中，而是密封于 `677 KB` 的高熵二进制文件 `assets/qAERL.json`（首字节为 `DA FF 23 1A…`）。
  * 启动阶段由 `crack.base.hawk.WPlHpDgOdIaFgTz.attachBaseContext()` 先后调用 `GNaYjTfEkItFqJl.magicdutch()` 与 `DZzAiUuToMtEoLqHeLtRpMrKuLnXpCiSpItTnJoPeCxRmOe.littleriot()`（利用 `Class.forName`、`getDeclaredField`、`setAccessible` 与 `WeakReference` 操作底层类加载字段），最终通过 `PHoXaTbQyEqWqXiMlWeAjTjLd.obtainfew()` 实例化二阶段 `Application` 并复制 `getApplicationContext()` 完成内存接管。
* **隐形 Activity 群与随机化命名对抗**：
  * 核心组件类名全部随机字符化（如 `oxehxewpkoyayan`、`uktwfcvalo`、`tjzreoxto`、`axdimtlo`、`tukwybhoegzlkxj`、`kmzdy`），并组合 `label=""`、`Theme.NoDisplay`、`excludeFromRecents` 与 `noHistory` 隐匿交互足迹。
* **零描述无障碍配置与多重持久化通道**：
  * `res/xml/bgebtkpacvv.xml` 配置全局通配事件监听（`typeWindowContentChanged|typeWindowStateChanged`）、`canRetrieveWindowContent="true"` 与 `flagReportViewIds`，未提供 `android:description`。
  * 同步声明 `BIND_DEVICE_ADMIN`（`priority=136`）、`SMS_RECEIVED`/`BOOT_COMPLETED`（`priority=993`）、`NotificationListenerService` 及多个 `exported=true` 服务形成持久化驻留与卸载阻断通道。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于本地落盘实样静态逆向的独立样本档案，无外部独立网页报告。
* **真实下载样本**：
  * MalwareBazaar 2022–2026 样本池归档（2024 年捕获），SHA-256：`454ffcf9ef438d5d3eee894d0b2f21326935857da76d5720a8dc0eeda8280f59`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_454ffcf9ef438d5d.apk`
  * 本地原始样本库：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Cerberus__454ffcf9ef.apk`
