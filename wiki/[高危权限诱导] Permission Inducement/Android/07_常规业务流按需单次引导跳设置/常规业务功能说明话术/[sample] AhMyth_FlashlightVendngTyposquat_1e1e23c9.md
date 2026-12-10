# [sample] AhMyth（com.android.vendng / 1e1e23c9）仿冒 Google Play 包名手电筒弹窗诱导与社交应用定向监听样本剖析

* **攻击类型**：高危权限诱导 · 仿冒系统包名（Typosquatting）+ 礼貌可取消弹窗掩护下的无障碍社交应用定向监听木马
* **活跃时间与地区**：2024 年在野捕获样本（本机分析日期 2026-12-06）· 具体投放地区与感染量未在单包档案中披露
* **涉事软件与样本**：桌面伪装应用名 `Flashlight`（手电筒 / 来电闪光工具）；仿冒 Google Play 拼写包名 `com.android.vendng`（较官方 `com.android.vending` 少字母 `i`）；恶意家族 `AhMyth`；无障碍服务名 `Flashlight`（`android:description` 直接复用 `@string/app_name`）；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES` 等（共声明 35 项权限）；SHA-256 `1e1e23c920eeaca8e9ffc1f946fcb978fa2419815b7b5dcf9a1cca9b934f8c4b`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_1e1e23c920eeaca8.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：手电筒工具伪装与高仿包名掩护

* **行为序列与强迫交互**：
  1. 样本以常见高频实用工具 `Flashlight`（手电筒，界面含 SOS 开关、设置齿轮与 `Blinking Speed : 0` 滑块）作为外壳伪装，降低用户安装疑虑。
  2. 包名采用精确拼写仿冒（Typosquatting）的 `com.android.vendng`，在视觉与字符串检索中贴近 Google Play 商店包名 `com.android.vending`，用于混淆视听。
* **真实诱骗原话 / 界面文案**：原文未披露分发下载渠道话术。

#### 阶段 2：冷启动连环权限请求与电池后台豁免诱导

* **行为序列与强迫交互**：
  1. 启动 `Flashlight` 主界面后，应用立即在冷启动阶段连续弹出多轮权限申请弹窗。
  2. 首步弹窗即请求忽略电池优化（`RequestIgnoreBattery`），以手电筒应用需在后台持续运行为由诱导用户点击 `Allow`。
  3. 紧随其后依次向受害者连续索要相机（拍照录像）、设备定位、麦克风录音、通讯录联系人及拨打与管理通话等敏感运行时权限，期间伴随空通知驻留。
* **真实诱骗原话 / 界面文案**：

> **【系统电池优化豁免与连续运行时权限弹窗实录（真机 UTG 实采）】**
> * `"Let app always run in background? Allowing Flashlight to always run in the background may reduce battery life."`（允许应用始终在后台运行吗？允许 Flashlight 始终在后台运行可能会缩短电池续航。）
> * `"Allow Flashlight to take pictures and record video?"`（允许 Flashlight 拍摄照片和录制视频吗？）
> * `"Allow Flashlight to access this device's location?"`（允许 Flashlight 访问此设备的位置信息吗？）
> * `"Allow Flashlight to record audio?"`（允许 Flashlight 录制音频吗？）
> * `"Allow Flashlight to access your contacts?"`（允许 Flashlight 访问您的通讯录吗？）
> * `"Allow Flashlight to make and manage phone calls?"`（允许 Flashlight 拨打和管理电话吗？）

![阶段 2 实景（本机实拍）：真机 UTG 8 帧实采，展示在 Flashlight 深蓝手电筒界面上方依次弹出后台运行豁免及相机、定位、录音、通讯录、电话连续权限请求弹窗](../../../../assets/samples/android/1e1e23c920ee_utg_storyboard.png)

#### 阶段 3：夹带可取消英文弹窗跳转系统无障碍列表

* **行为序列与强迫交互**：
  1. 在连续运行时权限弹窗之中，恶意应用夹带一条原生英文 `AlertDialog`，仅以「请允许无障碍权限以继续」为由诱导用户点击 `Yes`，随后直接跳转至系统无障碍设置列表。
  2. 与强阻断恶意软件不同，该弹窗提供正常的取消按钮（允许用户拒绝并降级停留），未采用空白/换行推挤、同形异义字或伪造 `isAccessibilityTool` 等界面排版对抗手法。
  3. 在系统无障碍列表中，服务的 `android:description` 直接复用 `@string/app_name`，仅显示为无害的 `Flashlight`，未披露任何真实权限用途。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（应用内原生 AlertDialog 弹窗）】**
> * 英文原生弹窗仅以「请允许无障碍权限以继续」为由诱导用户点击确认按钮跳转系统设置。
>
> **【系统无障碍列表服务描述（复用 `@string/app_name`）】**
> * `"Flashlight"`（手电筒）

#### 阶段 4：定向监听社交聊天软件并实施远控窃密

* **行为序列与强迫交互**：
  1. 虽然前台伪装为手电筒且具备可取消弹窗，但其无障碍服务后台配置定向监听 `com.whatsapp`、Facebook 与 Twitter 等主流社交聊天应用的窗口内容。
  2. 结合清单中声明的 `READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES` 及录音、相机、通话权限，木马在用户授信后即可暗中窃取即时通讯聊天记录、短信、联系人并执行远控指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与声明权限面**：
  * 未加壳标准 APK（`7,442,279` 字节），包含 10 个未加密 DEX 文件（总计 `13,930,484` 字节），无商用加壳特征。
  * `AndroidManifest.xml` 共声明 35 项权限，高敏权限命中 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`。
* **身份与包名伪装机制**：
  * 包名使用仿冒拼写 `com.android.vendng`（冒充 Google Play 官方包名 `com.android.vending`），应用名称为 `Flashlight`。
  * 无障碍服务 `android:description` 直接复用 `@string/app_name`（显示为 `Flashlight`），未使用多换行空白推挤警告、同形字或伪造 `isAccessibilityTool` 属性。
* **定向监听与交互特征**：
  * 无障碍服务定向针对 `com.whatsapp`、Facebook、Twitter 窗口事件实施监听，与「手电筒」工具属性完全割裂。
  * 诱骗弹窗保留显式取消按钮，冷启动连续弹窗序列结束后静态跳转无障碍服务、包监听接收器及屏幕接收器相关组件。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地样本库实测逆向归档）
* **真实下载样本**：
  * `AhMyth` APK（SHA-256：`1e1e23c920eeaca8e9ffc1f946fcb978fa2419815b7b5dcf9a1cca9b934f8c4b`）：
    * 样本总库归档：[AhMyth_1e1e23c920eeaca8.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_1e1e23c920eeaca8.apk)
    * 原始样本文件：[AhMyth__1e1e23c920.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/AhMyth__1e1e23c920.apk)
    * 真机 UTG 实测目录：[AhMyth__1e1e23c920](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/AhMyth__1e1e23c920)
