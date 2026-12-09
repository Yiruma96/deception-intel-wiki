# [sample] Android Cerberus 仿冒「YouTube Vanced」以无障碍、设备管理与通知监听三组件实施银行窃密案

* **攻击类型**：高危权限诱导 · Android 热门侧载应用仿冒、无障碍/设备管理器/通知监听三件套高危授权及动态 DEX 银行窃密
* **活跃时间与地区**：2023 年 11 月 13 日首次归档（`live_malwarebazaar`） · 全球 · 实样体积 `2,279,636` 字节（未加壳，含单一 `classes.dex`，体积 `1,174,660` 字节）
* **涉事软件与样本**：
  * **伪装应用 / 原始交付文件名 / 包名**：仿冒 `Youtube Vanced` / `base.apk` / `com.timber.funny`（`targetSdkVersion=29`）
  * **签名证书**：泄露的 AOSP 测试密钥签名
  * **恶意家族**：`Cerberus`
  * **核心高危组件与权限声明（`AndroidManifest.xml` 实测声明 35 项权限，初筛含跨接口共 37 项权限标签）**：同步注册无障碍服务（`AccessibilityService` / `BIND_ACCESSIBILITY_SERVICE`）、设备管理器（`DeviceAdminReceiver` / `BIND_DEVICE_ADMIN`）与通知监听服务（`NotificationListenerService`）三大高危组件；明文命中 `QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES` 等高敏权限，并包含 `dynamic_dex_loader` 动态加载模块
  * **样本 SHA-256**：`28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_28cf23f76582b137.apk`；原始压缩包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Cerberus_28cf23f76582_28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借助 `Youtube Vanced` 侧载生态诱导下载与开启未知来源安装

* **行为序列与强迫交互**：
  1. 攻击者利用免广告第三方视频客户端 `Youtube Vanced` 在全球用户群中长期依赖非官方商店侧载分发的生态特征，通过搜索引擎或社交媒体投递伪装为 `Youtube Vanced` 去广告版的恶意安装包 `base.apk`（包名 `com.timber.funny`）。
  2. 由于受害者原本就习惯从第三方站点下载该客户端，对系统弹出的「允许安装未知应用」风险提示戒心显著降低，从而完成恶意 APK 的本地侧载安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者借助搜索引擎或社交媒体将恶意包伪装为 `Youtube Vanced` 去广告版分发，利用用户习惯侧载该应用的心态诱导其放行安装。

#### 阶段 2：以“去广告插件需要辅助权限”为借口引导开启无障碍服务

* **行为序列与强迫交互**：
  1. 样本安装启动后，虽披着视频播放工具外衣，却在清单中同步申报了 `AccessibilityService`、`DeviceAdminReceiver`、`NotificationListenerService` 与 35 项权限，呈现显著的“功能-权限背离”。
  2. 在应用前端交互中，恶意程序以去广告功能依赖辅助权限为由，弹出前置引导界面将受害者导向系统无障碍设置列表，诱使其授予 `BIND_ACCESSIBILITY_SERVICE` 控制权（在同类以紧迫告警或功能前置阻断引导跳转的 `Cerberus` 与安全诱饵流转中，攻击者常利用系统风险提示页配合单向 `ENABLE NOW` / 确认按钮推动用户进入系统授权页）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 应用在引导环节以“去广告插件需要辅助权限”为由，诱导用户前往系统无障碍设置并开启对应服务开关。

![阶段 2 实景（同序列机制参照）：前置风险告警与权限引导参照画面——8 步真机 UTG 流转展示伪装“DR.SECURITY”杀毒扫描页抛出“RISKY”与“IN DANGER 4 problem(s)”风险提示，并以底部“GRANT”“ENABLE NOW”“RESOLVE ALL”按钮引导进入高危权限授权页](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 3：获权后链式自授设备管理员与通知监听权限以实现持久化

* **行为序列与强迫交互**：
  1. 一旦受害者为该仿冒程序开启无障碍服务，木马随即利用无障碍自动化交互能力，在后台链式授予自身设备管理员权限（`BIND_DEVICE_ADMIN`）与通知监听权限（`NotificationListenerService`）。
  2. 借助设备管理员锁定防卸载能力及 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` / 通知读取权限，样本得以长期驻留设备后台并拦截、隐藏系统安全通知与短信提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：动态加载 DEX 载荷实施银行覆盖层窃密与短信拦截

* **行为序列与强迫交互**：
  1. 样本通过 `QUERY_ALL_PACKAGES` 枚举设备上已安装的金融、银行与社交应用列表，结合 `dynamic_dex_loader` 在运行期动态加载隐藏的核心控制模块。
  2. 依托已获取的无障碍窗口监听、通知读取以及 `READ_SMS`、`RECEIVE_SMS`、`READ_CONTACTS` 与 `REQUEST_INSTALL_PACKAGES` 权限，木马在受害者打开目标银行客户端时投递覆盖层窃取登录凭据与银行卡信息，并截获短信验证码回传攻击者。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`AndroidManifest.xml` 三高危组件并发与 35 项权限越界声明**：
  * 包名：`com.timber.funny`（`targetSdkVersion=29`，使用泄露的 AOSP 测试密钥签名），实测包含 1 个未加壳 `classes.dex`（体积 `1,174,660` 字节，无商用加固壳特征）。
  * 清单同步注册 `AccessibilityService`、`DeviceAdminReceiver` 与 `NotificationListenerService` 三项核心高危组件，并明文声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES` 等权限。
* **动态载荷装载特征**：
  * 核心窃密与银行覆盖层逻辑未全部以明文固化于一阶段静态页面中，而是结合 `dynamic_dex_loader` 在运行期动态装载执行，规避纯静态内容扫描。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalwareBazaar` 在野实样静态逆向与成分取证分析）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar`（[`28cf23f76582b137...`](https://bazaar.abuse.ch/sample/28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b/)）
  * 样本 SHA-256：`28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_28cf23f76582b137.apk`
  * 本地原始压缩归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Cerberus_28cf23f76582_28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b.zip`
