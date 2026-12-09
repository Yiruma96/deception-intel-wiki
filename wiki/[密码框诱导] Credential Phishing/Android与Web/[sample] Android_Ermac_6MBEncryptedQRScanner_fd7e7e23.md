# [sample] Android ERMAC 伪装二维码工具（QR CreatorScanner）6.2MB 加密载荷反射注入银行覆盖木马实样（fd7e7e23）

* **攻击类型**：移动网银与加密钱包覆盖层钓鱼（实用工具伪装 + 6.2MB 加密二阶段资产 `DexClassLoader` 反射注入 + 无描述无障碍服务掩护 + 设备管理器防卸载 + 全屏 WebView 覆盖窃密）
* **活跃时间与地区**：2022 年 · 跨区（`ERMAC` 家族瞄准全球银行与加密货币应用） · 单包实样取证
* **涉事软件与样本**：伪装应用「`QR CreatorScanner`」（二维码扫描/创建工具，无实际扫码业务） · 包名 `com.tag.right` · 目标版本 `SDK 28` · 恶意家族 `Ermac` · 签名证书 Subject `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California`（泄露 AOSP 测试密钥） · 声明 26 项（Manifest 实测 32 项）权限，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES`、`CALL_PHONE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES` · 无障碍服务类 `com.tulecazopabi.banewo.tebojatuci.xefetune` · 体积 `8,252,146` 字节 · SHA-256 `fd7e7e23db5f645db9ed47a5d36e7cf57ca2dbdf46a37484eafa1e04f657bf02` · 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ermac_fd7e7e23db5f645d.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：实用工具伪装与启动期 XOR 解密、DexClassLoader 反射加载

* **行为序列与强迫交互**：
  1. 恶意包以二维码实用工具「`QR CreatorScanner`」为外壳（包名 `com.tag.right`，`targetSdk 28`，泄露 AOSP 测试公钥签名），但主 `classes.dex`（仅 446 个类，含 `com.tag.*` 与 `com.airbnb.lottie` 动画依赖）中既无任何扫码业务代码，也缺失 Manifest 声明的入口 Activity `com.tulecazopabi.banewo.zamosa` 及 40 余个 `com.tulecazopabi.banewo.*` 组件实现。
  2. 用户点击桌面图标后，`Application` 类 `com.tag.right.GEyFfPkBdBiDgQpRiYcCkZaBz` 在 `attachBaseContext()`（经 `wordventure()`）与 `onCreate()`（经 `wininput()`）启动装载器类 `OZdBuNiNdLuMdNjWePcTnGpGdBxOuIwBnIjNqSgQtAiNcTuIqEkJaSa`。
  3. 装载器通过 `wheelticket()` / `alcoholmarch()` 以字节数组 XOR 异或还原关键类名与方法名，解密体积达 `6,235,800` 字节（约 6.2MB）的非文本加密资产 `assets/CbWXQU.json`，调用 `fatramp()` 反射构造 `DexClassLoader`，再经 `roundexhaust()` / `impactglory()` 以 `Field.set` 写入替换 `pathClassLoader` 父加载器，在运行期动态加载全部诱导页面与网银攻击载荷。
* **真实诱骗原话 / 界面文案**：原文未披露冷启动阶段界面具体话术（全部 UI 与引导消费逻辑均位于加密载荷 `assets/CbWXQU.json` 内）。

#### 阶段 2：预埋无障碍/应用详情引导文案资源与多别名隐身切换

* **行为序列与强迫交互**：
  1. 载荷解密接管后，利用主包 `res/values/strings.xml` 中预留（主 DEX 静态无引用点）的无障碍与应用详情引导资源开展跳转诱导与权限索取，包括 `"Accessibility settings"`、`"Accessibility"`、`"Clear data"`、`"Storage:"`、`"Clear cache"`、`"Uninstall"`、`"Setting"`（另有 GMS SDK 默认自带资源 `"%1$s won't work unless you enable Google Play services."`，未见应用自身将其用作诱导话术）。
  2. Manifest 中配置了大量标签为随机小写字母串的 Activity（如 `papqnkmarfmphne`、`sunittdioldpnl` 等），同时将 `cevuna` / `nemuyahelu` / `pavu` 等组件的 `android:label` 置为空字符串并叠加 `excludeFromRecents` 与 `Theme.NoDisplay` 隐身，配合 `...toast`、`...perm`、`...main` 多套 `taskAffinity` 伪装实现前台悬浮与页面遮蔽跳转。
* **真实诱骗原话 / 界面文案**：

> **【包内预留的静态孤儿引导资源文案（`res/values/strings.xml`，消费代码位于加密载荷内）】**
> * `"Accessibility settings"` / `"Accessibility"`（无障碍设置 / 无障碍）
> * `"Clear data"` / `"Uninstall"`（清除数据 / 卸载）

#### 阶段 3：诱导开启无功能描述的空白条目无障碍服务

* **行为序列与强迫交互**：
  1. 加密载荷引导用户跳转至系统无障碍设置列表，其中恶意服务 `com.tulecazopabi.banewo.tebojatuci.xefetune` 直接复用桌面工具名「`QR CreatorScanner`」且**完全未声明 `android:description`**，导致系统列表中仅呈现服务名称而功能说明栏为空，以此掩饰真实意图。
  2. 该服务绑定 `res/xml/mugi.xml` 配置文件，实际索取 `canRetrieveWindowContent=true`、`canRequestTouchExplorationMode`、`flagRetrieveInteractiveWindows` 及 `typeWindowContentChanged` / `typeViewTextChanged` / `typeNotificationStateChanged` 等全事件全局监听能力（未限定 `packageNames`），同时声明 `SYSTEM_ALERT_WINDOW` 权限以支持在设置页或目标应用上方叠放引导遮罩。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务名称（无 `android:description` 说明）】**
> * `"QR CreatorScanner"`（服务标签复用正常工具名称，系统无障碍列表说明为空白）

![阶段 3 实景（同序列机制参照 · 非本样本实拍）：同行为序列无功能描述（No description provided）无障碍服务开启与系统授权流转参照（画面实景：7 帧展示无障碍列表项、缺失描述的服务详情页及系统弹出的 Allow ... to have full control of your device? 授权对话框）](../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：设备管理防卸载、网银 WebView 覆盖与短信窃取

* **行为序列与强迫交互**：
  1. 获权后，木马借助 Manifest 声明的设备管理 Receiver `xarenu.tayokigeduwoti`（`BIND_DEVICE_ADMIN`，监听 `DEVICE_ADMIN_DISABLE_REQUESTED`）与 `REQUEST_DELETE_PACKAGES`、`SYSTEM_ALERT_WINDOW` 构成防撤权与防卸载对抗机制。
  2. 当无障碍服务监测到目标银行或加密货币钱包 App 切入前台时，动态拉起全屏 WebView 覆盖层窃取登录账密与银行卡卡密信息。
  3. 同步依托 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`QUERY_ALL_PACKAGES` 及 `REQUEST_INSTALL_PACKAGES` 等权限截获短信一次性验证码、窃取通讯录与安装后续恶意载荷。
* **真实诱骗原话 / 界面文案**：原文未披露加密载荷解密后下发覆盖层的具体文本。

![阶段 4 实景（同序列机制参照 · 非本样本实拍）：同行为序列监测目标应用切前台后压栈的通用 WebView 登录覆盖层参照（画面实景：Hey, Login Now 标题、Employee ID 输入框、Next 按钮、Forgot password? 链接及蓝色人像图标过渡帧）](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列机制参照 · 非本样本实拍）：同行为序列二阶段银行卡信息核验 WebView 覆盖层参照（画面实景：Enter card details 标题、各大卡组织图标、Card number 输入框及蓝色 Continue 按钮）](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **壳层与 6.2MB 加密载荷分离结构**：
  * 主 `classes.dex`（`1,136,648` 字节，无商用加壳特征）仅包含 `446` 个类（`com.tag.*` 与 `com.airbnb.lottie`），所有业务逻辑类（`com.tulecazopabi.banewo.*`）均不在主 DEX 中；
  * 真正载荷为 `assets/CbWXQU.json`（`6,235,800` 字节非文本二进制密文），启动时由 `GEyFfPkBdBiDgQpRiYcCkZaBz#onCreate` / `attachBaseContext` 触发 `OZdBuNiNdLuMdNjWePcTnGpGdBxOuIwBnIjNqSgQtAiNcTuIqEkJaSa` 解密并反射替换 `pathClassLoader` 父加载器，类名/方法名由 `wheelticket()` / `alcoholmarch()` 用字节数组异或还原（如 `{81,116,32,...} ^ {48,26,68}`）；内嵌 HTML/JS 资产 2 份。
* **无障碍与防卸载高敏声明**：
  * 无障碍服务 `com.tulecazopabi.banewo.tebojatuci.xefetune` 绑定 `res/xml/mugi.xml`，开启 `canRetrieveWindowContent`、`canRequestTouchExplorationMode`、`flagRetrieveInteractiveWindows` 与全事件监听，且缺省 `android:description`；
  * 设备管理 Receiver `xarenu.tayokigeduwoti` 声明 `BIND_DEVICE_ADMIN` 监听 `DEVICE_ADMIN_DISABLE_REQUESTED`；
  * 大量随机小写 Activity 标签及空标签隐身组件（`cevuna` / `nemuyahelu` / `pavu`，`excludeFromRecents` + `Theme.NoDisplay`），`taskAffinity` 伪装为 `...toast` / `...perm`。
* **关键代码与资源锚点**：
  * `com.tag.right.GEyFfPkBdBiDgQpRiYcCkZaBz#onCreate` / `#wininput` / `#wordventure`
  * `com.tag.right.OZdBuNiNdLuMdNjWePcTnGpGdBxOuIwBnIjNqSgQtAiNcTuIqEkJaSa#fatramp` / `#roundexhaust` / `#impactglory`
  * `res/xml/mugi.xml`、`assets/CbWXQU.json`、`res/values/strings.xml`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无独立外部权威网页报告链接（本档案基于 `MalwareBazaar` 在野实样及本地 APK 反编译取证构建，关联主事件为 `[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马`）。
* **真实下载样本**：
  * 样本家族：`Ermac`（`MalwareBazaar_2022_2026` 样本池）
  * 完整 SHA-256：`fd7e7e23db5f645db9ed47a5d36e7cf57ca2dbdf46a37484eafa1e04f657bf02`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ermac_fd7e7e23db5f645d.apk`
  * 本地分析归档路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ermac__fd7e7e23db.apk`、`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Ermac__fd7e7e23db/静态审计报告.md`
