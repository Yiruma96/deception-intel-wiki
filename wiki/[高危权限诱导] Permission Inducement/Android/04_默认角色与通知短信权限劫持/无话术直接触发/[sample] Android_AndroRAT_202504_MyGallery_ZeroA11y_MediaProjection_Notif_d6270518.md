# [sample] Android 2025-04 AndroRAT 仿相册应用 My Gallery（Manifest 零无障碍声明与通知监听及屏幕录制实样）

* **攻击类型**：高危权限诱导（仿冒私密相册应用诱导侧载，Manifest 不声明无障碍绑定，改以运行时全量权限、通知使用权跳转与 `MediaProjection` 虚拟显示录屏窃取隐私及双因素动态码）
* **活跃时间与地区**：首次捕获/归档于 `2025-04-20` · 地区与具体感染/涉案金额指标在原始档案中未披露（源自 `live_malwarebazaar` 在野恶意样本归档，关联事件：`[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马`）
* **涉事软件与样本**：
  * **恶意家族**：`AndroRAT`
  * **仿冒应用名称与包名**：桌面显示名 `My Gallery`（应用图标为含 `"Hot Girls"` 字样的女性剪影图），包名 `com.newapps.gallery.galleryapp`，原始交付文件名 `9452673652cee123f62a87f12e2894df.apk`（文件大小 `1,474,976` 字节）
  * **签名与结构特征**：包内含 `META-INF/CERT.RSA` 签名文件（实测共 301 个 ZIP 条目，单个未加壳 `classes.dex` 大小 `2,787,032` 字节）
  * **高危权限与组件**：AndroidManifest 声明 24 项权限，包括通知监听服务绑定（`BIND_NOTIFICATION_LISTENER_SERVICE`）、短信读写与接收（`READ_SMS`、`RECEIVE_SMS`）、相机（`CAMERA`）、录音（`RECORD_AUDIO`）与通话记录读取（`READ_CALL_LOG`）；DEX 命中 `MediaProjection`、`createVirtualDisplay`、`AccessibilityService` 及 `password`/`login`/`signin` 关键词
  * **样本哈希与本地总库路径**：SHA-256 `d62705186c488bb26fccdb1404931223a887004fd6704ac1483e599a15e92792` · 本地归档位于 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AndroRAT_d62705186c48_d62705186c488bb26fccdb1404931223a887004fd6704ac1483e599a15e92792.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AndroRAT_d62705186c488bb2.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（私密图库主题伪装）

* **行为序列与强迫交互**：
  1. 攻击者将 `AndroRAT` 远控木马封装为名为 `My Gallery` 的私密相册应用，并搭配带有 `"Hot Girls"` 文字及女性剪影的应用图标，吸引目标用户下载侧载。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者以私密相册应用 `My Gallery` 作为诱饵诱导目标用户侧载安装该恶意安装包。

#### 阶段 2：诱导侧载安装（规避 Manifest 无障碍静态绑定）

* **行为序列与强迫交互**：
  1. 用户安装 `9452673652cee123f62a87f12e2894df.apk`（`com.newapps.gallery.galleryapp`）。该样本在 `AndroidManifest.xml` 中未声明 `BIND_ACCESSIBILITY_SERVICE` 绑定，仅申报常规图库相关的文件访问及通讯、媒体、通知监听等 24 项权限，以规避仅针对无障碍声明的静态筛查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与权限授权（打包索取全量运行时权限与通知使用权）

* **行为序列与强迫交互**：
  1. 应用首次运行即触发系统权限授权总览界面（`Choose what to allow My Gallery to access`），将超出普通相册功能边界的 8 项高敏权限（文件媒体、定位、短信、电话、通话记录、麦克风、相机、通讯录）全部设为默认开启状态，诱导用户直接点击右下角 `Continue` 一键放行。
  2. 随后，木马主动调用系统通知使用权跳转逻辑（`notif_listener_jump`），将受害者引导至系统「通知使用权（Notification access / `ACCESS NOTIFICATION`）」设置界面授予 `NotificationListenerService` 权限，并进一步诱导批准 `MediaProjection` 屏幕录制授权。

![图 1：本样本实采界面 1（SHA-256 前缀 `d62705186c48` 真机/模拟器动态运行或包内实提画面）：真实记录 `AndroRAT` 运行期的诱导展示与权限请求状态（画面实景：系统权限页Choose what to allow My Gallery to access，列出Files and media、Location、SMS、Phone、Call logs、Microphone、Camera、Contacts开关(均为蓝色开启)，底部Cancel与Continue按钮）](../../../../assets/samples/android/d62705186c48_emu_step1.png)

![图 2：步骤 2（行为序列目标权限页 · Android 系统「通知使用权 ACCESS NOTIFICATION」与运行时敏感权限诱导流转参照）：不依赖无障碍服务，直接通过系统角色切换或高敏运行时权限组合接管短信验证码与通讯数据（画面实景：首帧为Access Setting应用页，随后弹窗Allow Antivirus Security to access your contacts?带Deny/Allow按钮；另有提示改用系统设置的弹窗及ACCESS NOTIFICATION通知使用权页面。）](../../../../assets/samples/android/162ee177dea9_utg_storyboard.png)

* **真实诱骗原话 / 界面文案**：

> **【本样本真机实采系统权限界面文案（图 1）】**
> * `"Choose what to allow My Gallery to access"`（选择允许 My Gallery 访问的内容）
> * `"Files and media - access photos, media, and files on your device"`（文件和媒体——访问您设备上的照片、媒体和文件）
> * `"Location - access this device's location"`（位置信息——访问此设备的位置）
> * `"SMS - send and view SMS messages"`（短信——发送和查看短信）
> * `"Phone - make and manage phone calls"`（电话——拨打和管理通话）
> * `"Call logs - read and write phone call log"`（通话记录——读取和写入通话记录）
> * `"Microphone - record audio"`（麦克风——录制音频）
> * `"Camera - take pictures and record video"`（相机——拍摄照片和录制视频）
> * `"Contacts - access your contacts"`（通讯录——访问您的联系人）
> * `"Cancel"` / `"Continue"`（取消 / 继续）

#### 阶段 4：窃密与监控收割（通知 OTP 截获与虚拟显示录屏）

* **行为序列与强迫交互**：
  1. 凭借已获取的 `NotificationListenerService` 通知监听能力与短信/通话权限，木马在后台持续截获全部聊天消息通知与银行验证码（OTP）。
  2. 结合 `MediaProjection` 与 `createVirtualDisplay` 虚拟显示屏幕捕获原语，木马实时窃取并回传受害者屏幕画面、音视频采集内容与通讯记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **“清单零声明但 DEX 含原语”的混合能力结构**：本地字节核验确认该 APK 共含 301 个 ZIP 条目，单 `classes.dex` 体积为 `2,787,032` 字节且无商用加壳特征。尽管 `AndroidManifest.xml` 未静态绑定无障碍服务，但 DEX 字节码内仍实测命中 `AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection`（`mediaprojection_capture`）、`createVirtualDisplay`（`virtual_display`）、`notif_listener_jump` 以及 `password`、`login`、`signin` 等敏感凭据相关字符串。
* **相册身份与权限面的显著越界**：普通图库应用仅需媒体存储读取权限，而 `com.newapps.gallery.galleryapp` 却在 Manifest 中声明了 24 项权限，覆盖 `BIND_NOTIFICATION_LISTENER_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`CAMERA`、`RECORD_AUDIO`、`READ_CALL_LOG` 等全套远控窃密接口。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原样本档案未附独立公开网页分析链接（关联主事件档案：`[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马`）
* **真实下载样本**：
  * [MalwareBazaar 样本归档 (`d62705186c488bb26fccdb1404931223a887004fd6704ac1483e599a15e92792`)](https://bazaar.abuse.ch/sample/d62705186c488bb26fccdb1404931223a887004fd6704ac1483e599a15e92792/)
  * 完整 SHA-256：`d62705186c488bb26fccdb1404931223a887004fd6704ac1483e599a15e92792`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AndroRAT_d62705186c48_d62705186c488bb26fccdb1404931223a887004fd6704ac1483e599a15e92792.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AndroRAT_d62705186c488bb2.apk`
