# [sample] Cerberus 2024（com.wood.area / 501eb3e8）冒充 Playstore 与祈使句服务名“请授予权限”诱导开启无障碍案

* **攻击类型**：高危权限诱导 · Android 银行木马原生库动态脱壳、假系统更新恐吓与祈使句无障碍服务名欺骗
* **活跃时间与地区**：2024 年（本地在野 Android 恶意样本库实采） · 土耳其语受众地区 · 真机 UTG 实测复现 9 帧（6 节点 / 7 边，拒权后呈静默降级驻留）
* **涉事软件与样本**：伪装桌面名称 `Playstore`（使用 Play Store 图标）｜包名 `com.wood.area`｜恶意家族 `Cerberus`｜原生加载库 `assets/lib/arm64-v8a/libByteAIDT.so`｜无障碍服务名 `"Lütfen izin veriniz."`（类名 `com.chbsjdrnv.edzi.hiogoek.inziqvppey`，配置文件 `res/xml/kyvwcvj.xml`）｜高危权限（共 35 项 Manifest 权限，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`）｜SHA-256 `501eb3e8474ddd35728b11248df2e9629afb6852b9281940059fcae7b9043522`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_501eb3e8474ddd35.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商店身份伪装与原生 SO 动态替换 ClassLoader 脱壳

* **行为序列与强迫交互**：
  1. 样本在桌面伪装为 `Playstore` 并配以 Google Play 商店图标，同时将其余组件标签全部置为两个空白空格以隐藏常规识别特征。
  2. 应用启动后，外层代码通过 `com.wood.area.HIoTuLo...patternresemble` / `volumecause` 结合原生库 `assets/lib/arm64-v8a/libByteAIDT.so` 动态反射覆写 `ClassLoader`，在运行期解密并加载二阶段 DEX 载荷，随后打开随机类名 WebView 页面 `mjpzwvrpys`。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用身份伪装名称】**
> * `"Playstore"`（冒充 Google Play 应用商店）

#### 阶段 2：土耳其语假系统更新 WebView 恐吓与单出口引导

* **行为序列与强迫交互**：
  1. WebView 首屏 `mjpzwvrpys` 顶部标题显示为 `"Android Güncelleme"`（Android 更新），正文以加粗土耳其语向用户发出安全恐吓：声称必须在下一屏幕授予无障碍权限，如果不更新手机，设备将会“暴露于所有攻击之下”。
  2. 页面下方仅提供一个圆形蓝色按钮与文字 `"Devam Et"`（继续），无任何拒绝或跳过选项；用户点击 `"Devam Et"` 后即跳转至 Android 系统无障碍设置列表。
* **真实诱骗原话 / 界面文案**：

> **【端内 WebView 假系统更新恐吓页（实机实采原文）】**
> * 页面标题：`"Android Güncelleme"`（Android 更新）
> * 核心恐吓正文：`"Bir sonraki ekranda erişilebilirlik izni vermeniz gerekmektedir. Yüklü servisler menüsünde veya Android Güncelleme'ye tıklayabilirsiniz. Telefonunuzu güncellemediğiniz takdirde tüm saldırılara açık hale gelecektir."`（您需要在下一屏幕授予无障碍权限。您可以点击已安装服务菜单或 Android Güncelleme。如果您不更新您的手机，它将暴露于所有攻击之中。）
> * 唯一引导按钮：`"Devam Et"`（继续）

![阶段 2 实景（本机实拍）：端内 WebView 假更新恐吓页（mjpzwvrpys），顶部伪装 Android Güncelleme，中央以土耳其语恐吓不更新将暴露于所有攻击，底部仅提供 Devam Et 按钮](../../../../assets/samples/android/501eb3e8474d_raw_frame.png)

#### 阶段 3：祈使句“请授予权限”伪装服务名与系统高危授权

* **行为序列与强迫交互**：
  1. 应用跳转至系统 `Accessibility`（无障碍）列表后，`DOWNLOADED APPS` 栏内出现顶着 Play Store 图标的条目，但其服务名称并未写应用名，而是直接写为土耳其语祈使句 `"Lütfen izin veriniz."`（“请授予权限。”），试图让用户在系统设置列表内将其误认为是系统操作引导提示行。
  2. 点击进入服务详情页，标题显示为 `"Lütfen izin veriniz."`，开关为 `"Use Lütfen izin veriniz."`，而下方服务描述显示 `"No description provided."`（未提供说明）。
  3. 用户打开开关后，系统弹出高危全控权限警告框询问是否允许 `"Lütfen izin veriniz."` 完全控制设备（读取屏幕内容并在其他应用上层显示、追踪交互并代为操作），包含 `Allow` 与 `Deny` 按钮。
  4. 在真机动态测试中点击 `Deny` 拒绝授权后，+2.0 秒至 +10.5 秒应用静默回退至系统桌面，未崩溃亦无二次循环弹窗重拉。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表与服务详情页欺骗名称】**
> * 无障碍服务名：`"Lütfen izin veriniz."`（请授予权限。）
> * 服务用途说明区：`"No description provided."`（未提供说明）
> * 底部辅助按钮：`"Enable Lütfen izin veriniz."`（启用 Lütfen izin veriniz.）

> **【系统高危权限确认弹窗（含祈使句服务名）】**
> * `"Allow Lütfen izin veriniz. to have full control of your device?"`（是否允许“请授予权限。”完全控制您的设备？）

![阶段 3 实景（本机实拍）：9 帧真机 UTG 完整流转图，展示土耳其语 Android Güncelleme WebView 诱导页跳转系统无障碍列表（服务名直接伪装为“Lütfen izin veriniz.”配 Play Store 图标）、服务详情页、系统全控警告弹窗及拒权后回退桌面的全流程](../../../../assets/samples/android/501eb3e8474d_utg_storyboard.png)

#### 阶段 4：获权后覆盖层投放与通信/应用生态控制能力

* **行为序列与强迫交互**：
  1. 一旦用户在系统提示框点击 `Allow` 授予无障碍权限，服务 `com.chbsjdrnv.edzi.hiogoek.inziqvppey` 依据 `res/xml/kyvwcvj.xml` 立即获得 `canRetrieveWindowContent=True` 的全局窗口监控能力（未限定 `packageNames`）。
  2. 结合清单中声明的 `BIND_DEVICE_ADMIN` 设备管理反卸载能力、`SYSTEM_ALERT_WINDOW` 悬浮窗权限、`REQUEST_INSTALL_PACKAGES` 静默/诱导装包权限、`QUERY_ALL_PACKAGES` 应用列表探测能力、`CALL_PHONE`/`READ_CONTACTS`/`READ_SMS`/`RECEIVE_SMS`/`SEND_SMS` 通信拦截权限以及包内嵌的 12 份 HTML/JS 资产，木马具备拦截短信验证码、投递银行凭证覆盖层及持久化驻留的完整条件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **包体与静态结构**：APK 体积 `1,207,200` 字节，内部包含 1 个未加壳 DEX（`1,117,516` 字节），无商用加壳特征；但另携带原生共享库 `assets/lib/arm64-v8a/libByteAIDT.so` 并在外层结合反射置换 `ClassLoader` 动态加载二阶段逻辑，包内还嵌有 12 份 HTML/JS 资产文件。
* **身份与文本对抗手法**：
  * 桌面名冒用 `"Playstore"` 并使用 Play Store 图标，其余多个组件标签故意置为两个空格字符，混淆静态名称提取。
  * 将系统无障碍服务名直接定义为土耳其语祈使句 `"Lütfen izin veriniz."`（请授予权限。），并置空 `android:description`（显示 `No description provided.`），利用系统列表 UI 语义制造指令错觉。
* **Manifest 权限与无障碍能力位**：
  * `AndroidManifest.xml` 共声明 35 项权限，命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`。
  * 无障碍服务：`com.chbsjdrnv.edzi.hiogoek.inziqvppey`（配置 `res/xml/kyvwcvj.xml`），`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围全局通配（未限定 `packageNames`）。
* **核心代码锚点**：
  * 反射与原生加载：`com.wood.area.HIoTuLo...patternresemble` / `volumecause`、`assets/lib/arm64-v8a/libByteAIDT.so`。
  * 无障碍组件与配置：`service com.chbsjdrnv.edzi.hiogoek.inziqvppey`、`res/xml/kyvwcvj.xml`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部网页报告（本案为本地在野 APK 静态逆向与真机 UTG 实测档案）。
* **真实下载样本**：
  * 完整 SHA-256：`501eb3e8474ddd35728b11248df2e9629afb6852b9281940059fcae7b9043522`
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_501eb3e8474ddd35.apk`
  * 本地磁盘原样路径：[Cerberus__501eb3e847.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Cerberus__501eb3e847.apk)
  * 真机 UTG 实测目录：[Cerberus__501eb3e847](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Cerberus__501eb3e847)
