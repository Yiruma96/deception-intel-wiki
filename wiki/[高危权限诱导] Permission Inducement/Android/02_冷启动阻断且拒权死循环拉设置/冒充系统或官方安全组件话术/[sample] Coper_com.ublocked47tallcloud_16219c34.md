# [sample] Coper 仿冒 Binance 币安双阶段加壳与无障碍重拉弹窗样本（16219c34）

* **攻击类型**：高危权限诱导 · 假冒加密货币交易所应用保活白名单与无障碍权限强诱导
* **活跃时间与地区**：2025 年捕获 · 面向全球加密资产用户（界面文案为英文）
* **涉事软件与样本**：伪装应用名与服务名 `Binance`（币安）；包名 `com.ublocked47tallcloud`；恶意家族 **Coper**；体积 `5,077,044` 字节（`targetSdk=33`）；壳入口类 `zON1MlSbIrj`；原生加密库 `lib/arm64-v8a/libmgawuggXqFM7j.so`；动态释放引导页 `vtiE8xJsNyR`；无障碍服务类名 `com.ublocked47tallcloud.jvuxavS`（配置文件 `res/xml/tvyradg.xml`）；设备管理器组件 `pX2Z9i`；声明高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS`；SHA-256 `16219c346d9b3535633f07ad18741be4ad7ec7bca4f454838aa17b2658259cf0`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_16219c346d9b3535.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：启动伪装与电池优化白名单前置抢占

* **行为序列与强迫交互**：
  1. 样本在桌面、启动页及无障碍服务列表中均冒充加密交易所 **Binance**。
  2. 冷启动后（真机 UTG Step 1），应用在后台预先挂载假冒更新/异常提醒的顶部通知横幅，同时直接调起系统 `RequestIgnoreBatteryOptimizations` 弹窗，以 `Binance` 身份诱骗用户允许其始终在后台运行，为后续持续监听与弹窗保活抢占前提条件。
* **真实诱骗原话 / 界面文案**：

> **【顶部常驻通知横幅文案（实拍画面）】**
> * `"Update / Attention required"`（更新 / 需要关注）
>
> **【系统电池白名单弹窗文案（实拍画面）】**
> * `"Let app always run in background? Allowing Binance to always run in the background may reduce battery life. You can change this later from Settings > Apps & notifications."`（允许应用始终在后台运行吗？允许 Binance 始终在后台运行可能会缩短电池续航时间。您稍后可在“设置 > 应用和通知”中更改此设置。）

![阶段 1 实景（本机实拍）：冷启动挂载「Update / Attention required」通知横幅并弹出 Binance 后台保活白名单请求](../../../../assets/samples/android/16219c346d9b_raw_frame.png)

#### 阶段 2：端内无取消引导页与系统无障碍列表跳转

* **行为序列与强迫交互**：
  1. 用户允许后台运行后（真机 UTG Step 2），内层解密释放的引导页 `vtiE8xJsNyR` 在顶部持续保留 `"Update / Attention required"` 通知横幅，并在页面中央展示指令式无障碍启用步骤与蓝色 `Open Settings` 按钮，未提供“取消”或“暂不使用”入口。
  2. 点击 `Open Settings` 后直接跳转至 Android 系统无障碍设置列表（真机 UTG Step 3），在 `DOWNLOADED APPS` 栏下可见伪装为 `Binance` 的待开启服务项。
* **真实诱骗原话 / 界面文案**：

> **【端内强制引导页面文案（实拍画面）】**
> * `"Enable Accessibility Service"`（启用无障碍服务）
> * `"• Find 'Binance'"`（• 找到 'Binance'）
> * `"• Set switch ON"`（• 将开关设为开启）
> * `"Open Settings"`（打开设置）

#### 阶段 3：系统无障碍服务详情页诱授与拒权循环重拉

* **行为序列与强迫交互**：
  1. 进入 `Binance` 无障碍服务详情页后，界面显示 `Use Binance` 与 `Binance shortcut` 开关，下方附带声称用于保护设备的无障碍服务描述。
  2. 真机拒权探测表明，当用户在系统设置或弹窗中拒绝开启无障碍权限后，+2.0s、+5.5s 与 +10.5s 均被 `vtiE8xJsNyR` 反复强制重拉回同一 `"Enable Accessibility Service"` 引导页面，并持续要求找到 `'Binance'` 打开开关，形成强粘性拒权死循环。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务详情页伪装描述（`android:description` 原文）】**
> * `"Enable this service to protect your device."`（启用此服务以保护您的设备。）

![阶段 3 实景（本机实拍）：Coper 仿冒 Binance 9 步真机 UTG 流转，涵盖电池白名单请求、无障碍详情页伪装描述及拒权后 +2.0s/+10.5s 循环重拉弹窗](../../../../assets/samples/android/16219c346d9b_utg_storyboard.png)

#### 阶段 4：全权限接管与窃密能力落盘

* **行为序列与强迫交互**：
  1. 一旦用户开启 `com.ublocked47tallcloud.jvuxavS` 无障碍服务，该服务即获得 `canRetrieveWindowContent=True`、`canPerformGestures=True`、`canTakeScreenshot=True` 等完整界面读取、手势注入与截屏权限。
  2. 结合清单中声明的设备管理器 `pX2Z9i`、`BIND_NOTIFICATION_LISTENER_SERVICE` 及 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`QUERY_ALL_PACKAGES` 等权限，木马可实现防卸载锁屏、短信验证码截取及针对加密钱包与交易所账户的后续窃密操作（注：静态 APK 中无内置 HTML 覆盖层资产，运行时界面需动态拉取或通过反射载荷生成）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **单类空壳 DEX 与 ARC4 原生动态替换 ClassLoader**：静态 `classes.dex` 仅包含单一壳类 `zON1MlSbIrj`，在其 `attachBaseContext` 方法中调用原生库 `lib/arm64-v8a/libmgawuggXqFM7j.so` 内的函数 `WrpClass::get_AES`、`get_salt`、`unpack_dynlib`、`write_so`、`load_so`、`replace_loader` 解密内层载荷并动态替换 ClassLoader，同时内置 `get_DGA` 域名生成函数，导致静态 DEX 扫描无法直接看到内层业务代码。
* **无障碍配置与能力位**：无障碍服务 `com.ublocked47tallcloud.jvuxavS` 关联配置文件 `res/xml/tvyradg.xml`，开启 `canRetrieveWindowContent=True`、`canPerformGestures=True`、`canTakeScreenshot=True`、`flagRetrieveInteractiveWindows` 与 `typeAllMask`；包内无内置 HTML/Web 覆盖层资产。
* **清单高危权限组合**：`AndroidManifest.xml` 明文声明 20 余项高危权限，涵盖 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 与 `WRITE_SETTINGS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页分析全文（本档案依据本地实测恶意样本静态逆向与真机 UTG 动态复现结果整理）。
* **真实下载样本**：
  * SHA-256：`16219c346d9b3535633f07ad18741be4ad7ec7bca4f454838aa17b2658259cf0`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_16219c346d9b3535.apk`
