# [sample] KoSpy（APT37）仿冒 KakaoTalk 安全组件以假 Google Play 权限页诱导授信窃密（3ca78cec）

* **攻击类型**：APT 移动间谍软件与高危权限诱导 · 朝鲜 APT37（ScarCruft）`KoSpy` 家族仿冒国民即时通讯软件安全更新组件，借伪造 Google Play 权限页强制索取全盘存储、短信与屏幕录制权限
* **活跃时间与地区**：MalwareBazaar 首次捕获时间 `2025-03-14 10:19:19`（Lookout 安全报告于 `2025-03` 披露）· 针对韩国及韩语目标人群
* **涉事软件与样本**：伪装应用 `카카오 보안`（Kakao Security，包名 `com.kakao.update`，`minSdk=26` / `targetSdk=32`）；恶意家族 `KoSpy（APT37）`；独立 Firebase 云控项目 ID `google_app_id = 1:279310321202:android:746eb2eafb4eb03e985e2b`；高危权限 `MANAGE_EXTERNAL_STORAGE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`DUMP`、`RECEIVE_BOOT_COMPLETED`；关键高危 API `MediaProjection`（`createScreenCaptureIntent`）、`createVirtualDisplay`、`PackageInstaller$Session`、`InMemoryDexClassLoader`、`DexClassLoader`、`AccessibilityNodeInfo`；样本 SHA-256 `3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21`（本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/KoSpy_(APT37)_3ca78cecb854_3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/KoSpy_(APT37)_3ca78cecb854ac65.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：鱼叉消息投递与国民即时通讯品牌仿冒

* **行为序列与强迫交互**：
  1. 攻击者向韩国定向目标投递仿冒国民社交软件 KakaoTalk 官方安全升级或账号保护提示的诱导消息，引导目标侧载安装名为 `카카오 보안`（Kakao Security，包名 `com.kakao.update`）的恶意 APK。
* **真实诱骗原话 / 界面文案**：原文未披露鱼叉投递消息逐字原文，安装包在系统桌面与授权界面均以韩文 `카카오 보안` 冒充 Kakao 官方安全组件。

#### 阶段 2：冷启动伪造 Google Play 权限页阻塞索权

* **行为序列与强迫交互**：
  1. 与部分带正常功能掩护的商店变体不同，本样本无任何真实业务界面，冷启动即停留在高度仿冒 `Google Play` 样式的阻塞式权限说明页，将后台驻留、存储扫描、手机数据与短信读取包装为「云端实时查杀恶意软件与识别短信钓鱼」。
  2. 界面底部将 `CANCEL` 按钮置灰弱化并高亮 `ALLOW` 按钮；用户点击后立即连续弹出系统级高危授权框，包括「忽略电池优化 / 始终在后台运行」、全盘文件管理（`MANAGE_EXTERNAL_STORAGE`）、全量短信读写与 `MediaProjection` 录屏授权。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Google Play 权限诱导页逐字文案（本样本实拍核验）】**
> * `"For safe use, please allow access to your device. Denying permission may cause it to no longer function as intended."`（「为了安全使用，请允许访问您的设备。拒绝权限可能导致应用无法按预期正常运行。」）
> * `Background Activity`: `"Scan apps and files on the Cloud server in real-time to promptly respond to any new malware."`（「实时在云服务器扫描应用与文件，以及时响应任何新型恶意软件。」）
> * `Storage`: `"This scans malware and unnecessary files."`（「用于扫描恶意软件和不必要的文件。」）
> * `Phone`: `"Manage apps efficiently by checking size of app data."`（「通过检查应用数据大小高效管理应用。」）
> * `SMS`: `"This analyzes received text messages and detects Smishing messages among them."`（「用于分析接收到的短信并检测其中的短信钓鱼消息。」）
> * 底部操作项：`CANCEL`（灰显）/ `ALLOW`（高亮）
>
> **【系统后台驻留授权弹窗（浮现于假诱导页之上）】**
> * `"Let app always run in background? Allowing 카카오 보안 to always run in the background may reduce battery life. You can change this later from Settings > Apps & notifications."`（「允许应用始终在后台运行？允许 카카오 보안 始终在后台运行可能会缩短电池续航。您稍后可在“设置 > 应用和通知”中更改此设置。」）

![阶段 2 实景（本机实拍 1）：KoSpy（3ca78cecb854）冷启动展示仿冒 Google Play 品牌标识的权限诱导页，以云端查杀与防短信钓鱼名义要求点击 ALLOW](../../../../assets/samples/android/3ca78cecb854_emu_step1.png)

![阶段 2 实景（本机实拍 2）：同一仿冒 Google Play 诱导页背景上弹出「Let app always run in background?」系统弹窗，请求允许「카카오 보안」始终后台运行](../../../../assets/samples/android/3ca78cecb854_emu_step2.png)

#### 阶段 3：Firebase 云控分池校验与动态载荷加载

* **行为序列与强迫交互**：
  1. 样本连接独立的 Firebase 云控项目（`1:279310321202:android:746eb2eafb4eb03e985e2b`，与同家族 `com.tool.updater` 所用项目隔离管理），在规避模拟器环境后拉取加密的启停开关与二阶段 C2 配置，并上报设备已获权状态清单（`pref`）。
  2. 具备通过 `InMemoryDexClassLoader`、`DexClassLoader` 及 `PackageInstaller$Session` 动态加载扩展功能插件的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：实时屏幕录制与全量短信、文件窃密

* **行为序列与强迫交互**：
  1. 获权后，间谍载荷调用 `MediaProjection#createScreenCaptureIntent` 与 `createVirtualDisplay` 实时截取或录制受害者屏幕画面（重点针对真实 KakaoTalk 聊天与邮件内容）。
  2. 结合 `READ_SMS`、`RECEIVE_SMS` 与 `MANAGE_EXTERNAL_STORAGE` 权限，持续收割全量短信记录与设备全盘敏感文档并向云端回传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 基础特征**：
  * 未加壳单 DEX 结构（DEX 大小 1.99 MB），兼容 `minSdk=26` / `targetSdk=32`。
* **Manifest 高危权限与组件特征**：
  * 声明完整短信收割与全盘存储权限组合：`MANAGE_EXTERNAL_STORAGE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`DUMP`、`RECEIVE_BOOT_COMPLETED`。
  * 本地静态清单未直接声明 `BIND_ACCESSIBILITY_SERVICE` 或 `AccessibilityService` 服务组件，但 DEX 字节层实测命中 `AccessibilityNodeInfo`、`MediaProjection`、`createVirtualDisplay`、`PackageInstaller$Session`、`InMemoryDexClassLoader` 与 `DexClassLoader`。
* **分池基础设施特征**：
  * 使用独立 Firebase `google_app_id`（`1:279310321202:android:746eb2eafb4eb03e985e2b`），与同日捕获的商店伪装样本 `com.tool.updater`（项目编号 `552019718209`）实现行动分池隔离，但底层共用一致的 Firebase 配置拉取与内存 DEX 加载架构。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（3ca78cecb854）](https://bazaar.abuse.ch/sample/3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21)
* **真实下载样本**：
  * MalwareBazaar：[https://bazaar.abuse.ch/sample/3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21](https://bazaar.abuse.ch/sample/3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21)
  * SHA-256：`3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/KoSpy_(APT37)_3ca78cecb854_3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21.zip`
  * 本地 APK 载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/KoSpy_(APT37)_3ca78cecb854ac65.apk`
