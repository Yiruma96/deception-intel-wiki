# [sample] Android_TrickMo_2025AVFalsePositiveExcuse_ceea4208（2025 TrickMo 冒充 Google services：抹黑杀软误报话术与伪造辅助工具属性实样）

* **攻击类型**：密码框诱导 · 冒充系统核心组件的 Android 银行木马（以反杀毒软件社工话术消解用户戒心，结合 `isAccessibilityTool="true"` 伪造与反射劫持 Application 上下文诱导开启无障碍并投递加密 WebView 网银覆盖层）
* **活跃时间与地区**：2025 年（MalwareBazaar 归档） · 面向 Android 移动端用户 · 关联定量指标为单包实样 `10,414,176` 字节（约 10.41 MB），包含 `44` 项权限声明、1 个主 `classes.dex`、4 个 ABI 架构的 `libtool-checker.so` 及 `81` 个 PKZIP 加密资产条目（含 `239 KB` 的 `assets/www/index.html` 与 `5.4 MB` 的 `assets/YgIheO.json`），APK 总条目 `517` 个
* **涉事软件与样本**：
  * **伪装应用与标识**：桌面显示名与无障碍服务名称均为 `Google services`（`label=@7F0E0021` / `@7F0E001C`） · 包名 `nilheart.ptur744.lens`（`targetSdkVersion=31`，二次打包自良性宿主 `com.fundevs.app.mediaconverter`） · 所属恶意家族 `TrickMo`
  * **签名证书主题**：全空字段证书（`Common Name / Organizational Unit / Organization / Locality / State/Province / Country` 均为空，证书条目 `META-INF/ANDROID.RSA`）
  * **高危权限与关键组件**：`AndroidManifest.xml` 声明 `44` 项权限，涵盖 `CALL_PHONE`、`CAMERA`、`PACKAGE_USAGE_STATS`、`PROCESS_OUTGOING_CALLS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`；同时声明 DeviceAdmin（`res/xml/device_admin.xml`，含 `wipe-data`、`reset-password`、`force-lock`、`disable-camera`）、输入法、通知监听与 VPN 组件；无障碍服务类 `nilheart.ptur744.lens.V_mhElDCXAww9C`（配置 `res/xml/accessibilityservice.xml` 声明 `android:isAccessibilityTool="true"`）；桩加载类 `com.dynamic.human.Jfetchbarrel` 及隐形跳转 Activity `uzvrlrYAPIBstjG5q`、`SwRYM7Y`、`c9XPJ2hRrGd0Ax3hb`、`o9PA`、`Zbm8h84T8NFeyVIbTm1`、`K03QONwX6QdSwTYY`
  * **样本哈希**：SHA-256 `ceea4208d55b4de89279633183dae164e57aa03d729ade7d39a75c7d1e583078`
  * **本地归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TrickMo_ceea4208d55b4de8.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充 Google services 二次打包分发

* **行为序列与强迫交互**：
  1. 攻击者在良性应用 `MediaConverter`（`com.fundevs.app.mediaconverter`）基础上进行二次打包，将桌面应用名与无障碍服务名称同时篡改为 `"Google services"`，同时引入 Google Play services 标准资源字符串进行官方组件伪装。
  2. 全包使用全空字段的 `ANDROID.RSA` 证书签名，包名采用毫无关联的 `nilheart.ptur744.lens`，并通过 `assets/` 下 `81` 个 PKZIP 传统加密文件隐藏实际教学网页与载荷配置。
* **真实诱骗原话 / 界面文案**：

> **【冒充系统/Google 组件库伪装文案（`resources.arsc`）】**
> * `"Google services"`（桌面图标与无障碍服务列表统一伪装名称）
> * `"%1$s won't work unless you enable Google Play services."`（除非启用 Google Play 服务，否则 %1$s 无法工作。）
> * `"New version of Google Play services needed. It will update itself shortly."`（需要新版本的 Google Play 服务，它将很快自行更新。）

#### 阶段 2：冷启动反射劫持上下文与反安全“预防针”话术

* **行为序列与强迫交互**：
  1. 受害者启动伪装的 `"Google services"` 后，`Application` 入口 `com.dynamic.human.Jfetchbarrel#onCreate` 调用 `bambooprocess()`，尝试反射加载 `nilheart.ptur744.lens.gi5qN5xht_SWOTMtcfj` 并改写 `ContextImpl.mOuterContext` 与 `LoadedApk.mApplication` 以接管应用上下文（若未解密投放则吞掉异常并进入空白隐形 Activity 如 `uzvrlrYAPIBstjG5q` 与 `SwRYM7Y`）。
  2. 在冷启动引导阶段，样本打出预先内置在 `resources.arsc` 中的反安全软件话术，宣称运行后会立即打开无障碍菜单，并把安全软件拦截抹黑为“过于严格的杀毒策略会干扰稳定运行”，诱导用户主动忽略杀毒软件告警并开启特殊权限选项。
* **真实诱骗原话 / 界面文案**：

> **【冷启动无障碍引导与抹黑杀软原话（`resources.arsc`）】**
> * `"Immediately after running the application, the Accessibility aid menu will open. To prevent the steady operation of this application from interfering with other third-party applications (for example, malware or too strict antivirus policy), a special option shall be enabled that will help avoid conflicts."`（运行本应用后无障碍辅助菜单将立即打开。为防止本应用的稳定运行受到其他第三方应用干扰（例如恶意软件或过于严格的杀毒策略），需要启用一个特殊选项以避免冲突。）

![阶段 2 实景（本样本实拍）：搜索并启动伪装为 Google services 的恶意包后进入空白隐形 Activity 跳转链（画面实景：8 帧真机 UTG 流转，展示从桌面应用抽屉搜索“Google services”、经过 Google Search 页面提示“Mobile data is off”后跳转进入包 `nilheart.ptur744.lens` 的无 UI 文本空白 Activity `uzvrlrYAPIBstjG5q` 并切换至 `SwRYM7Y`）](../../assets/samples/android/ceea4208d55b_utg_storyboard.png)

#### 阶段 3：伪造辅助工具属性规避 Android 14+ 风险警告并强制开权

* **行为序列与强迫交互**：
  1. 诱导用户进入系统「无障碍 → 已下载的服务」列表点选 `"Google services"`（对应 `nilheart.ptur744.lens.V_mhElDCXAww9C`）。
  2. 其配置 `res/xml/accessibilityservice.xml` 显式声明 `android:isAccessibilityTool="true"`，伪装成面向残障人士的正规辅助工具以绕过 Android 14+ 系统高危权限风险警告横幅；同时在服务详情页展示强制启用说明文案，只强调“必须启用”而未提供拒绝或替代方案。
  3. 服务一旦启用，立即激活 `canRetrieveWindowContent`、`canPerformGestures`、`canTakeScreenshot`、`canRequestFilterKeyEvents` 与全事件类型 `0xFFFFFFFF` 监控。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务详情页强迫说明（`res/xml/accessibilityservice.xml` `android:description`）】**
> * `"This option shall be enabled. This is very important for the correct and steady operation of the application."`（必须启用此选项。这对本应用的正确与稳定运行非常重要。）

#### 阶段 4：WebView 覆盖层窃密与 DeviceAdmin 撤权抵抗

* **行为序列与强迫交互**：
  1. 样本内置了加密的 `assets/www/index.html`（`239 KB`）与 `assets/www/inject.js` 网页注入资产，结合 `SYSTEM_ALERT_WINDOW` 与无障碍窗口事件监听，在目标网银应用切入前台时投递全屏 WebView 钓鱼覆盖层套取账密与银行卡信息。
  2. 同步配合声明的 DeviceAdmin（`wipe-data`、`reset-password`、`force-lock`、`disable-camera`）、通知监听、输入法及全套短信拦截权限，具备截获动态验证码并抵抗受害者或安全工具撤销权限的能力。
* **真实诱骗原话 / 界面文案**：具体覆盖层表单位于 PKZIP 口令加密的 `assets/www/inject.js` 与 `assets/www/index.html` 中，静态未提取到独立银行页面逐字文本。

![阶段 4 实景（同序列参考 · 账密覆盖层）：侦测目标应用切前台瞬时压栈的通用 WebView 登录覆盖层参考（画面实景：8 帧流转，展示全屏白底网页“Hey, Login Now”标题、“Employee ID”输入框、蓝色“Next”按钮及“Forgot password?”链接与软键盘输入状态，第 6 帧为蓝色群组图标“Document”页）](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列参考 · 二阶段卡密核验）：银行覆盖层木马在窃取登录凭据后串联的仿制银行卡信息填写页参考（画面实景：白底网页显示“Enter card details”标题、American Express/Visa/MasterCard/Diners Club/Discover/JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮）](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **Application 上下文反射劫持链**：
  * 入口桩类 `com.dynamic.human.Jfetchbarrel#onCreate` 调用 `bambooprocess()` 尝试通过 `Class.forName("nilheart.ptur744.lens.gi5qN5xht_SWOTMtcfj")` 实例化投放类，并反射修改 `ContextImpl.mOuterContext` 与 `LoadedApk.mApplication` 后回调 `application.onCreate()`；当运行期投放类未到位时捕获异常并无条件返回 `true`。
  * 清单内同时预设多个具备 `noHistory`、`excludeFromRecents` 与 `launchMode="singleInstance"` 属性的隐形跳板 Activity（`c9XPJ2hRrGd0Ax3hb`、`o9PA`、`Zbm8h84T8NFeyVIbTm1`、`K03QONwX6QdSwTYY`、`uzvrlrYAPIBstjG5q`）以及 `StubActivity`。
* **PKZIP 加密资产与虚拟环境对抗**：
  * APK 内共 `517` 个条目，全部 `81` 个 `assets/` 资源（含 `assets/www/index.html`、`assets/www/inject.js`、`assets/YgIheO.json` 与 `assets/googleinfo.txt`）均采用 PKZIP 传统加密存储需口令解包；包内 `4` 个 ABI 架构下的 `libtool-checker.so`（约 `10 KB`）承担运行环境检测桩职能。
  * 主 `classes.dex` 中未见 `ACTION_ACCESSIBILITY_SETTINGS` 明文字符串（仅宿主遗留代码 `com.fundevs.app.mediaconverter.BaseActivity#L` 与 `MediaActivity#G0` 存在 `APPLICATION_DETAILS_SETTINGS` 调用），跳转与注入逻辑完全依托动态投放或加密资产执行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（2025 年归档）
  * 完整 SHA-256：`ceea4208d55b4de89279633183dae164e57aa03d729ade7d39a75c7d1e583078`
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TrickMo_ceea4208d55b4de8.apk`
