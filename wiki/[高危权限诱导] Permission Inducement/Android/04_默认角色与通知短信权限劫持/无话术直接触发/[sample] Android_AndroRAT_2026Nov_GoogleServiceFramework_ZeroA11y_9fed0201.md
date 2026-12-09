# [sample] Android 2026-11 AndroRAT 伪装 Google Service Framework 免无障碍清单却内置录屏与虚拟屏及锁屏 DEX 原语实样

* **攻击类型**：高危权限诱导（仿冒系统服务 `Google Service Framework` 诱导侧载，Manifest 免声明无障碍与设备管理绑定以绕过静态无障碍检测，借助 `SDK 22` 旧权限模型与 DEX 内置录屏、虚拟屏、锁屏检查原语实施远控窃密）
* **活跃时间与地区**：首次捕获/归档于 `2026-11-18` · 地区与具体感染/涉案金额指标在原始档案中未披露（源自 `MalwareBazaar_Live_2026` 在野恶意样本归档，与同日同簇样本 `e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10` 结构一致；关联事件：`[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马`）
* **涉事软件与样本**：
  * **恶意家族**：`AndroRAT`（开源远控变体）
  * **仿冒应用名称与包名**：对外显示标签冒充 `Google Service Framework`，开源默认包名 `com.example.reverseshell2`，原始交付文件名 `test2.apk`（`targetSdk=22`，文件大小 `2,332,330` 字节）
  * **签名证书与包体结构**：证书 Subject 为 `Common Name: Android Debug, Organizational Unit: Android, Organization: US, Locality: US, State/Province: US, Country: US`（证书文件 `META-INF/ANDROIDD.RSA`，共 710 个 ZIP 条目，单个未加壳 `classes.dex` 大小 `4,039,744` 字节）
  * **高危权限与组件**：AndroidManifest 声明 17 项权限（未静态声明 `BIND_ACCESSIBILITY_SERVICE` 或设备管理/VPN 服务，核心业务含 16 项主要申请权限），覆盖 `SYSTEM_ALERT_WINDOW`、`CAMERA`、`RECORD_AUDIO`、`READ_CALL_LOG`、`READ_SMS`；DEX 命中 `AccessibilityService`、`a11y_find_by_id`、`a11y_find_by_text`、`keyguard_pin_check`、`mediaprojection_capture`、`type_accessibility_overlay`、`virtual_display` 及 `cvv`/`bank`/`webview` 字符串
  * **样本哈希与本地总库路径**：APK SHA-256 `9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031`（原始加密归档 ZIP SHA-256 `74a3ea19d0d160d7e06c6ea2ab3a084305d26a978024cfdc32987c35b5422008`） · 本地归档位于 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AndroRAT_9fed0201321e_9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AndroRAT_9fed0201321ea492.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（伪造 `Google Service Framework` 系统标签）

* **行为序列与强迫交互**：
  1. 攻击者直接套用 GitHub 开源反向 Shell 项目 `com.example.reverseshell2`，仅将其应用显示标签改名为系统核心框架 `Google Service Framework`，以此掩护恶意远控属性并诱导用户信任安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者将对外标签伪装为系统组件 `Google Service Framework`，规避用户对常规第三方未知应用的警惕心理。

#### 阶段 2：诱导侧载安装（低 `SDK 22` 与零无障碍清单绕过）

* **行为序列与强迫交互**：
  1. 受害者下载并侧载 `test2.apk`（`2,332,330` 字节）。该安装包不在 Manifest 中声明 `BIND_ACCESSIBILITY_SERVICE` 与设备管理绑定，且 `targetSdk` 设定为 `22`，以降低静态无障碍扫描命中率并配合旧版权限模型集中拿权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与权限授权（集中权限放行与通知/录屏诱导）

* **行为序列与强迫交互**：
  1. 在真机/模拟器运行期，应用启动后直接拉起安卓兼容性权限审批页（`Choose what to allow Google Service Framework to access`），预先将相机、文件媒体、短信、定位、通话记录、麦克风与电话 7 项权限开关全部拨至开启状态，诱导受害者点击 `Continue` 一键授出全量隐私与通信权限。
  2. 在后续运行流转中，样本结合不依赖 Manifest 无障碍声明的交互路径引导开启通知读取权（`ACCESS NOTIFICATION`）或触发录屏授权确认，完成高敏数据与屏幕内容的监听授权。

![图 1：本样本实采界面 1（SHA-256 前缀 `9fed0201321e` 真机/模拟器动态运行或包内实提画面）：真实记录 `AndroRAT` 运行期的诱导展示与权限请求状态（画面实景：安卓运行时权限弹窗，标题为「Choose what to allow Google Service Framework to access」，列出相机、SMS、定位等七项开关，底部为 Cancel 与 Continue 按钮）](../../../../assets/samples/android/9fed0201321e_emu_step1.png)

![图 2：步骤 2（行为序列目标权限页 · Android 系统「通知使用权 ACCESS NOTIFICATION」与运行时敏感权限诱导流转参照）：不依赖无障碍服务，直接通过系统角色切换或高敏运行时权限组合接管短信验证码与通讯数据（画面实景：首帧为Access Setting应用页，随后弹窗Allow Antivirus Security to access your contacts?带Deny/Allow按钮；另有提示改用系统设置的弹窗及ACCESS NOTIFICATION通知使用权页面。）](../../../../assets/samples/android/162ee177dea9_utg_storyboard.png)

* **真实诱骗原话 / 界面文案**：

> **【本样本真机实采系统权限界面文案（图 1）】**
> * `"Choose what to allow Google Service Framework to access"`（选择允许 Google Service Framework 访问的内容）
> * `"Camera - take pictures and record video"`（相机——拍摄照片和录制视频）
> * `"Files and media - access photos, media, and files on your device"`（文件和媒体——访问您设备上的照片、媒体和文件）
> * `"SMS - send and view SMS messages"`（短信——发送和查看短信）
> * `"Location - access this device's location"`（位置信息——访问此设备的位置）
> * `"Call logs - read and write phone call log"`（通话记录——读取和写入通话记录）
> * `"Microphone - record audio"`（麦克风——录制音频）
> * `"Phone - make and manage phone calls"`（电话——拨打和管理通话）
> * `"Cancel"` / `"Continue"`（取消 / 继续）

#### 阶段 4：窃密与远控收割（音视频窃听、反向 Shell 与屏幕/银行数据监控）

* **行为序列与强迫交互**：
  1. 样本在后台运行反向 Shell 通道，静默执行拍照（`CAMERA`）、录音（`RECORD_AUDIO`）、读取短信（`READ_SMS`）与通话记录（`READ_CALL_LOG`）等远控指令。
  2. 借助 DEX 内保留的 `mediaprojection_capture`、`virtual_display`、`keyguard_pin_check` 与 `type_accessibility_overlay` 能力以及 `cvv`/`bank`/`webview` 相关模块，可实施屏幕捕获、锁屏状态探测及金融凭据相关攻击。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **开源远控低门槛武器化特征**：直接打包 GitHub 开源 `com.example.reverseshell2` 模板并将桌面显示名修改为 `Google Service Framework`，签名证书仍为通用 `Android Debug` 测试证书（`OU=Android, O=US, L=US, ST=US, C=US`，证书文件 `META-INF/ANDROIDD.RSA`）。
* **清单静默但 DEX 原语完整**：未加壳的单 `classes.dex`（`4,039,744` 字节）虽未在 Manifest 注册 `BIND_ACCESSIBILITY_SERVICE`，但代码层面完整保留 `AccessibilityService`、`a11y_find_by_id`、`a11y_find_by_text`、`keyguard_pin_check`、`mediaprojection_capture`、`type_accessibility_overlay`、`virtual_display` 与 `cvv`/`bank`/`webview` 关键词，并声明了 `SYSTEM_ALERT_WINDOW` 悬浮窗权限。
* **同簇同构样本对照**：经包内字节与条目比对，本样本与 `e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10`（`test5.apk`）属同簇重打包变体，两者文件大小（`2,332,330` 字节）、ZIP 条目数（710 项）、DEX 字节大小（`4,039,744` 字节）与权限声明完全一致，仅压缩封包时间戳及 SHA-256 哈希不同。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原样本档案未附独立公开网页分析链接（关联主事件档案：`[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马`）
* **真实下载样本**：
  * [MalwareBazaar 样本归档 (`9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031`)](https://bazaar.abuse.ch/sample/9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031/)
  * 完整 SHA-256：`9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AndroRAT_9fed0201321e_9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AndroRAT_9fed0201321ea492.apk`
