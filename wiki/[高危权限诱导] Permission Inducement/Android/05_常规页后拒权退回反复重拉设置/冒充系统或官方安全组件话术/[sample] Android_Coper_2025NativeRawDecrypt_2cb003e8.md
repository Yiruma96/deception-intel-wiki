# [sample] Android_Coper_2025NativeRawDecrypt_2cb003e8（2025 Coper 原生 SO 解密 raw 加密 DEX：仿冒 Google Chrome 土耳其语无障碍诱导与全量随机组件名实样）

* **攻击类型**：Android 移动银行木马（`Coper`）· 原生库动态解壳加载 + 仿冒合法浏览器身份诱导授予通话/短信权限与无障碍服务
* **活跃时间与地区**：2025 年 · 面向土耳其语用户定向投放（无障碍服务说明采用土耳其语文案）· 在野单包实样分析，未披露感染规模与涉案金额
* **涉事软件与样本**：
  * **伪装应用与品牌**：`Google Chrome`（桌面图标与无障碍服务名称均设为 `Google Chrome`；动态运行期间亦曾拉起伪装或引导页 `Google Calendar` 欢迎界面）
  * **恶意家族与包名**：`Coper` · 包名 `com.trybirdpene`（`targetSdk=30`，APK 体积 `521,323` 字节，含 17 个包内条目）
  * **签名证书**：`CN=Android Debug, OU=Android, O=Unknown, L=Unknown, ST=Unknown, C=US`
  * **核心载荷与原生库**：一阶段 `classes.dex`（`2,804` 字节、8 个类）；4 套 ABI 原生共享库 `lib/{arm64-v8a,armeabi-v7a,x86,x86_64}/libfGzsoGwEb.so`；加密二阶段载荷 `res/raw/jtldryhvhihtez`（`458,976` 字节高熵密文）
  * **声明高危权限（共 29 项）**：`BIND_ACCESSIBILITY_SERVICE`（`AccessibilityService`）、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`BROADCAST_SMS`、`CALL_PHONE`、`READ_PHONE_STATE`、`QUERY_ALL_PACKAGES`、`WRITE_SETTINGS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
  * **样本 SHA-256**：`2cb003e84f12842e0b9b69187cf7e8287906882d2a37fe58751c72688d896c67`（样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_2cb003e84f12842e.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装侧载与冷启动原生解壳

* **行为序列与强迫交互**：
  1. 样本以 `Google Chrome` 为桌面应用名诱导用户安装，但其真实包名 `com.trybirdpene` 与谷歌官方应用毫无关联，且使用通用调试证书 `CN=Android Debug` 签发。
  2. 用户点击桌面 `Google Chrome` 图标触发启动入口 `com.trybirdpene.p067f`（透明无标题栏主题 `Theme.AppCompat.Transparent.NoActionBar`，且设置 `excludeFromRecents=true` 隐藏最近任务痕迹）后，壳 `Application` 类 `com.trybirdpene.iQPPmZmhqZ` 在 `attachBaseContext` 中立即调用 `libfGzsoGwEb.so` 的原生方法 `CPzXoNA`，从 `res/raw/jtldryhvhihtez` 运行时解密 458,976 字节二阶段 DEX，并通过 `DexClassLoader` 反射注入 `ApplicationInj` 接管后续界面与交互流程；一阶段不提供任何取消或跳过入口。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用名与伪装标识】**
> * `"Google Chrome"`（谷歌浏览器；一阶段桌面图标显示名称，真实诱导交互界面由解密后的二阶段 DEX 动态渲染）

#### 阶段 2：连续索取通话与短信高危权限及通知栏置顶催促

* **行为序列与强迫交互**：
  1. 二阶段载荷接管运行后，在 `GrantPermissionsActi` 流程中冒用 `Google Chrome` 身份连续触发系统运行时权限弹窗，依次向用户索要“拨打和管理通话”与“发送和查看短信”高危权限。
  2. 完成前置权限请求后，木马随即在系统顶部状态栏与通知栏持久投递伪装为 `Google Chrome` 的土耳其语横幅通知，诱导用户点击跳转；即使切换至桌面或后续 `WhatsNewFullScreen`（展示 `Google Calendar` 欢迎页）界面，该恶意通知横幅仍持续置顶停留。
* **真实诱骗原话 / 界面文案**：

> **【真机动态运行捕获之冒名系统权限弹窗原话】**
> * `"Allow Google Chrome to make and manage phone calls?"`（允许 Google Chrome 拨打和管理电话吗？——按钮：`Allow` / `Deny`）
> * `"Allow Google Chrome to send and view SMS messages?"`（允许 Google Chrome 发送和查看短信吗？——按钮：`Allow` / `Deny`）
>
> **【真机动态运行捕获之伪装置顶通知横幅原话】**
> * `"Google Chrome"` / `"Servisi etkinleştirin"`（Google Chrome / 请启用服务）

![阶段 2-3 实景（本机实拍）：Coper 实样 2cb003e84f12 动态运行 UTG 8 帧流转（第 1-2 帧连续弹窗请求 Chrome 通话与短信权限 → 第 3-4 帧桌面与 Google Calendar 欢迎页顶部持久置顶土耳其语「Servisi etkinleştirin / Google Chrome」通知横幅 → 第 5-8 帧进入 p084d「Enable Accessibility Service」分步引导页并带「Open Settings」按钮及底部土耳其语提示）](../../../../assets/samples/android/2cb003e84f12_utg_storyboard.png)

#### 阶段 3：端内分步无障碍引导与系统列表伪装诱开

* **行为序列与强迫交互**：
  1. 用户点击通知横幅或被拉起进入引导页面 `p084d` 后，应用展示分步无障碍激活指引，明确要求用户在系统设置中查找名为 `Google Chrome` 的服务条目并将其开关拨至开启状态，下方仅提供单一正向按钮 `Open Settings`（无取消或跳过选项），底部同步弹出土耳其语提示条催促启用。
  2. 跳转至 Android 系统“无障碍 → 已下载的服务”页面后，由于该样本无障碍服务 `com.trybirdpene.p084t` 的 `android:label` 直接复用 `@string/a`（`"Google Chrome"`），系统列表中整条服务项被伪装成 `Google Chrome`，下方描述则以土耳其语写明启用指令（原文存在 `Servisileri` 拼写偏差）。
  3. 动态运行期间观测到该引导页在未获权状态下反复重复呈现，并伴随向 `p098p`、`p067f`、`p054t` 等混淆组件的跳转循环，持续施压直至用户完成无障碍授权。
* **真实诱骗原话 / 界面文案**：

> **【真机动态运行捕获之端内无障碍引导页与底部催促条原话】**
> * `"Enable Accessibility Service"` / `"• Find 'Google Chrome'"` / `"• Set switch ON"` / `"Open Settings"`（启用无障碍服务 / • 找到“Google Chrome” / • 将开关设为开启 / 打开设置）
> * `"Lütfen Google Chrome ayarını etkinleştirin"`（请启用 Google Chrome 设置）
>
> **【系统无障碍服务列表伪装条目与描述原话】**
> * `"Google Chrome"` / `"Erişebilirlik Servisileri Etkinleştirme"`（Google Chrome / 启用无障碍服务；其中 `Servisileri` 为样本原拼写）

#### 阶段 4：全局屏幕接管、短信劫持与设备管理防卸载

* **行为序列与强迫交互**：
  1. 一旦用户开启名为 `Google Chrome` 的无障碍服务 `com.trybirdpene.p084t`，系统即通过 `BIND_ACCESSIBILITY_SERVICE` 绑定该服务；依据静态无障碍配置 `res/xml/sqodgaxenjaqq.xml`，该服务具备全局事件监听、读取任意前台窗口内容以及检索交互窗口与模拟手势能力，可在二阶段载荷控制下实施屏幕窃密与自动化点击操作。
  2. 同时，样本静态声明了设备管理器组件 `com.trybirdpene.p071q`（`BIND_DEVICE_ADMIN`）、通知监听服务（`BIND_NOTIFICATION_LISTENER_SERVICE`）、忽略电池优化（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）、修改系统设置（`WRITE_SETTINGS`）以及短信读取、接收、发送与广播权限，构成银行凭证窃取、短信/通知验证码拦截与抗卸载驻留闭环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **一阶段原生 SO 动态解壳链（静态高度不可见）**：
  * 一阶段 `classes.dex` 仅 `2,804` 字节、包含 `8` 个类（`BuildConfig`、`R` 系列及 `com.trybirdpene.iQPPmZmhqZ`），无任何业务 `Activity` 或 `AccessibilityService` 具体实现体；`ACTION_ACCESSIBILITY_SETTINGS`、`ACTION_APPLICATION_DETAILS_SETTINGS` 等跳转常量均不在一阶段 DEX 中。
  * `com.trybirdpene.iQPPmZmhqZ.<clinit>` 加载原生库 `System.loadLibrary("fGzsoGwEb")`，`attachBaseContext` 调用 native 方法 `CPzXoNA(Context)`；`lib/arm64-v8a/libfGzsoGwEb.so`（`Java_com_trybirdpene_iQPPmZmhqZ_CPzXoNA`）暴露字符串调用链：`openRawResource` → `raw/jtldryhvhihtez` → `getExternalCache`/`dataDir` 落盘 → `dalvik/system/DexClassLoader` → `forName`/`getDeclaredField` → `com.trybirdpene:pm/ApplicationInj` + `currentActivityThread`，运行时解密 `458,976` 字节高熵密文（首字节 `f3 62 5c 6e...`）并替换 `Application`。
* **全量随机化组件与透明隐藏入口**：
  * Manifest 组件与资源名采用全量随机化命名，包括启动入口 `com.trybirdpene.p067f`（透明主题 + `excludeFromRecents=true`）、其余透明 Activity `p023t` / `p014v` / `p097c`、无障碍服务 `com.trybirdpene.p084t`、设备管理接收器 `com.trybirdpene.p071q`，以及资源键 `XDfabYriJQnd`、`qozuqxiyiripeynm`、`jtldryhvhihtez`、`sqodgaxenjaqq`。
* **无障碍全局通配能力配置（`res/xml/sqodgaxenjaqq.xml`）与资源伪装（`res/values/strings.xml`）**：
  * `res/values/strings.xml` 中键 `a` 为 `"Google Chrome"`（同时用于 `application android:label` 与无障碍 `service android:label`），键 `XDfabYriJQnd` 为 `"Erişebilirlik Servisileri Etkinleştirme"`（用于 `android:description`）。
  * `res/xml/sqodgaxenjaqq.xml` 配置 `accessibilityEventTypes="typeAllMask"`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`isAccessibilityTool="false"` 及 `flagIncludeNotImportantViews|flagReportViewIds|flagRetrieveInteractiveWindows`，未限定 `packageNames`（全局通配监听）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告；本篇为在野单包实样静态逆向与真机动态分析档案，关联主事件档案：[Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码](../../06_%E5%B8%B8%E8%A7%84%E9%A1%B5%E5%86%85%E5%88%86%E6%AD%A5%E5%9B%BE%E6%96%87%E6%95%99%E8%A7%A3%E9%94%81%E5%8F%97%E9%99%90%E9%97%A8%E7%A6%81/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20Coper%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E4%BB%BF%E5%86%92%E5%BA%94%E7%94%A8%E5%BC%B9%E5%87%BA%E8%AE%BE%E7%BD%AE%E6%8E%88%E6%9D%83%E6%8C%87%E5%BC%95%E8%AF%B1%E5%BC%80%E6%97%A0%E9%9A%9C%E7%A2%8D%E7%AA%83%E5%AF%86%E6%88%AA%E7%A0%81.md)
* **真实下载样本**：
  * `Coper_2cb003e84f12842e.apk`：SHA-256 `2cb003e84f12842e0b9b69187cf7e8287906882d2a37fe58751c72688d896c67` | 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_2cb003e84f12842e.apk`
