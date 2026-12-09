# [sample] Hydra 银行木马伪装 Play Store 结合混合框架资产与非标准压缩对抗诱导无障碍（com.pkuanumwk.vxoygooio / 810926f8）

* **攻击类型**：高危权限诱导 · Android 银行木马伪装应用商店诱导无障碍服务 + 混合前端资产混杂与非标准 ZIP 压缩反静态解包
* **活跃时间与地区**：2026 年 4 月 3 日首次捕获（样本时间戳 `2026-04-03 06:49:43`）· 英文引导界面面向海外用户（包内同时混入阿里系/Weex/Rax 等混合前端资产；原文未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`Hydra`（标签 `apk, Hydra, signed`；隶属事件 `[事件] Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马`）
  * **伪装应用与包名**：显示名 `Play Store`，原始样本文件名 `Play_Store.apk`，包名 `com.pkuanumwk.vxoygooio`（`minSdk=26` / `targetSdk=28`）
  * **核心特权组件**：无障碍服务 `com.pkuanumwk.vxoygooio.bot.components.injects.system.InjAccessibilityService`、全屏覆盖层服务 `FullscreenOverlayService`、通知监听 `NLService`、远程控制宿主服务 `com.viewer.portal.service.HostService`、录屏组件 `ScreencastStartActivity` / `ScreencastService`、SOCKS5 代理 `Socks5ProxyService`、锁机 `LockerActivity` / `LockerActivity$DummyActivity`、核心注入 `core.injects_core.Screen` / `Worker`
  * **声明高危权限（Manifest 共 28 项）**：`CALL_PHONE`、`FOREGROUND_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW` 等（并注册无障碍服务权限，无独立无障碍 XML 文件）
  * **SHA-256**：`810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra_810926f89430_810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_810926f89430144f.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装安装

* **行为序列与强迫交互**：
  1. 样本以 `Play_Store.apk`（应用显示名 `Play Store`，包名 `com.pkuanumwk.vxoygooio`，体积 `6,453,112` 字节）通过侧载渠道投放，将 `targetSdk` 设为 `28` 以降低高版本 Android 的权限管控限制。
* **真实诱骗原话 / 界面文案**：原文未披露外部引流页面话术。

#### 阶段 2：假冒 Play Store 四步引导跳转无障碍设置

* **行为序列与强迫交互**：
  1. 应用启动进入权限引导界面（`PermissionsActivity`），白底页面顶部展示彩色 Google Play 图标，声称“为了使最新版本的 Play Store 正常工作，您需要启用无障碍功能”。
  2. 页面列出 4 步指引引导用户进入系统「设置 → 无障碍 → 已安装的服务 → 开启 Play Store」，底部提供蓝色 `GO TO SETTINGS` 跳转按钮，引导用户在系统无障碍列表及服务详情页弹出「允许完全控制设备」弹窗时点击授权。
* **真实诱骗原话 / 界面文案**：

> **【假冒 Play Store 四步无障碍引导页文案】**
> * `"In order for the latest version of Play Store to work, you will need to enable accessibility. Please follow the steps below:"`（为了使最新版本的 Play Store 正常工作，您需要启用无障碍功能。请按照以下步骤操作：）
> * `"Step 1 - Go to “Settings”"`（第 1 步 - 前往“设置”）
> * `"Step 2 - Open “Accessibility”"`（第 2 步 - 打开“无障碍”）
> * `"Step 3 - Open “Installed Services”"`（第 3 步 - 打开“已安装的服务”）
> * `"Step 4 - Turn “Play Store” on"`（第 4 步 - 开启“Play Store”）
> * `"GO TO SETTINGS"`（前往设置）

![阶段 2 实景（本机实拍）：白色页面带 Google Play 彩色图标与四步无障碍引导文案及 GO TO SETTINGS 按钮](../../../../assets/samples/android/810926f89430_emu_step1.png)

![阶段 2 实景（同序列系统目标权限页参照）：Android 系统 Accessibility 服务列表、无描述详情页及「Allow ... to have full control of your device?」系统授权框流转示例](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：多权限请求与保活挂载

* **行为序列与强迫交互**：
  1. 申请悬浮窗（`SYSTEM_ALERT_WINDOW`）、电池优化白名单（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）、应用列表读取（`QUERY_ALL_PACKAGES`）及安装未知应用（`REQUEST_INSTALL_PACKAGES`）权限。
  2. 通过 `PeriodicJobService`、`com.viewer.portal.service.HostService` 及前台服务维持后台驻留，并挂载通知监听服务 `NLService`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外界面诱导文案。

#### 阶段 4：全屏覆盖层窃密、短信劫持与远程控屏

* **行为序列与强迫交互**：
  1. 借助 `FullscreenOverlayService`、`WebViewActivity` 与 `core.injects_core.Screen` / `Worker` 实施全屏覆盖层钓鱼窃密（DEX 语义关键词命中 `password`、`pin`、`cvv`、`otp`、`wallet`、`seed`、`overlay`、`chrome`、`security`、`verify`）。
  2. 依托 `ComposeSmsActivity` / `HeadlessSmsSendService` 收发拦截短信验证码，并结合 `ScreencastStartActivity` / `ScreencastService` 录屏、`Socks5ProxyService` 代理及 `LockerActivity` 锁屏界面实现远程接管。
* **真实诱骗原话 / 界面文案**：原文未披露后续覆盖层钓鱼页面具体文本。

---

### 真实样本静态逆向与代码对抗特征

* **非标准 ZIP 压缩对抗**：本地二进制实测包体大小为 `6,453,112` 字节、共 `515` 个 ZIP 条目，含单个 `classes.dex`、无原生 `.so` 库、带 v1 签名文件 `META-INF/ANDROID.RSA`；其首条目使用非标准压缩方法 `0x1521`，直接导致常规静态解包工具报压缩方法不支持而失败，用于规避自动化静态解包分析。
* **商业混合前端资产混杂**：包内打包了 `11` 个混合前端资产文件（包括 `raxpkg.js`、`weex-rax-extra-api.js`、`pha-bridge.js`、`wetaofollow.js`、`amc-*.js` 等 Weex/Rax、支付宝 PHA 与微信 JS-SDK 类脚本），呈现出明显的混合框架重打包/资产混杂特征。
* **核心组件拓扑**：
  * **Activities**：`com.pkuanumwk.vxoygooio.core.injects_core.Screen`、`ScreencastStartActivity`、`PermissionsActivity`、`LockerActivity`、`WebViewActivity`、`MainActivity`、`LockerActivity$DummyActivity`、`MainActivity2`、`ComposeSmsActivity`
  * **Services**：`NLService`、`InjAccessibilityService`、`com.viewer.portal.service.HostService`、`Socks5ProxyService`、`ScreencastService`、`Worker`、`PeriodicJobService`、`HeadlessSmsSendService`、`FullscreenOverlayService`
* **包内静态提取外联 URL（含混合 SDK 与定位/业务残留接口）**：
  * `http://a.m.taobao.com/`
  * `http://ab.alipay.com/agreement/contract.htm`
  * `http://abroad.apilocate.amap.com/mobile/binary`
  * `http://apilocate.amap.com/mobile/binary`
  * `http://cdn-mum.alibabachengdun.com/sg7sX1/rYxU/pDDw/`
  * `http://cgicol.amap.com/collection/collectData?src=baseCol&ver=v74&`
  * `http://dualstack-a.apilocate.amap.com/mobile/binary`
  * `http://dualstack-arestapi.amap.com/v3/geocode/regeo`
  * `http://h5.m.taobao.com`
  * `http://h5.m.taobao.com/tusou/album/index.html`
  * `http://h5.m.taobao.com/tusou/history.html`
  * `http://h5.m.taobao.com/tusou/image_editor/index.html`
  * `http://h5.m.taobao.com/tusou/index.html`
  * `http://item.taobao.com/item.htm`
  * `http://login.m.taobao.com/minisdk/login.htm`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告 / 样本收录与包内提取 URL 记录**：
  * [MalwareBazaar 样本档案（810926f89430...）](https://bazaar.abuse.ch/sample/810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e/)
  * 包内静态提取链接（完整保留）：[http://a.m.taobao.com](http://a.m.taobao.com)、[http://ab.alipay.com/agreement/contract.htm](http://ab.alipay.com/agreement/contract.htm)、[http://abroad.apilocate.amap.com/mobile/binary](http://abroad.apilocate.amap.com/mobile/binary)、[http://apilocate.amap.com/mobile/binary](http://apilocate.amap.com/mobile/binary)、[http://cdn-mum.alibabachengdun.com/sg7sX1/rYxU/pDDw](http://cdn-mum.alibabachengdun.com/sg7sX1/rYxU/pDDw)、[http://cgicol.amap.com/collection/collectData?src=baseCol&ver=v74&](http://cgicol.amap.com/collection/collectData?src=baseCol&ver=v74&)、[http://dualstack-a.apilocate.amap.com/mobile/binary](http://dualstack-a.apilocate.amap.com/mobile/binary)、[http://dualstack-arestapi.amap.com/v3/geocode/regeo](http://dualstack-arestapi.amap.com/v3/geocode/regeo)、[http://h5.m.taobao.com](http://h5.m.taobao.com)、[http://h5.m.taobao.com/tusou/album/index.html](http://h5.m.taobao.com/tusou/album/index.html)、[http://h5.m.taobao.com/tusou/history.html](http://h5.m.taobao.com/tusou/history.html)
* **真实下载样本**：
  * MalwareBazaar：[https://bazaar.abuse.ch/sample/810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e/](https://bazaar.abuse.ch/sample/810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e/)
  * SHA-256：`810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra_810926f89430_810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e.zip`（密码 `infected`）与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_810926f89430144f.apk`
  * 扩展落盘路径：`corpus/samples/unpacked/810926f89430144f/810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e.apk`
