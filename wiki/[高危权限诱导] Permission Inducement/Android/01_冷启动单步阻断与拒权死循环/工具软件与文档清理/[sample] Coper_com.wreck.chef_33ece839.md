# [sample] Coper 仿冒 Chrome 双变体反射加载与拒权死锁无障碍样本（33ece839）

* **攻击类型**：高危权限诱导 · 仿冒浏览器反射注壳与无障碍拒权死锁银行木马
* **活跃时间与地区**：2024 年捕获 · 面向拉美/欧洲银行用户及土耳其语受众（界面含英文及土耳其语诱导文案）
* **涉事软件与样本**：
  * **主变体（33ece83956）**：伪装应用名 `Chrome`；包名 `com.wreck.chef`（引导页 Activity `com.elevator.p041j`）；恶意家族 **Coper**；含 1 个 `classes.dex`、加密资产 `assets/yYnsu.json`（`156,869` 字节）及四架构原生库 `libvixt.so`；声明权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`；SHA-256 `33ece8395604682f2c428a5b7a11e562b836f44f7b6fbb0caaa84bfa80d0c8ff`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Coper_33ece8395604_33ece8395604682f2c428a5b7a11e562b836f44f7b6fbb0caaa84bfa80d0c8ff.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_33ece8395604682f.apk`
  * **同族对比变体（3eb051e277e7）**：伪装应用名 `Chrome`；拼写仿冒热门健身包名 `homeworkout.homewosrkouts.noequipment`；使用 AOSP 公开测试密钥 `android@android.com`（`2008-02-29`）签名并降级 `targetSdk=28`；同时注册无障碍服务 `com.nameown12.p024l`、设备管理器 `p078p`、通知监听 `p092o`；申请小米安全中心权限 `ACCESS_SECURITY_CENTER`、`ACCESS_SECURE_ELEMENT`、`READ_SMS`/`RECEIVE_SMS`/`SEND_SMS`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与品牌/包名伪装

* **行为序列与强迫交互**：
  1. 变体 `33ece83956` 将桌面图标与显示名称伪装为 `Chrome`（包名 `com.wreck.chef`），并在冷启动时由壳代码反射加载加密载荷，规避对明文 DEX 的直接检查。
  2. 关联对比变体 `3eb051e277e7` 则采取拼写仿冒策略，在正版健身应用包名中多加一个字母 `s`（`homeworkout.homewosrkouts.noequipment`），同时使用 AOSP 公开测试密钥 `android@android.com` 签名并刻意降级 `targetSdk=28`，以绕过 Android 10–14 的后台启动与受限设置限制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：冷启动索取电话与短信权限并挂载常驻通知

* **行为序列与强迫交互**：
  1. 在 `33ece83956` 真机动态测试（Step 1–3）中，应用冷启动后先连续弹出系统运行时权限框，依次以 `Chrome` 名义向用户请求拨打和管理电话权限（`CALL_PHONE`）以及发送和查看短信权限（`SEND_SMS` / `READ_SMS`）。
  2. 返回桌面启动器后，应用在系统顶部挂载土耳其语常驻通知横幅，催促用户启用 `Chrome` 服务，点击通知即将用户拉回应用内无障碍引导页。
* **真实诱骗原话 / 界面文案**：

> **【系统运行时权限弹窗文案（实拍画面）】**
> * `"Allow Chrome to make and manage phone calls?"`（允许 Chrome 拨打和管理电话吗？）
> * `"Allow Chrome to send and view SMS messages?"`（允许 Chrome 发送和查看短信吗？）
>
> **【系统通知栏常驻引导文案（实拍画面）】**
> * `"Chrome / Servisi etkinleştirin"`（Chrome / 请启用服务）

![阶段 2 实景（本机实拍）：假冒 Chrome 冷启动弹出系统拨打和管理电话运行时权限框](../../../../assets/samples/android/33ece8395604_raw_frame.png)

#### 阶段 3：端内无障碍引导、跨语言详情页诱授与拒权死锁重拉

* **行为序列与强迫交互**：
  1. 在真机运行第 4–5 步，应用内引导页 `com.wreck.chef/com.elevator.p041j` 顶部持续保留 `"Servisi etkinleştirin / Chrome"` 通知横幅，页面中央展示三步英文无障碍启用指令与蓝色 `Open Settings` 按钮，底部附带土耳其语按钮 `"Lütfen Chrome ayarını etkinleştirin"`，不提供“暂不使用”或关闭出口。
  2. 点击 `Open Settings` 后跳转至系统无障碍列表页 `com.android.settings.Settings$AccessibilitySettingsActivity`（Step 6），在 `DOWNLOADED APPS` 下展示伪装为 `Chrome` 的待开启无障碍服务；进入服务详情页可见土耳其语服务描述 `"Erişilebilirlik Servislerini Etkinleştirme"`。
  3. 当模拟用户在系统提示框或无障碍页面点击拒绝（Deny/Back）返回后，+2.0s 与 +10.5s 连续探测显示界面被死锁停留在 `com.wreck.chef/com.elevator.p041j`，反复弹出同一 `"Enable Accessibility Service / • Find 'Chrome' / Set switch ON"` 引导页持续催促开启。
* **真实诱骗原话 / 界面文案**：

> **【端内强制引导页面文案（实拍画面）】**
> * `"Enable Accessibility Service"`（启用无障碍服务）
> * `"• Find 'Chrome'"`（• 找到 'Chrome'）
> * `"• Set switch ON"`（• 将开关设为开启）
> * `"Open Settings"`（打开设置）
> * `"Lütfen Chrome ayarını etkinleştirin"`（请启用 Chrome 设置）
>
> **【系统无障碍服务详情页描述（实拍画面）】**
> * `"Erişilebilirlik Servislerini Etkinleştirme"`（启用无障碍服务）

![阶段 3 实景 1（本机实拍）：Coper 仿冒 Chrome 12 步真机 UTG 流转，完整还原电话/短信索权、土耳其语通知、无障碍引导页及拒权后 +2.0s/+10.5s 死锁重拉](../../../../assets/samples/android/33ece8395604_utg_storyboard.png)

![阶段 3 实景 2（同序列系统机制参照）：Android 系统 Accessibility 服务列表及「Allow full control of your device?」终态授权框参照](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：获权后覆盖层拉取、键盘记录与短信拦截盗刷

* **行为序列与强迫交互**：
  1. 一旦用户开启无障碍服务并激活设备管理器，木马即可远程拉取针对拉美/欧洲银行的 HTML 覆盖层（注：静态 APK 内 `html_assets` 为空，覆盖层页面非静态随包落地，需动态下发），结合键盘记录、禁用锁定、短信验证码拦截与设备防卸载能力实施盗刷。
  2. 对比变体 `3eb051e277e7` 除同时注册无障碍、设备管理器与通知监听外，还声明了小米安全中心权限 `ACCESS_SECURITY_CENTER` 与 `ACCESS_SECURE_ELEMENT` 并启用 `WebView.addJavascriptInterface`，用于探测或绕过国产 ROM 安全防护并开展 WebView 交互窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **加密资产反射注入 `dexElements`（`33ece83956`）**：
  * APK 含 66 个条目、1 个 `classes.dex` 与四架构原生库 `libvixt.so`；静态明文 `classes.dex` 中完全隐藏了 `ACTION_ACCESSIBILITY_SETTINGS` 调用点。
  * 在 `attachBaseContext` 中通过 `Haveragestep` 与 `Qfrostwild` 解密 `assets/yYnsu.json`（`156,869` 字节），写入 `getDir("onion")` 目录并通过 `carcorn()` 方法反射注入 `dexElements` 实现二阶段 DEX 加载。
* **清单声明与关键字特征**：
  * `33ece83956` 清单直接声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN` 及 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`；DEX 字符串命中 `password`、`login`、`signin`、`webview`，无静态 HTML 资产。
  * `3eb051e277e7` 在 Manifest 同时注册 `AccessibilityService`（`com.nameown12.p024l`）、`DeviceAdminReceiver`（`p078p`）与 `NotificationListenerService`（`p092o`），并声明 `ACCESS_SECURITY_CENTER`、`ACCESS_SECURE_ELEMENT` 与 `QUERY_ALL_PACKAGES`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页分析全文（本档案依据 MalwareBazaar 样本归档及本地真机 UTG 实测与静态逆向整理）。
* **真实下载样本**：
  * SHA-256：`33ece8395604682f2c428a5b7a11e562b836f44f7b6fbb0caaa84bfa80d0c8ff`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Coper_33ece8395604_33ece8395604682f2c428a5b7a11e562b836f44f7b6fbb0caaa84bfa80d0c8ff.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_33ece8395604682f.apk`
