# [sample] Cerberus 2025（com.cable.liar / 047e3ecd）借 AOSP 测试密钥与 65 份 PicsArt 资产灌水伪装 Android Güncelleme 诱导无障碍与拒权循环弹窗案

* **攻击类型**：高危权限诱导 · Android 银行木马假系统更新、高仿无障碍列表教学页、收敛事件掩码与拒权循环弹窗
* **活跃时间与地区**：2025 年 1 月 16 日（MalwareBazaar 捕获时间 `2025-01-16 11:13:31`，原始文件名 `Android-Update.apk`） · 土耳其语受众地区 · 真机 UTG 实测复现 9 帧，拒权后触发反复循环重拉诱导弹窗
* **涉事软件与样本**：伪装桌面名 `Android Güncelleme`｜包名 `com.cable.liar`（`minSdk=15 / targetSdk=30`）｜签名证书 AOSP 公开测试密钥（`Email: android@android.com, CN=Android, O=Android, L=Mountain View, C=US`，SHA-256 前缀 `A4:0D:A8:0A...`）｜恶意家族 `Cerberus`｜无障碍服务类名 `com.ujirteg.qlowvkvdwx.bxqppotueb.kuofsogpbnjo`（配置 `res/xml/uuujc.xml`）｜设备管理器组件 `ecoiaazxjradrd`（配置 `res/xml/lno.xml`）｜良性灌水资产（65 份 PicsArt Lottie/JSON 与 Prebid/AATKit 广告脚本）｜高危权限（30–35 项声明权限，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`ACTION_MANAGE_OVERLAY_PERMISSION`、`DISABLE_KEYGUARD`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`READ_CONTACTS`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`USE_FINGERPRINT`）｜SHA-256 `047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Cerberus_047e3ecdb04d_047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_047e3ecdb04d695b.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：AOSP 测试密钥签名伪装与大厂资产灌水投毒

* **行为序列与强迫交互**：
  1. 攻击者以 `Android-Update.apk` 投递安装包，桌面伪装名称为土耳其语 `"Android Güncelleme"`（Android 更新），包名 `com.cable.liar`，并使用 AOSP 公开测试证书（`android@android.com`）完成签名。
  2. 为逃避静态机器学习特征检测，样本向 `assets/` 目录批量灌入 65 份盗自正规修图应用 PicsArt 的 Lottie 动画与 JSON 配置文件（甚至在 `subscription_free_vs_paid_defaults.json` 中原封不动保留 `picsart.com/privacy-policy` URL）以及 `vpaid_html_template.html`、`aatkit.com` 等 Prebid/AATKit 广告 SDK 资产。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用入口身份伪装文案】**
> * `"Android Güncelleme"`（土耳其语：Android 更新）

#### 阶段 2：高仿土耳其语系统无障碍列表教学引导页

* **行为序列与强迫交互**：
  1. 应用冷启动后进入组件 `dsxujce` 承载的 WebView 假无障碍教学页面，高度仿造 Android 白色主题系统无障碍列表样式。
  2. 页面顶部标题写为 `"Erişilebilirlik Hizmeti"`（无障碍服务），下方分类栏 `"İndirilen Hizmetler"`（已下载的服务）中穿插展示正常的系统服务 `"Select to speak"`（`OFF`）、`"Switch Access"`（`OFF`）、`"TalkBack"`（`OFF`），并在第二行以深灰色高亮条突出显示诱导条目 `"Erişilebilirliği Başlat (Açmazsanız Çalışmaz)"`（开启无障碍（若不开启则无法运行））。
  3. 页面底部叠加大型圆形右箭头按钮及同名提示文字，用户点击页面中央或继续按钮后，即被直接跳转至真实的 Android 系统无障碍设置页面。
* **真实诱骗原话 / 界面文案**：

> **【端内高仿系统无障碍教学页（实机实采土耳其语原文）】**
> * 仿系统标题：`"Erişilebilirlik Hizmeti"`（无障碍服务）
> * 仿系统分组：`"İndirilen Hizmetler"`（已下载的服务）
> * 高亮诱导条目与底部提示：`"Erişilebilirliği Başlat (Açmazsanız Çalışmaz)"`（开启无障碍（若不开启则无法运行））

![阶段 2 实景（本机实拍）：端内 WebView 高仿土耳其语系统无障碍服务页（dsxujce），在 Select to speak 与 Switch Access 之间灰底高亮插入“Erişilebilirliği Başlat (Açmazsanız Çalışmaz)”条目并配底部大号箭头引导点击](../../../../assets/samples/android/047e3ecdb04d_raw_frame.png)

#### 阶段 3：跳转真实系统无障碍设置与全控权限确认

* **行为序列与强迫交互**：
  1. 跳转至系统原生的 `Accessibility`（无障碍）列表后，`DOWNLOADED APPS` 栏下展示绿色 Android 机器人图标的 `"Android Güncelleme"`（`Off`）。
  2. 点入服务详情页可见 `"Use Android Güncelleme"` 开关、`Android Güncelleme shortcut`（`Off`），且服务描述区因未声明 `android:description` 而显示 `"No description provided."`（未提供说明）。
  3. 尝试开启开关时，系统弹出全控权限警告对话框，提示允许 `"Android Güncelleme"` 完全控制设备（读取屏幕全部内容、在应用上层显示内容以及追踪交互并代为操作），包含 `Allow` 与 `Deny` 按钮。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍详情页与高危授权确认弹窗】**
> * 服务列表与开关：`"Android Güncelleme"` / `"Use Android Güncelleme"`（使用 Android 更新） / `"No description provided."`（未提供说明）
> * 系统全控确认框：`"Allow Android Güncelleme to have full control of your device?"`（是否允许 Android Güncelleme 完全控制您的设备？）

#### 阶段 4：拒权后循环重拉假页面并连环弹出后台常驻授权框

* **行为序列与强迫交互**：
  1. 在真机 UTG 实测中，用户点击 `Deny` 拒绝无障碍授权后，设备于 +2.0 秒短暂回退至系统桌面启动器。
  2. 随后在 +5.5 秒与 +10.5 秒观测节点，应用自动重新拉起先前的假无障碍教学页面 `"Erişilebilirlik Hizmeti"`，并接连叠加弹出系统电池优化豁免弹窗（`Let app always run in background?`），反复要求用户点击 `Allow` 允许 `"Android Güncelleme"` 始终在后台运行，形成持续骚扰与循环逼权回路。
* **真实诱骗原话 / 界面文案**：

> **【拒权后循环弹出的系统后台常驻权限框（实机实采原文）】**
> * `"Let app always run in background?"`（是否允许应用始终在后台运行？）
> * `"Allowing Android Güncelleme to always run in background may reduce battery life.\nYou can change this later from Settings > Apps & notifications."`（允许 Android Güncelleme 始终在后台运行可能会缩短电池续航时间。您稍后可在“设置 > 应用和通知”中更改此设置。）
> * 操作按钮：`"Deny"` / `"Allow"`（拒绝 / 允许）

![阶段 4 实景（本机实拍）：MB_068__047e3ecdb0 真机 9 帧 UTG 完整流转图，展示土耳其语假无障碍教学页（dsxujce）跳转系统无障碍列表、全控警告点击 Deny 回桌面后，于 +5.5s 和 +10.5s 重新拉起假引导页并反复弹出 Let app always run in background? 对话框的全过程](../../../../assets/samples/android/047e3ecdb04d_utg_storyboard.png)

#### 阶段 5：收敛事件掩码监听银行界面、设备锁定 wipe-data 与覆盖层收割

* **行为序列与强迫交互**：
  1. 一旦用户授予无障碍权限，服务 `com.ujirteg.qlowvkvdwx.bxqppotueb.kuofsogpbnjo` 凭借配置 `res/xml/uuujc.xml` 中的收敛事件掩码 `0x00000820`（精准监听 `TYPE_WINDOW_STATE_CHANGED | TYPE_WINDOW_CONTENT_CHANGED`）与 `canRetrieveWindowContent="true"`，在后台持续感知银行等目标应用窗口切换与内容更新，无需显眼的全量事件掩码或手势声明即可触发 `dynamic_dex_loader` 动态释放银行登录密码覆盖层。
  2. 同步依托 `res/xml/lno.xml` 配置的设备管理器 `ecoiaazxjradrd`（申请 `<force-lock/>` 强制锁屏与 `<wipe-data/>` 擦除数据策略）、`SYSTEM_ALERT_WINDOW` / `ACTION_MANAGE_OVERLAY_PERMISSION` 悬浮窗权限、`DISABLE_KEYGUARD` 解锁屏控制、`REQUEST_INSTALL_PACKAGES` / `REQUEST_DELETE_PACKAGES` 应用增删控制及短信/通话/指纹权限，实现高度抗卸载驻留与敏感凭据窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与签名特征**：
  * APK 文件体积 `1,914,989` 字节，内含 1 个未加壳 DEX（`2,011,944` 字节），无商用加壳特征；支持 `minSdk=15 / targetSdk=30`，内嵌 HTML/JS 资产 1 份，并通过 `dynamic_dex_loader` 实现二阶段载荷释放。
  * 签名证书直接采用 AOSP 公开测试密钥：`Email: android@android.com, CN=Android, O=Android, L=Mountain View, C=US`（SHA-256: `A4:0D:A8:0A...`）。
* **反静态检测资产灌水（65 份良性文件）**：
  * 向 `assets/` 批量拷贝 65 份 PicsArt 正规修图应用的 Lottie/JSON 资源（如 `lottie_scavenger_gift_screen.json`、`notification_permission_card_animation.json`、`subscription_free_vs_paid_defaults.json` 内保留 `picsart.com/privacy-policy` 链接）及 `vpaid_html_template.html`、`aatkit.com` 广告模板，意图拉低传统静态扫描与机器学习模型的恶意评分。
* **收敛型无障碍配置（`res/xml/uuujc.xml`）**：
  * 无障碍服务类：`com.ujirteg.qlowvkvdwx.bxqppotueb.kuofsogpbnjo`。
  * 放弃显眼的 `typeAllMask (0xFFFFFFFF)`，精准收缩 `accessibilityEventTypes="0x00000820"`（即 `TYPE_WINDOW_STATE_CHANGED | TYPE_WINDOW_CONTENT_CHANGED`），配合 `flags="0x13"` 与 `canRetrieveWindowContent="true"`，同时关闭手势声明且不设置 `android:description`。
* **设备管理策略与高危权限（`res/xml/lno.xml`）**：
  * 设备管理接收器 `ecoiaazxjradrd` 配置文件 `res/xml/lno.xml` 声明 `<force-lock/>` 与 `<wipe-data/>`。
  * `AndroidManifest.xml` 共声明 35 项权限，命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`ACTION_MANAGE_OVERLAY_PERMISSION`、`DISABLE_KEYGUARD`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`CALL_PHONE`、`USE_FINGERPRINT`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部网页报告（本案源自 2025-01-16 MalwareBazaar 捕获样本与本地静态逆向及真机 UTG 实测档案）。
* **真实下载样本**：
  * 完整 SHA-256：`047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb`
  * 样本总库路径（加密归档包）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Cerberus_047e3ecdb04d_047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.zip`
  * 样本总库路径（APK 实体）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_047e3ecdb04d695b.apk`
  * 本地磁盘归档与解包路径：[047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/047e3ecdb04d695b/047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.apk) ｜ [047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/047e3ecdb04d695b/047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.zip)（解压密码 `infected`）
  * 真机 UTG 实测目录：[Cerberus__047e3ecdb0](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Cerberus__047e3ecdb0)
