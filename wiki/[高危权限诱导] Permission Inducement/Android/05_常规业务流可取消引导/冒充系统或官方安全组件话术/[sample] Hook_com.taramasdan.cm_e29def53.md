# [sample] Hook（com.taramasdan.cm / e29def53）内嵌 358 帧 Lottie 矢量动画教程「合成 1」规避静态文本检测诱开 Chrome 无障碍样本剖析

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用 + 银行 WebView 覆盖层远控窃密（`Android Debug` 证书冒充 Chrome + 358 帧 Lottie 矢量动画拼合 WebP 截图纯视觉教学 + 单空格隐藏设备管理器 + 剪贴板篡改与银行覆盖层劫持）
* **活跃时间与地区**：2025 年 5 月 27 日 08:55:53 在野捕获（MalwareBazaar 收录，原始投递文件名 `ermak.apk`；本机分析日期 2026-12-06）· 涉事银行覆盖层针对 400 余款全球银行与加密钱包应用，Lottie 动画工程合成名残留中文 `"合成 1"`，具体受害地域分布与感染量未在单包档案中披露
* **涉事软件与样本**：伪装桌面应用名 `Chrome`（包名 `com.taramasdan.cm`，`targetSdk=30`，大小 `2,650,769` 字节）；签名证书 `CN=Android Debug, OU=Android, O=Unknown, C=US`（SHA-256 指纹 `FA:C6:17:45:DC:09:03:78...`）；家族 `Hook`（ERMAC v3 演进系）；三大特权组件：`AccessibilityService`（`com.kowuzevucine.xomeji.bevonoje.dufi`，服务显示名 `Google Chrome`）、`DeviceAdminReceiver`（`xohohifu`，标签为单空格 `" "`）、`NotificationListenerService`（`xowafa`）；纯视觉动画引导资产 `assets/guide1.json`（358 帧 Lottie）与 `assets/complete.json`，嵌入截图 `images/1.webp`、`images/3.webp`；清单声明 35 项权限，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`ACTION_MANAGE_OVERLAY_PERMISSION`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CALL_LOG`、`READ_CLIPS`、`WRITE_CLIPS`、`GET_CLIPS`、`DISABLE_KEYGUARD`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`CAMERA`、`CALL_PHONE`；SHA-256 `e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hook_e29def53e832_e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_e29def53e832ca9c.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假 Chrome 更新包入场、动态脱壳与默认短信应用争夺

* **行为序列与强迫交互**：
  1. 攻击者将投递包 `ermak.apk` 伪装成 `Chrome` 浏览器更新包（包名 `com.taramasdan.cm`，使用公开调试证书 `CN=Android Debug` 签名）诱导受害者侧载。
  2. 冷启动后，应用借 `dynamic_dex_loader` 动态加载解密完整 Hook 远控与银行覆盖层载荷，同时在静态层混入 `inappstory.ru`、`toponad.com` 等广告 SDK 字符串稀释恶意特征。
  3. 模拟器实测启动首步即触发系统级默认短信应用抢占弹窗，诱导受害者将伪装的 `Chrome` 设为默认短信接收/发送应用（替换系统原生 `Messages`），为拦截短信验证码铺路。
* **真实诱骗原话 / 界面文案**：

> **【默认短信应用篡改系统弹窗（本机模拟器实拍）】**
> * `"Set Chrome as your default SMS app?"`（将 Chrome 设为您的默认短信应用吗？）
> * 选项列表：`"Chrome"` / `"Messages (Current default)"`（Chrome / 信息（当前默认））；按钮：`"Cancel"` / `"Set as default"`（取消 / 设为默认）

![阶段 1 实景（本机实拍）：粉紫渐变桌面背景下，伪装 Chrome 的恶意应用在模拟器启动首步即弹出系统级默认短信应用更换框 Set Chrome as your default SMS app?，试图替换 Messages 成为默认 SMS 处理应用](../../../../assets/samples/android/e29def53e832_emu_step1.png)

#### 阶段 2：358 帧 Lottie 矢量动画 + WebP 截图纯视觉教学（零可读文本规避）

* **行为序列与强迫交互**：
  1. 样本完全摒弃传统容易被文本正则或控件树规则命中的 HTML/弹窗文字教程，转而在应用引导阶段全屏播放 `assets/guide1.json`（17,082 字节，Lottie v5.12.2 矢量动画，分辨率 `720×1432`，30 fps 共 358 帧，时长约 12 秒）。
  2. 该动画直接将高仿手机系统设置全屏截图 `images/1.webp`、`images/3.webp` 与动态指示手势合成为视频级傻瓜式教程，无控件树明文教学字样，直观演示受害者如何在系统页面逐步点开无障碍开关。
* **真实诱骗原话 / 界面文案**：原文无可读引导文本（全程采用 `assets/guide1.json` 拼接 `1.webp`/`3.webp` 纯视觉 Lottie 矢量动画指示点击步骤）。

#### 阶段 3：以 Chrome 更新为由诱开系统无障碍与「完成」打勾误导

* **行为序列与强迫交互**：
  1. 受害者按纯视觉动画引导进入 Android 系统「无障碍」列表及服务详情页，页面展示伪装服务名 `Google Chrome` 与来自 `text_accessibility_service_description` 的更新借口描述，宣称只有开启该服务才能完成浏览器升级。
  2. 受害者面对系统无障碍全权控制警告弹窗确认授权后，应用随即播放 `assets/complete.json`（18,056 字节）绿色对勾完成动效，向受害者制造「Chrome 更新已成功完成」的虚假闭环感知。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务描述文案（`text_accessibility_service_description`）】**
> * `"Turn on Chrome Update, to complete the update"`（开启 Chrome 更新，以完成更新）

![阶段 3 实景（同序列本机实拍参照）：Oscorp 同序列 7 帧真机 UTG 参照流转，展示系统 Accessibility 已下载应用列表页、服务开关详情页以及最终弹出的 Allow ... to have full control of your device?（含 View and control screen 与 View and perform actions 警告）授权弹窗形态](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：三权联锁防卸载、剪贴板劫持与银行覆盖层收割

* **行为序列与强迫交互**：
  1. 获权后，恶意服务立即联动单空格 `" "` 命名的设备管理器（`DeviceAdminReceiver` 类 `xohohifu`）实现列表视觉隐身与防卸载锁定，并结合 `NotificationListenerService`（`xowafa`）与默认短信能力全面截获二次验证（2FA）消息。
  2. 样本利用 `READ_CLIPS`、`WRITE_CLIPS`、`GET_CLIPS` 监控并篡改剪贴板内的加密货币钱包收款地址，同时利用 WebView 覆盖层劫持 400 余款银行与钱包应用登录密码输入框，并支持配合黑屏 VNC 实现远端手动接管转账。
* **真实诱骗原话 / 界面文案**：原文未披露运行时动态下发的银行覆盖层 HTML 具体钓鱼话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文容器与权限声明**：未加壳标准 APK（单 DEX 共 `2,686,852` 字节，无商用加壳特征），`AndroidManifest.xml` 共声明 35 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`ACTION_MANAGE_OVERLAY_PERMISSION`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CALL_LOG`、`READ_CLIPS`、`WRITE_CLIPS`、`GET_CLIPS`、`DISABLE_KEYGUARD`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`CAMERA`、`CALL_PHONE`。
* **Lottie 矢量动画教程与 AE 中文合成残迹**：`assets/guide1.json` 明确记录 `w=720, h=1432, fr=30, op=358`，由 Adobe After Effects 导出且内部合成名称保留中文 **`"合成 1"`**，内嵌外部图片引用 `images/1.webp` 与 `images/3.webp`，配合 `assets/complete.json` 构成零文本静态规避动画教程。
* **单空格设备管理器与公开调试签名**：利用公开调试密钥 `CN=Android Debug, OU=Android, O=Unknown, C=US`（`FA:C6:17:45:DC:09:03:78...`）签署冒充 `Chrome` 的安装包；将 `DeviceAdminReceiver`（`xohohifu`）标签置为单空格 `" "` 隐藏系统管理器列表显示；并混入 `inappstory.ru`、`toponad.com` 等三方广告 SDK 字符串混淆静态分布。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地样本库单包实测逆向归档）
* **真实下载样本**：
  * `Hook` APK / 加密归档包（MalwareBazaar 来源 · `ermak.apk` · SHA-256：`e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65`）：
    * 样本总库归档（APK）：[Hook_e29def53e832ca9c.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_e29def53e832ca9c.apk)
    * 样本总库归档（ZIP，密码 `infected`）：[Hook_e29def53e832_e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hook_e29def53e832_e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65.zip)
    * 本地解包样本：[e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e29def53e832ca9c/e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65.apk)
    * 本地加密归档包：[e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65.zip)
