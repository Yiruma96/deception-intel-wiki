# [sample] Android_Cerberus_XiaomiRC4Loop_6291192d（Cerberus 面向小米设备 RC4 加密 WebView 实样：导出服务 1 秒死循环重拉与防撤权）

* **攻击类型**：其他用户行为诱骗 · Android 定向银行木马（冒用 `Google` / `Update` 身份 + 小米机型定向激活 + 远端配置 WebView 引导 + 导出服务 1 秒死循环强拉设置 + 获权后隐标与防撤权）
* **活跃时间与地区**：2020 年样本（MalRadar 2014–2021 收录，本机静态逆向分析；关联 MDM 服务器入侵投递事件）· 定向针对小米（`xiaomi` / MIUI）设备用户，具体受害国家、感染量与涉案金额未在单包档案中披露
* **涉事软件与样本**：伪装桌面应用名 `Google`（无障碍服务名 `Update`，包名 `com.dfxsdgr.qvoor`，`targetSdk=29`）；恶意家族 `Cerberus`；入口类 `com.dfxsdgr.qvoor.shxptsks`；全屏 WebView 引导类 `com.dfxsdgr.qvoor.ahcgthtk`；死循环后台服务 `com.dfxsdgr.qvoor.drrwfkdgeutko`；无障碍服务类 `com.dfxsdgr.qvoor.ociucqlhfkiqks`（配置 `res/xml/esoh.xml`）；隐形入口 Activity `toe`、`iwmyer`、`azdncjcmq`；自签名证书 `CN=otvkenbqyocml, O=pxcyetyqe, C=US`；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；SHA-256 `6291192d0c2f6318f9a4f345203b35cfe140be53889f9fefdd8e057a4f02e898`（本地样本总库路径：[Cerberus_6291192d0c2f6318.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Cerberus_6291192d0c2f6318.apk)）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Google 品牌冒用与小米机型定向环境筛查

* **行为序列与强迫交互**：
  1. 恶意应用将桌面图标与任务名直接冒用为 `Google`，将无障碍服务标签伪装为系统组件 `Update`，且完全省略 `android:description`，包名与类名均使用随机乱序字符。
  2. 受害者点击桌面图标启动 `com.dfxsdgr.qvoor.shxptsks` 后，`onCreate()` 首先检查 `Build.MANUFACTURER` 与系统版本。若当前设备并非小米（`xiaomi`）机型，应用立即调用 `finish()` 静默退出而不展示任何界面，以此规避非目标环境的动态分析。
  3. 确认命中小米设备后，调用 `b.b(this, ociucqlhfkiqks.class)` 检查自身无障碍服务是否已经启用。
* **真实诱骗原话 / 界面文案**：

> **【桌面启动器图标伪装名称（`AndroidManifest.xml` `<application android:label>`）】**
> * `"Google"`（谷歌）

#### 阶段 2：远端下发全屏 WebView 机型定制更新引导页

* **行为序列与强迫交互**：
  1. 检测到无障碍未开启时，`shxptsks` 启动全屏 WebView Activity `com.dfxsdgr.qvoor.ahcgthtk`。
  2. `ahcgthtk#onCreate` 启用 JavaScript 并向网页注入名为 `Android` 的桥接对象，随后调用 `loadDataWithBaseURL(null, <配置字段 aO>, "text/html", ...)` 加载由远端或运行期配置下发的 HTML 引导页（不落盘在 APK 本地）。
  3. 代码在渲染前将模板占位符 `%Enable_Accessibility_Service%` 动态替换为 `Build.MODEL + 配置串 ai` 并按系统语言本地化，伪造出贴合当前小米手机型号的系统原生更新提示界面，页面内点击按钮即调用 `Android.openAccessibilityService()`。
* **真实诱骗原话 / 界面文案**：

> **【WebView 远端引导页占位模板（`ahcgthtk#onCreate` RC4 解密串）】**
> * `"%Enable_Accessibility_Service%"`（启用无障碍服务——运行期动态替换为当前机型 `Build.MODEL` 与配置串的组合文案）

#### 阶段 3：导出服务 1 秒死循环强制重拉系统设置页

* **行为序列与强迫交互**：
  1. JS 桥 `ahcgthtk$c#openAccessibilityService` 调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 将用户送往系统无障碍服务列表，列表中仅显示无任何用途说明的 `Update` 条目。
  2. 与此同时，导出后台服务 `com.dfxsdgr.qvoor.drrwfkdgeutko#onStartCommand` 在检测到小米设备后进入 `while(true)` 死循环：每次 `sleep(1000)` 复查无障碍授权状态，只要服务未开启或本地状态标志 `ab != "1"`，便以 `FLAG_ACTIVITY_NEW_TASK | FLAG_ACTIVITY_CLEAR_TOP` 等标志反复将 `android.settings.ACCESSIBILITY_SETTINGS` 强压回前台。
  3. 受害者无论点击返回键或试图切出设置页，均会在 1 秒内被重新弹回设置界面，不存在取消、跳过或退出分支；异常分支仅记录内部日志 `"error 45235"`。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务伪装名称（`AndroidManifest.xml` `<service android:label>`）】**
> * `"Update"`（更新；无任何 `android:description` 说明文本）

#### 阶段 4：隐藏桌面图标、MIUI 自动授权点击与防撤权回传

* **行为序列与强迫交互**：
  1. 一旦受害者被迫开启 `Update` 无障碍服务，`b.e(Context)` 立即调用 `setComponentEnabledSetting` 将入口组件 `shxptsks` 设为 `COMPONENT_ENABLED_STATE_DISABLED`，使桌面 `Google` 图标瞬间消失以实现隐身驻留。
  2. 获权后的无障碍服务 `ociucqlhfkiqks`（配置 `res/xml/esoh.xml`）开启全局 `canRetrieveWindowContent="true"` 监控窗口变化，自动检索并点击系统权限弹窗 `com.android.permissioncontroller:id/permission_allow_button` 及小米权限管理界面 `com.miui.permcenter...PermissionsEditorActivity` 的授权控件。
  3. 当受害者尝试进入设置关闭无障碍服务时，木马触发防撤权逻辑（借助 `GLOBAL_ACTION_BACK`/`HOME` 将用户顶出设置页）并记录阻断日志 `"Blocked attempt to disable accessibility service[143523#]"`，同时将采集的无障碍事件按参数 `sti=009&q=saved_accessibility_events&zip=q1&ws=` 压缩打包上传服务端。
* **真实诱骗原话 / 界面文案**：

> **【获权后防撤权与事件外传内部控制串（DEX RC4 解密明文）】**
> * `"Blocked attempt to disable accessibility service[143523#]"`（已阻止尝试关闭无障碍服务[143523#]）
> * `"sti=009&q=saved_accessibility_events&zip=q1&ws="`（上报参数：已保存的无障碍事件压缩上传请求）

---

### 真实样本静态逆向与代码对抗特征

* **三层字符混淆与无落盘 HTML**：
  * APK 体积 `354,922` 字节，含 17 个压缩条目与单个明文 `classes.dex`（`616,484` 字节，无 `.so` 文件及商用加壳特征）。
  * DEX 内全部敏感字符串与包名/配置均采用「前 12 字符作 RC4 密钥 + Base64 + 十六进制解码」三层编码加密；引导页 HTML 正文不在包内落地，完全由配置字段 `aO` 在运行期注入 `WebView`。
* **小米定向与强迫循环控制流**：
  * `com.dfxsdgr.qvoor.shxptsks#onCreate` 校验 `Build.MANUFACTURER == "xiaomi"`，非小米设备直接 `finish()`。
  * `com.dfxsdgr.qvoor.drrwfkdgeutko#onStartCommand`（`exported=true`）在 `while(true)` 中以 `sleep(1000)` 轮询并重拉 `android.settings.ACCESSIBILITY_SETTINGS`；捕获异常时仅写入 `"error 45235"`。
* **隐身组件、权限与防撤权原语**：
  * 清单包含 `toe`、`iwmyer`、`azdncjcmq` 等 `label=""` 且 `excludeFromRecents="true"` 的 `Theme.NoDisplay` 隐形 Activity；获权后 `b.e(Context)` 禁用桌面入口 `shxptsks`。
  * `res/xml/esoh.xml` 声明 `typeWindowContentChanged|typeWindowStateChanged` 与 `canRetrieveWindowContent="true"`（未设 `isAccessibilityTool`），代码包含 `PERFORM_GLOBAL_ACTION` 防撤权逻辑以及 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE` 等窃密权限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GBHackers — Hackers Breached MDM Servers to Install Android Malware（关联情报源标识）](https://gbhackers.com/hackers-breached-mdm-servers-to-install-android-malware/)
* **真实下载样本**：
  * `Cerberus` APK（SHA-256：`6291192d0c2f6318f9a4f345203b35cfe140be53889f9fefdd8e057a4f02e898`）：
    * 样本总库归档：[Cerberus_6291192d0c2f6318.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Cerberus_6291192d0c2f6318.apk)
    * 原始样本文件：[cebruser__6291192d0c.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/cebruser__6291192d0c.apk)
    * 本地静态审计档案：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/cebruser__6291192d0c/静态审计报告.md)
