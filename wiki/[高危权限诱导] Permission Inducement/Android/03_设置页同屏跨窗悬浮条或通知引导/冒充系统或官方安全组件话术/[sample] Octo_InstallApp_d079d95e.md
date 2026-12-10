# [sample] Octo（com.ocaptive_onevq / d079d95e）伪装 Install-app 叠加 22 份美颜 SDK JSON 掩护与无障碍设备保护诱导逆向剖析

* **攻击类型**：高危权限诱导 · 仿冒通用应用安装器诱骗开启后台保活、Android 无障碍服务（Accessibility Service）、设备管理器（Device Admin）与通知监听
* **活跃时间与地区**：2025-01-25 于 MalwareBazaar 首次捕获 · 面向英语受众（弹窗与通知均为英文） · 目标环境适配 Android 9–13（`minSdk=28`、`targetSdk=33`）
* **涉事软件与样本**：伪装应用名 `Install-app` ｜ 恶意家族 `Octo`（关联事件：`[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏.md`） ｜ 包名 `com.ocaptive_onevq` ｜ 签名证书 `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US` ｜ 无障碍服务 `kgsP9Hhbl` ｜ 设备管理器 `tblxTMf` ｜ 通知监听 `fwp5iX` ｜ 掩护资产 22 份美颜渲染 SDK JSON（`assets/defaultBeautyV7.json`、`defaultBeautyV8.json`、`vip_huanfu.json`、`defaultExternalRender.json` 等） ｜ 高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`（实测 AndroidManifest 共声明 35 项权限，包内摘要统计核心权限 25 项） ｜ SHA-256 `d079d95e295d0dd3141bff5072d5c12264b271bc8114231dea4f219e8a89ee82` ｜ 样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Octo_d079d95e295d_d079d95e295d0dd3141bff5072d5c12264b271bc8114231dea4f219e8a89ee82.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_d079d95e295d0dd3.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：泛化安装器名伪装与美颜 SDK 良性资产膨胀掩护

* **行为序列与强迫交互**：
  1. 样本将桌面显示名设为泛化的 `Install-app`（包名 `com.ocaptive_onevq`），使用通用调试/测试证书（`CN=Android`）签名，引导用户将安装包当作应用安装更新工具侧载安装。
  2. 安装包体积膨胀至 `8.13 MB`，内部塞入 22 份国产商业美颜滤镜渲染 SDK 配置文件（如 `assets/defaultBeautyV7.json`、`defaultBeautyV8.json`、`vip_huanfu.json`、`defaultExternalRender.json`），用以掩盖恶意主体特征。
* **真实诱骗原话 / 界面文案**：

> **【伪装应用身份标签】**
> * `"Install-app"`（中文直译：“安装应用”——桌面图标与系统设置列表中显示名称）

#### 阶段 2：跨窗“需要更新/注意”通知叠加系统设置页与后台常驻弹窗逼宫

* **行为序列与强迫交互**：
  1. 应用运行后拉起系统设置（无障碍 `DOWNLOADED APPS` 列表已可见 `Install-app` 处于 `Off` 状态），并在页面顶部悬浮白色通知卡片，以 `"Update / Attention required"` 制造更新故障或紧急提示假象。
  2. 在系统设置列表背景之上，中央直接弹出系统电池优化/后台常驻请求框 `"Let app always run in background?"`，向用户索要允许 `Install-app` 始终在后台运行的权限（提供 `Deny` 与 `Allow` 按钮）。
* **真实诱骗原话 / 界面文案**：

> **【顶部悬浮通知与后台保活请求弹窗文案】**
> * `"Update"` / `"Attention required"`（中文直译：“更新 / 需要注意”——顶部白色通知横幅文案）
> * `"Let app always run in background?"`（中文直译：“允许应用始终在后台运行吗？”）
> * `"Allowing Install-app to always run in the background may reduce battery life."`（中文直译：“允许 Install-app 始终在后台运行可能会缩短电池续航。”）
> * `"You can change this later from Settings > Apps & notifications."`（中文直译：“您稍后可以在‘设置 > 应用和通知’中更改此设置。”）

![阶段 2 实景（本机实拍）：真机实采界面，顶部白色通知卡片显示 `Install-app` 与 `"Update / Attention required"`，背景为列出 `Install-app (Off)` 与 `media player (Off)` 的系统无障碍设置列表，中央叠出 `"Let app always run in background?"` 对话框（含 `Deny` / `Allow` 按钮）](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 3：伪装“设备保护服务”话术诱导开启无障碍与三权接管面

* **行为序列与强迫交互**：
  1. 引导用户进入无障碍服务详情页启用服务 `kgsP9Hhbl`，以“保护您的设备”作为开启无障碍的理由。
  2. 同步配合设备管理器组件 `tblxTMf` 与通知监听组件 `fwp5iX`，构建无障碍控屏 + 防卸载锁屏 + 通知/短信截获的完整接管面。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务详情页保护话术】**
> * `"Enable this service to protect your device."`（中文直译：“启用此服务以保护您的设备。”——无障碍服务 `kgsP9Hhbl` 描述文本）

#### 阶段 4：内存动态加载远控载荷与 WebView 网银覆盖窃密

* **行为序列与强迫交互**：
  1. 获权后，DEX 通过 `InMemoryDexClassLoader` 与动态 DEX 加载机制在内存中释放真实远控载荷，避免核心恶意代码明文落盘。
  2. 结合锁屏 PIN 检测（`keyguard_pin_check`）与 WebView JS 交互接口（`webview_js_interface`），在后台实施黑屏 VNC 远程控屏、短信/通知截获与网银登录覆盖钓鱼。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段黑屏远控与覆盖层页面的具体文字内容。

---

### 真实样本静态逆向与代码对抗特征

* **基础二进制与混淆填充特征**：
  * APK 大小 `8.13 MB`，`minSdk=28`、`targetSdk=33`，内含 `1` 个未加壳标准 DEX（`2,655,732` 字节），无商用加壳签名特征。
  * **良性资产膨胀对抗**：包内嵌入 `22` 份国产商业美颜渲染 SDK JSON 配置（包括 `assets/defaultBeautyV7.json`、`assets/defaultBeautyV8.json`、`assets/vip_huanfu.json`、`assets/defaultExternalRender.json` 等），用于拉低静态分类器恶意置信度。
  * 签名证书为通用测试/Android 默认证书信息：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`。
* **核心组件与动态加载锚点**：
  * 无障碍服务：`kgsP9Hhbl`，服务说明明文为 `"Enable this service to protect your device."`。
  * 设备管理器接收器：`tblxTMf`；通知监听服务：`fwp5iX`。
  * DEX 关键 API/行为命中：`inmemory_dex_loader`（`InMemoryDexClassLoader`）、`dynamic_dex_loader`、`keyguard_pin_check`、`webview_js_interface`。
* **高敏权限清单**：
  * `AndroidManifest.xml` 实测共声明 `35` 项权限，命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为 MalwareBazaar 捕获样本本地独立逆向档案，原始档案未附外部网页报告 URL（归属事件参考：[Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏](../../08_%E5%A4%9A%E9%98%B6%E6%AE%B5%E5%AD%90%E5%8C%85%E9%87%8A%E6%94%BE%E6%88%96%E5%90%8E%E5%8F%B0%E6%94%B9%E5%90%8D%E8%BF%9B%E7%A8%8B%E7%B4%A2%E6%9D%83/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20Octo2%E4%B8%8EChameleon%E4%B8%8EZombinder%E5%8F%97%E9%99%90%E8%AE%BE%E7%BD%AE%E7%BB%95%E8%BF%87%E5%8F%8A%E9%99%8D%E7%BA%A7%E9%94%81%E5%B1%8F.md)）
* **真实下载样本**：
  * 完整 SHA-256：`d079d95e295d0dd3141bff5072d5c12264b271bc8114231dea4f219e8a89ee82`
  * 样本总库路径（加密归档包，密码 `infected`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Octo_d079d95e295d_d079d95e295d0dd3141bff5072d5c12264b271bc8114231dea4f219e8a89ee82.zip`
  * 样本总库路径（解包 APK）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_d079d95e295d0dd3.apk`
  * 本地原落盘样本：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d079d95e295d0dd3\d079d95e295d0dd3141bff5072d5c12264b271bc8114231dea4f219e8a89ee82.apk`
