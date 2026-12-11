# [sample] Crocodilus 冒充波兰「IKO」银行应用无障碍权限诱导样本（`nuttiness.pamperer.cosmetics`）

* **攻击类型**：高危权限诱导 · 冒充银行应用与 Android 无障碍权限诱导、加密二阶段载荷窃密（`Crocodilus`）
* **活跃时间与地区**：2025-05-29 15:24:40 首次捕获（MalwareBazaar） · 针对波兰 `IKO` 银行移动客户端用户（原档案未披露具体受害人数与涉案金额）
* **涉事软件与样本**：伪装应用名 `IKO`、安装包名 `IKO.apk`（体积 `1,961,072` 字节）、包名 `nuttiness.pamperer.cosmetics`、`minSdk=26` / `targetSdk=35`、恶意家族 `Crocodilus`、声明高危权限共 26 项（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`CAMERA`、`FOREGROUND_SERVICE` 含 `MEDIA_PROJECTION` 能力、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）、加密载荷 `assets/encroc1.dex` / `assets/encroc2.dex` 及 `lib1`–`lib7.so`、SHA-256 `6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2`（本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Crocodilus_6d55d90d021b_6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Crocodilus_6d55d90d021b0980.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充波兰「IKO」银行客户端分发安装

* **行为序列与强迫交互**：
  1. 样本将应用名称设为 `IKO`（与波兰主要银行移动应用同名），安装包名为 `IKO.apk`，但底层包名却使用随机英文词组合 `nuttiness.pamperer.cosmetics`。
  2. 包体内部注册了大量高度随机或伪造系统/苹果/无关语义命名的 Activity 与 Service（如 `com.apple.treeActivity`、`com.unknowing.thermosActivity`、`com.scariness.wrongedService`、`com.humorist.safenessService`、`com.flap.decayService` 等），用于混淆静态拓扑。
* **真实诱骗原话 / 界面文案**：安装包对外显示应用名为「IKO」。

#### 阶段 2：端内弹出「Accessibility Permission Required」弹窗诱导授权

* **行为序列与强迫交互**：
  1. 在真机/模拟器实采运行中，应用在纯白背景上弹出圆角引导框，顶部显示失效图片占位 `Chrome Icon`，以应用正常运行必须开启无障碍服务为由，要求用户点击橙蓝渐变的 `Enable Accessibility` 按钮。
  2. 对话框底部同时标注无障碍设置的查找路径，引导受害者在系统设置中定位已安装应用并开启服务，随后进一步配合跨窗悬浮提示与忽略电池优化弹窗（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）实现后台常驻。
* **真实诱骗原话 / 界面文案**：

> **【本样本真机实采端内无障碍诱导卡片原话】**
> * `"Accessibility Permission Required"`（需要无障碍权限）
> * `"You need to grant accessibility permission for the app to function properly."`（您需要授予无障碍权限，应用才能正常运行。）
> * 按钮文案：`"Enable Accessibility"`（启用无障碍）
> * 底部引导说明：`"Accessibility settings can be found under installed applications or in the Accessibility section."`（无障碍设置可在已安装应用或无障碍功能栏中找到。）

![阶段 2 实景 1（本机实拍 · 真机/模拟器动态实采）：SHA-256 前缀 6d55d90d021b 运行期弹出「Accessibility Permission Required」卡片，含橙蓝渐变「Enable Accessibility」按钮与路径说明文字](../../../../assets/samples/android/6d55d90d021b_emu_step1.png)

![阶段 2 实景 2（同序列机制参照 · 真实真机 UTG 参照）：系统无障碍列表页顶部叠加「Update / Attention required」通知卡片，并弹出「Let app always run in background?」对话框诱导授予后台常驻权限](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 3：高敏权限组合接管与加密二阶段窃密边界

* **行为序列与强迫交互**：
  1. 清单声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MEDIA_PROJECTION` 前台录屏服务能力以及 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CAMERA`、`CALL_PHONE` 等权限。
  2. 静态关键词扫描在包内命中 `update`、`pin`、`otp`、`install`、`overlay`、`chrome`、`security`、`verify`、`bank` 与 `password`；但包内实际 `html_assets` 为空，具体银行覆盖层与登录诱骗页面藏于加密资产 `encroc1.dex` / `encroc2.dex` 或依赖二阶段解密/远程下发执行。
* **真实诱骗原话 / 界面文案**：原文未披露加密二阶段解密后的具体银行覆盖页话术。

---

### 真实样本静态逆向与代码对抗特征

* **加密资产与脱壳边界**：
  * `assets/` 目录下同时存在 `encroc1.dex`、`encroc2.dex` 两个加密 DEX 与 `lib1`–`lib7.so` 伪装库文件；包结构特征为 `minSdk=26` / `targetSdk=35`、`Flutter libapp.so = False`、`UniApp = False`、内置 WebView HTML 资产为 `False`。
  * 未提取到明文外联 URL 与 TRC-20 地址（可能加密或位于原生 SO / 加密 DEX）。
* **随机化组件拓扑（部分实测列表）**：
  * Activities：`com.unknowing.thermosActivity`、`com.apple.treeActivity`、`nuttiness.pamperer.cosmetics.uFAWABASFEFwvh`、`nuttiness.pamperer.cosmetics.TJydMkiWRbuz.MRlmQjhjzwF`、`nuttiness.pamperer.cosmetics.NJWLtIfaF.qZNjmvvzOlM`、`nuttiness.pamperer.cosmetics.NAoCWwqxpyor`。
  * Services：`com.scariness.wrongedService`、`com.humorist.safenessService`、`com.flap.decayService`、`nuttiness.pamperer.cosmetics.qrNsfPHktbXX.ARpBKilrFVPX`、`nuttiness.pamperer.cosmetics.iRhkqgbpsuK.kiTSsznoH`、`nuttiness.pamperer.cosmetics.dXvjqtFLitYbw`。
* **清单声明核心高危权限**：
  * `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`CAMERA`、`FOREGROUND_SERVICE`（含 `MEDIA_PROJECTION`）、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2）](https://bazaar.abuse.ch/sample/6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2)
* **真实下载样本**：
  * MalwareBazaar SHA-256：`6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2`
  * 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Crocodilus_6d55d90d021b_6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2.zip`
  * 本地 APK 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Crocodilus_6d55d90d021b0980.apk`
