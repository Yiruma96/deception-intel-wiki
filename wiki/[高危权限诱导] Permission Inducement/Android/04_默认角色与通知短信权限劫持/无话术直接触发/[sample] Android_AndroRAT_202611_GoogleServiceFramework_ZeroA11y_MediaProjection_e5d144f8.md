# [sample] Android 2026-11 AndroRAT 仿冒 Google Service Framework 降级 SDK 22 绕过动态授权并集成录屏与虚拟显示实样

* **攻击类型**：高危权限诱导（仿冒谷歌系统核心服务 `Google Service Framework` 诱导侧载，刻意将 `targetSdk` 降级至 `22` 规避运行时逐项弹窗，且在 Manifest 未声明无障碍绑定的情况下内置录屏、虚拟显示及无障碍覆盖原语）
* **活跃时间与地区**：首次捕获/归档于 `2026-11-18` · 地区与具体感染/涉案金额指标在原始档案中未披露（源自 `live_malwarebazaar` 在野恶意样本归档，与同日同簇样本 `9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031` 结构一致；关联事件：`[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马`）
* **涉事软件与样本**：
  * **恶意家族**：`AndroRAT`（开源远控模板二次打包变体）
  * **仿冒应用名称与包名**：桌面显示名伪装为 `Google Service Framework`，直接沿用未修改的开源模板包名 `com.example.reverseshell2`，原始交付文件名 `test5.apk`（`targetSdk=22`，文件大小 `2,332,330` 字节）
  * **签名证书与包体结构**：`CN=Android Debug` 调试证书签名（证书文件 `META-INF/ANDROIDD.RSA`，共 710 个 ZIP 条目，单个未加壳 `classes.dex` 大小 `4,039,744` 字节）
  * **高危权限与组件**：AndroidManifest 声明 17 项权限（未静态声明 `BIND_ACCESSIBILITY_SERVICE`），包含 `SYSTEM_ALERT_WINDOW`、读取短信（`READ_SMS`）、读取通话记录（`READ_CALL_LOG`）、录音（`RECORD_AUDIO`）与相机（`CAMERA`）；DEX 命中 `AccessibilityService`、`MediaProjection`、`createVirtualDisplay`、`type_accessibility_overlay`、`keyguard_pin_check`、`a11y_find_by_id`、`a11y_find_by_text` 及 `cvv`/`bank`/`webview` 关键词
  * **样本哈希与本地总库路径**：SHA-256 `e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10` · 本地归档位于 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AndroRAT_e5d144f829df_e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AndroRAT_e5d144f829df4216.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（仿冒系统服务与补丁组件）

* **行为序列与强迫交互**：
  1. 攻击者将开源远控工具包外层显示名修改为系统级组件名称 `Google Service Framework`，搭配绿色安卓机器人图标，假借「系统组件补丁」名义诱导用户接收并侧载安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者以系统组件补丁与 `Google Service Framework` 身份名义诱骗用户侧载安装恶意 APK。

#### 阶段 2：诱导侧载安装（利用低 `targetSdk=22` 模型压低权限警示）

* **行为序列与强迫交互**：
  1. 受害者安装 `test5.apk`（包名 `com.example.reverseshell2`）。由于攻击者将 `targetSdk` 压低至 `22`（对应 Android 5.1 权限模型）且在 Manifest 中不声明 `BIND_ACCESSIBILITY_SERVICE`，样本在旧版环境或兼容性打包状态下可一次性捆绑获取基础通讯与存储权限，规避运行期敏感操作逐项确认的强阻力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与权限授权（集中列表一键放行与录屏/通知诱导）

* **行为序列与强迫交互**：
  1. 在较新版本 Android 系统的兼容性运行环境下，应用首次启动即弹出统一权限确认页（`Choose what to allow Google Service Framework to access`），将相机、文件媒体、短信、定位、通话记录、麦克风、电话共 7 组敏感权限全部预置为开启状态，配合 `Google Service Framework` 系统级名称引导用户点击 `Continue` 全部放行。
  2. 在进入功能运行后，样本进一步诱导用户授予 `MediaProjection` 屏幕录制或系统通知读取等高敏访问权限，为后续后台监控铺路。

![图 1：本样本实采界面 1（SHA-256 前缀 `e5d144f829df` 真机/模拟器动态运行或包内实提画面）：真实记录 `AndroRAT` 运行期的诱导展示与权限请求状态（画面实景：深色背景上弹出 Choose what to allow Google Service Framework to access 权限列表，含 Camera、Files and media、SMS、Location、Call logs、Microphone、Phone 开关，底部有 Cancel 和 Continue 按钮。）](../../../../assets/samples/android/e5d144f829df_emu_step1.png)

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

#### 阶段 4：窃密、监控与远控收割（反向 Shell 回连、虚拟屏监控与银行敏感字段）

* **行为序列与强迫交互**：
  1. 获权后，木马建立 `com.example.reverseshell2` 对应的反向 Shell 远控通道，持续外传设备文件、短信记录、通话记录及实时音视频数据。
  2. 借助 DEX 中集成的 `MediaProjection` 与 `createVirtualDisplay` 能力监控屏幕画面及锁屏状态（`keyguard_pin_check`），并具备悬浮窗及银行/CVV 关键词相关的窃密与控制能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **模板包名与调试证书粗放伪装**：该样本直接保留 GitHub 开源反向 Shell 示例包名 `com.example.reverseshell2`，并使用 `CN=Android Debug` 默认调试私钥（证书路径 `META-INF/ANDROIDD.RSA`）签署，同时将对外应用标签设为 `Google Service Framework` 与 `targetSdk=22`，呈现典型的低门槛二次打包远控特征。
* **清单零无障碍声明与 DEX 6 项核心原语并存**：本地二进制分析显示包体共 710 个条目，含 1 个未加壳 `classes.dex`（`4,039,744` 字节）。Manifest 声明 17 项权限（包含 `SYSTEM_ALERT_WINDOW`、`READ_SMS`、`READ_CALL_LOG`、`RECORD_AUDIO`、`CAMERA`）且未声明 `BIND_ACCESSIBILITY_SERVICE`，但 DEX 字节码实际命中 `AccessibilityService`、`MediaProjection`（`mediaprojection_capture`）、`createVirtualDisplay`（`virtual_display`）、`type_accessibility_overlay`、`keyguard_pin_check`、`a11y_find_by_id`、`a11y_find_by_text` 以及 `cvv`/`bank`/`webview` 等字符串。
* **同簇双包重复投递**：该样本与同日捕获的 `9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031`（`test2.apk`）具有完全一致的文件体积（`2,332,330` 字节）、ZIP 条目数（710 项）、DEX 字节大小（`4,039,744` 字节）与权限集合，仅封包时间戳与最终 SHA-256 哈希存在差异。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原样本档案未附独立公开网页分析链接（关联主事件档案：`[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马`）
* **真实下载样本**：
  * [MalwareBazaar 样本归档 (`e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10`)](https://bazaar.abuse.ch/sample/e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10/)
  * 完整 SHA-256：`e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AndroRAT_e5d144f829df_e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AndroRAT_e5d144f829df4216.apk`
