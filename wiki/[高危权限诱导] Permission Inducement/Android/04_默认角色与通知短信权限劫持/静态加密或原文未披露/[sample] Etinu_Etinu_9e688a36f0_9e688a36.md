# [sample] Etinu 家族假照片编辑器借加密二阶段 DEX 与屏蔽返回键透明容器投递无障碍及通知窃取载荷案（Picture Editor / 9e688a36）

* **攻击类型**：高危权限诱导 · 加密二阶段载荷（`assets/settings.bin`）动态投递 + 屏蔽返回键透明诱导容器 + 常驻通知监听（`NotificationListenerService`）
* **活跃时间与地区**：2021 年（McAfee Labs 披露的 Google Play 欺诈计费恶意软件家族 Etinu / MalRadar `MR_029`，同池样本数 4；具体受害地区与感染量见 McAfee 母报告）
* **涉事软件与样本**：伪装应用 `Picture Editor`（图片编辑器）；包名 `com.ce1ab3.app.photo.editor`；恶意家族 `Etinu`；远端控制/载荷更新端点 `http://d3481mqckui2d7.cloudfront.net`；关键权限与组件：`CAMERA`、照片与媒体存储访问、`NotificationListenerService`（`p0a1f9a79.pb05c7c01.p1e8c0249.pb01661d3`）、加密二阶段 DEX `assets/settings.bin`（`539,248` 字节）；SHA-256 `9e688a36f02dd1b1a9ae4a5c94c1335b14d1b0b1c8901ec8c986b4390e95e760`；样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Etinu_9e688a36f02dd1b1.apk`（原归档本地路径 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Etinu__9e688a36f0.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：图片编辑器外壳冷启动与媒体权限获取

* **行为序列与强迫交互**：
  1. 受害者点击桌面图标冷启动 `com.ce1ab3.app.editor.photo.android.activities.SplashActivity`（`MAIN`/`LAUNCHER`，竖屏），应用展示白色启动页、粉色圆形相机图标、`"Picture Editor"` 应用名及粉色 `"START"` 按钮。
  2. 点击启动后进入图像编辑外壳界面，应用在暗化人像编辑背景上弹出系统媒体存储授权框 `"Allow Picture Editor to access photos, media, and files on your device?"`，以正常图片编辑业务为掩护索取文件与 `CAMERA` 权限。
* **真实诱骗原话 / 界面文案**：

> **【启动页与首层权限请求弹窗】**
> * `"Picture Editor"` / `"START"`（直译：图片编辑器 / 开始）
> * `"Allow Picture Editor to access photos, media, and files on your device?"`（直译：允许“Picture Editor”访问您设备上的照片、媒体内容和文件吗？）

![阶段 1 实景（本机实拍）：应用启动页显示粉色圆形相机图标、“Picture Editor”应用名及粉色 START 按钮](../../../../assets/samples/android/9e688a36f02d_emu_step1.png)

![阶段 1 实景（本机实拍）：暗化人像图片选择背景上弹出系统权限弹窗“Allow Picture Editor to access photos, media, and files on your device?”](../../../../assets/samples/android/9e688a36f02d_emu_step2.png)

#### 阶段 2：环境探测与加密二阶段 DEX 运行期解密加载

* **行为序列与强迫交互**：
  1. 后台初始化模块读取 `Settings.Secure` 中的 `enabled_accessibility_services`、`accessibility_enabled`、`touch_exploration_enabled` 以探测无障碍授权状态，并检测 `goldfish,vbox`、`ranchu,generic,vbox`、`Genymotion`、`Android SDK built for x86` 等模拟器特征。
  2. 静态单例 `p718dd98a.m63cbeb3a()` 读取 `assets/settings.bin`（`539,248` 字节），经绑定包名的算法 `h.W0(byteArray, packageName.getBytes())` 解密并写盘为私有目录 `loader.dex`，随即反射调用 `dalvik.system.DexClassLoader` 动态加载并执行 `com.unite.loader.utils.LoaderExternalClass.init(...)`，支持经 `http://d3481mqckui2d7.cloudfront.net` 远端热更新二阶段逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（解密与动态加载在后台静默完成）。

#### 阶段 3：屏蔽返回键透明容器渲染云控引导并驱动跳转

* **行为序列与强迫交互**：
  1. 解密后的二阶段载荷经反射按类名拉起 `p0a1f9a79.pb05c7c01.p1e8c0249.pffdfd40f`（配置 `Theme.AppCompat.Translucent.NoTitleBar`、`singleInstance`、`excludeFromRecents`、`finishOnTaskLaunch=false`），由 `settings.bin` 运行期填充并渲染诱导界面。
  2. `pffdfd40f#onBackPressed()` 方法体为空实现，直接屏蔽系统返回键退出；同时二阶段载荷通过反射 `Method.invoke` 在运行期触发系统设置页跳转。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全部引导文案与页面流转加密存放于 `assets/settings.bin` 或由 `http://d3481mqckui2d7.cloudfront.net` 远端下发，静态不可读）。

#### 阶段 4：常驻通知监听窃取验证码与推送回传

* **行为序列与强迫交互**：
  1. Manifest 静态注册的通知监听服务 `p0a1f9a79.pb05c7c01.p1e8c0249.pb01661d3`（继承 `NotificationListenerService`）常驻后台运行，不主动产生可见界面。
  2. 每当设备收到新通知，`onNotificationPosted(StatusBarNotification)` 立即捕获整条通知对象（含短信验证码与各类应用推送）并通过 `p718dd98a.mf638b3b7` 反射转发至二阶段载荷，支撑后续欺诈计费或账号劫持。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（后台静默读取通知）。

---

### 真实样本静态逆向与代码对抗特征

* **Manifest 与投递骨架**：Manifest 未静态声明 `BIND_ACCESSIBILITY_SERVICE` 或 `AccessibilityService` 子类，全包一期 DEX 中亦无 `ACTION_ACCESSIBILITY_SETTINGS` 或 `ACTION_APPLICATION_DETAILS_SETTINGS` 明文字面量；但静态注册了通知监听服务 `pb01661d3` 及半透明引导容器 `pffdfd40f`（`Theme.AppCompat.Translucent.NoTitleBar` + `singleInstance` + `excludeFromRecents` + `finishOnTaskLaunch=false` + 空实现 `onBackPressed()`）。
* **二阶段加密载荷与字符串加密**：核心逻辑藏于 `assets/settings.bin`（`539,248` 字节，无标准文件头），由 `p718dd98a.m63cbeb3a()` 解密释放 `loader.dex` 后经 `DexClassLoader` 反射加载 `com.unite.loader.utils.LoaderExternalClass#init`。全包敏感类名、方法名与 URL 均以 AES/CBC/PKCS5Padding 及硬编码密钥/IV `QjwTgBdrbrWTELsO` 加密后 Base64 存储，运行期由 `pc6b2688e.m250ed32b` 解密还原（如 `http://d3481mqckui2d7.cloudfront.net`、`settings.bin`、`loader.dex`、`dalvik.system.DexClassLoader`、`onNotificationPosted`）。
* **混淆与反分析特征**：业务类名统一混淆为 `p0a1f9a79.pb05c7c01.p1e8c0249.pXXXXXXX`；Activity 与服务内塞入大量随机名 `meta-data` 干扰分析（如 `NYsFYKBdcWGocGRX=zyKtIQbCDtDufXZP`）；`d.c.a.e.b0#<init>`（AppsFlyer SDK）读取模拟器特征串与 `Settings.Secure` 无障碍状态标志供运行期判定环境。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [McAfee Labs: Clever Billing Fraud Applications on Google Play — Etinu](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/clever-billing-fraud-applications-on-google-play-etinu)
  * 逆向解密提取远端载荷更新地址：[http://d3481mqckui2d7.cloudfront.net](http://d3481mqckui2d7.cloudfront.net)
* **真实下载样本**：
  * 样本 SHA-256：`9e688a36f02dd1b1a9ae4a5c94c1335b14d1b0b1c8901ec8c986b4390e95e760`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Etinu_9e688a36f02dd1b1.apk`
  * 原归档本地实体路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Etinu__9e688a36f0.apk`
