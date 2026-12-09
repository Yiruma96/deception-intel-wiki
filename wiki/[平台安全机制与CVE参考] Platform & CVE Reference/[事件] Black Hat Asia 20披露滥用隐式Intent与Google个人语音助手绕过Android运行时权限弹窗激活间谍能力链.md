# [事件] Black Hat Asia 20披露滥用隐式Intent与Google个人语音助手绕过Android运行时权限弹窗激活间谍能力链

* **攻击类型**：Android 跨组件信任传递漏洞与权限旁路 · 零敏感权限应用滥用 Google 相机暴露的导出 Activity 与语音助手同源 Intent Action 绕过运行时授权弹窗实施隐蔽偷拍、静音、锁屏拍摄、地理追踪与通话窃听
* **活跃时间与地区**：2020 年 3 月（Black Hat Asia 2020 披露，Checkmarx 安全研究团队 Erez Yalon 报告；漏洞披露与修复时间线为 **2019 年 7 月 4 日**提交完整报告与 PoC 至 Google Android 安全团队 → 7 月 13 日初评 Moderate → 7 月 18 日补充反馈 → 7 月 23 日升级为 High → **8 月 1 日**分配 **CVE-2019-2234** 并确认影响其他 Android 厂商 → 8 月 18 日通知多家厂商 → 8 月 29 日三星确认受影响 → 2019 年 7 月通过 Play Store 更新 Google Camera 修复，2019 年 11 月 Google 与三星批准公开披露；媒体传播量超 **190 万次观看**） · 全球受影响 Android 设备（Google Pixel 及三星等主流厂商机型）
* **涉事软件与样本**：
  * **漏洞编号**：`CVE-2019-2234`
  * **受波及系统组件**：Google Camera 应用、Google Personal Assistant（个人语音助手）触发链路、三星等 Android 厂商相机组件
  * **零权限恶意 PoC 涉用敏感能力**：不声明 `CAMERA`、`RECORD_AUDIO` 与静音权限，仅借导出组件与 `adjustStreamVolume(ADJUST_LOWER)`、`Proximity Sensor`（接近传感器）及可选 `STORAGE` 权限实现间谍级采集

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：零敏感权限伪装上架与导出组件探测

* **行为序列与强迫交互**：
  1. 攻击者开发表面无害且**不申请任何危险权限**（特别是不申请 `CAMERA` 相机、录音或定位权限）的流氓应用诱导用户安装，令用户在安装及首次使用时完全不会遇到可疑的运行时敏感权限弹窗。
  2. 研究揭示该攻击面源于对 Google Camera 应用中导出 Activity（Exported Activities）的审计：原本 Google 个人语音助手（Google PA）在收到用户语音指令（如自拍）后，会发送携带特定 Action 的 Intent 给已持有完备硬件权限的 Camera 应用直接执行，但 Camera 应用并未校验调用方身份，任意第三方零权限应用均可直接向其发起同类 Intent 调用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：无感调起相机接口与持久化待命

* **行为序列与强迫交互**：
  1. 恶意应用无需自行弹出系统相机权限请求框，直接构造并发送隐式/显式 Intent 调用 Google Camera 暴露的拍摄与录像 Action。
  2. 调用 `android.media.action.VIDEO_CAMERA` 后，Google Camera 会被立即启动并**直接开始录制视频**；附加 `android.intent.extra.USE_FRONT_CAMERA` 可自由指定前置或后置摄像头，附加 `android.intent.extra.TIMER_DURATION_SECONDS` 可设定拍照倒计时（硬编码最低 3 秒）。
  3. 借由系统 Camera 应用本身常驻等待正确 Intent 的特性，恶意应用建立了天然的持久化唤醒能力——即便受害者关闭前台应用、熄灭屏幕甚至处于锁屏状态，恶意应用仍可通过特定安全相机 Action（如 `STILL_IMAGE_CAMERA_SECURE`、`IMAGE_CAPTURE_SECURE`）触发拍摄与录像。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：多传感器协同伪装与静默消除感官察觉（Stealth）

* **行为序列与强迫交互**：
  1. **静音消除快门声**：零权限应用虽无法直接调用系统静音权限关闭音量，但攻击者发现可循环调用音频接口 `adjustStreamVolume` 并传入 `ADJUST_LOWER` 标志，逐格将媒体/系统音量持续调低直至完全静音，彻底掩盖拍照快门声与录像提示音。
  2. **接近传感器规避屏幕曝光**：为防止拍摄瞬间点亮屏幕并显示相机预览界面引起受害者警觉，恶意应用读取设备**接近传感器（Proximity Sensor）**状态，专门等待传感器被遮挡（例如手机被装入口袋或屏幕朝下放置）的时机再触发拍摄。
  3. **存储权限接管媒体文件**：若恶意应用同时申请了普遍易被用户放行的 `STORAGE` 存储权限（演讲引用 Pew Research Center 2015 年 11 月 10 日数据提及存储权限授权率达 54%），即可直接读取并外传刚刚偷拍生成的照片/视频及设备既有媒体资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：EXIF 实时地理追踪与通话场景贴耳窃听收割

* **行为序列与强迫交互**：
  1. **无定位权限实现实时地理追踪**：即便恶意应用未声明位置权限，通过静默触发 Google Camera 拍摄照片并读取照片内嵌的地理位置元数据，受害者手机即可被转化为持续回传位置的实时追踪器。
  2. **通话期间贴耳语音窃听**：再次结合接近传感器信号，当系统检测到用户接打电话将手机贴近耳部（传感器被遮挡且处于通话场景）时，恶意应用趁机拉起录像接口持续录制音频与画面，直接窃听受害者的私密语音通话内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Google Camera 暴露的导出 Activity 与映射类**：
  * `com.google.android.apps.camera.legacy.app.activity.main.CameraActivity`
  * `com.android.camera.CameraLauncher` / `CameraActivity` / `activity.CaptureActivity` / `VideoCamera` / `CameraImageActivity` / `CameraVideoShortcutActivity` / `CameraDeepLinkActivity` / `SecureCameraActivity`
  * `com.google.android.apps.camera.legacy.app.activity.CaptureActivity` / `CameraImageActivity` / `CameraDeepLinkActivity` / `SecureCameraActivity`
  * `com.google.android.apps.camera.legacy.app.settings.CameraSettingsActivity`
  * `com.google.android.apps.camera.legacy.app.refocus.ViewerActivity`
  * `com.google.android.apps.camera.photobooth.activity.PhotoboothActivity`
  * `com.google.android.libraries.social.licenses.LicenseMenuActivity`
* **可被零权限应用直接触发的 Intent Action 与 Extra 参数**：
  * **Actions**：
    * `android.media.action.IMAGE_CAPTURE`
    * `android.media.action.IMAGE_CAPTURE_SECURE`
    * `android.media.action.STILL_IMAGE_CAMERA`
    * `android.media.action.STILL_IMAGE_CAMERA_SECURE`
    * `android.media.action.VIDEO_CAPTURE`
    * `android.media.action.VIDEO_CAMERA`（触发后立即启动相机并开始录像）
  * **Extras**：
    * `android.intent.extra.USE_FRONT_CAMERA`（指定切换前置或后置摄像头）
    * `android.intent.extra.TIMER_DURATION_SECONDS`（指定拍摄倒计时，硬编码最小 3 秒）
* **无权限快门静音与隐蔽触发原语**：
  * 音量降噪：`adjustStreamVolume` 配合 `ADJUST_LOWER` 标志循环压低音量至静音状态，绕过直接静音权限限制。
  * 传感器门控：监听 `Proximity Sensor`（接近传感器）遮挡事件，专挑屏幕被遮盖或处于贴耳通话状态时向系统相机发送捕获 Intent。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hey Google, Activate Spyware! - Black Hat Asia 20](https://i.blackhat.com/asia-20/Friday/asia-20-Yalon-Hey-Google-Activate-Spyware.pdf)
