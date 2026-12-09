# [sample] Android_Cerberus_2023Turkish1WordDelta_5362c410（Cerberus 土耳其假系统更新实样：一词微差规避与加密载荷投递）

* **攻击类型**：其他用户行为诱骗 · Android 银行木马与加密二阶段投递器（假系统更新伪装 + 应用名/无障碍服务名一词微差规避 + `Theme.NoDisplay` 空标题隐身 + `DexClassLoader` 加密容器加载）
* **活跃时间与地区**：2023 年样本（MalwareBazaar 2022–2026 收录，本机静态逆向分析）· 面向土耳其语用户（应用与服务标签采用土耳其语，具体感染量与涉案金额未在单包档案中披露）
* **涉事软件与样本**：伪装桌面应用名 `Player Sistem Güncelleme`（无障碍服务名 `Player Güncellemesi`，包名 `foztfoooubzwjwkapdthkpmw.zifgisscqs.gylqexbgzbysbeituofejtazcwh`，`targetSdk=29`）；恶意家族 `Cerberus`；无障碍服务类 `hirmriumcrggxxcgwjox.jsainzbmudc.qia.xjnebkglqnohbb`；Launcher 类 `hirmriumcrggxxcgwjox.jsainzbmudc.qia.tjhrxdtsttubyve`；加密二阶段容器 `assets/mUQtlh.json`（660,116 字节，偏移 4 起为 `1f 8b` gzip 流）；AOSP 测试签名证书 `Email=android@android.com, CN=Android, OU=Android, O=Android, L=Mountain View, ST=California`；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`（声明 20 项权限）；SHA-256 `5362c4101f153eedaca5344cdec4897af155b364dd1609ad19a495af745fcc50`（本地样本总库路径：[Cerberus_5362c4101f153eed.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Cerberus_5362c4101f153eed.apk)）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：土耳其语假系统更新包装与泄露证书签名

* **行为序列与强迫交互**：
  1. 样本构造随机 64 字符超长包名 `foztfoooubzwjwkapdthkpmw.zifgisscqs.gylqexbgzbysbeituofejtazcwh`，并使用公开泄露的 AOSP 测试密钥（`android@android.com`）签名。
  2. 攻击者将桌面显示名设为土耳其语 `Player Sistem Güncelleme`（Player 系统更新），将无障碍服务名微调一词设为 `Player Güncellemesi`（Player 更新），规避针对桌面名与服务名完全相同的静态匹配规则；另有通知监听服务标签设为随机串 `wjjvubqd`。
  3. 样本将 `targetSdkVersion` 锁定为 `29`，并省略 `android:isAccessibilityTool` 与 `android:description`，为后续在低版本系统上静默弹窗与避开权限用途展示铺路。
* **真实诱骗原话 / 界面文案**：

> **【桌面启动器图标伪装名称（`AndroidManifest.xml` `<application android:label>`）】**
> * `"Player Sistem Güncelleme"`（Player 系统更新）

#### 阶段 2：冷启动 Application 反射解密加载二阶段载荷

* **行为序列与强迫交互**：
  1. 受害者点击桌面图标「Player Sistem Güncelleme」后，进程在任何 Activity 创建前先触发 `Aunhappyprogram#attachBaseContext()` 回调。
  2. 一阶段壳依次执行 `agentlobster → frogribbon → erodewire → pairdigital → rugquestion` 调用链，并通过 `Obringrate#casegreen()` 反射构造 `DexClassLoader`（`getConstructor` + `newInstance` + `setAccessible`），将伪装成 JSON 的加密 gzip 容器 `assets/mUQtlh.json` 解密并加载到内存。
  3. 解密后方才实例化位于二阶段 DEX 中的唯一 Launcher Activity `hirmriumcrggxxcgwjox.jsainzbmudc.qia.tjhrxdtsttubyve`（同时注册了 `android.app.role.SMS` 角色入口），一阶段明文 `classes.dex` 中完全不包含业务界面与引导 UI 代码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（引导弹窗与说明页 UI 文案全部藏于加密二阶段载荷 `assets/mUQtlh.json` 中，静态不可见）。

#### 阶段 3：隐身空标题跳转与无说明无障碍服务开启

* **行为序列与强迫交互**：
  1. 清单中预先部署了多个 `android:label=""` 并搭配 `Theme.NoDisplay`、`Theme.Translucent.NoTitleBar` 及 `excludeFromRecents` 的隐身 Activity（如 `nlnoqordql`、`wfhxquzg`、`kpdfpah`），其余 Activity 的 `label` 则指向包内未解码出明文的占位资源（`label_barely`、`label_vacuum`、`label_position`）。
  2. 受害者被引导至系统设置 `android.settings.ACCESSIBILITY_SETTINGS` 后，列表中显示名为 `Player Güncellemesi` 的服务条目；由于服务完全未声明 `android:description`，系统列表中不展示任何用途说明，用户无法得知该服务将读取全屏窗口内容。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务名称（`AndroidManifest.xml` `<service android:label>`）】**
> * `"Player Güncellemesi"`（Player 更新；无任何用途说明文本）

#### 阶段 4：全屏窗口抓取、设备管理员防卸载与短信窃取

* **行为序列与强迫交互**：
  1. 用户启用 `Player Güncellemesi` 服务后，系统绑定二阶段载荷内的无障碍服务 `hirmriumcrggxxcgwjox.jsainzbmudc.qia.xjnebkglqnohbb`；`res/xml/dcbyuo.xml` 开启 `canRetrieveWindowContent="true"`、`flagIncludeNotImportantViews`、`flagReportViewIds` 并监听 `typeWindowContentChanged|typeWindowStateChanged`，持续通配抓取前台界面内容与控件 ID。
  2. 样本同步声明设备管理器广播接收器（`BIND_DEVICE_ADMIN` + `res/xml/whhhlxfkse`）与电池优化白名单请求（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`），结合 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE` 与 `RECORD_AUDIO` 权限完成短信拦截与后台持久驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（获权后由二阶段加密载荷静默接管，包内 `assets/*.html` 与 `assets/lpc/*.json` 经核验均为第三方 MoPub/UnityAds 广告渲染 SDK 自带资源，非本应用诱导页面）。

---

### 真实样本静态逆向与代码对抗特征

* **一阶段壳与加密二阶段容器**：
  * APK 体积 `1,716,416` 字节，共 76 个压缩条目，无原生 `.so` 库，仅含 1 个明文 `classes.dex`（仅包含 `hgztointzudgq`、`ifllkexo`、`ldfxpkwseu` 3 个壳包共 50 个类）。
  * `foztfoooubzwjwkapdthkpmw.zifgisscqs.gylqexbgzbysbeituofejtazcwh.Aunhappyprogram#attachBaseContext` 调用 `Obringrate#casegreen` 反射实例化 `DexClassLoader`，加载 `assets/mUQtlh.json`（660,116 字节，偏移 4 起为 `1f 8b` gzip 头，且压缩后长度大于原始长度的加密混淆容器）。
  * Manifest 中声明的无障碍服务 `hirmriumcrggxxcgwjox.jsainzbmudc.qia.xjnebkglqnohbb` 与 Launcher `tjhrxdtsttubyve` 等 21 个 `qia.*` 业务类在明文 `classes.dex` 中均不存在实现。
* **三方身份错配与 UI 隐匿配置**：
  * 桌面名 `Player Sistem Güncelleme` 与无障碍服务名 `Player Güncellemesi` 构成一词微差规避；全包随机词拼接命名，且 `res/values` 下无 `strings.xml`。
  * 多个 Activity 声明 `android:label=""`、`excludeFromRecents="true"` 及 `Theme.NoDisplay` / `Theme.Translucent.NoTitleBar`。
* **无障碍与持久化配置**：
  * `res/xml/dcbyuo.xml` 配置 `canRetrieveWindowContent="true"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`、全局通配监听（未限定 `packageNames`）、`typeWindowContentChanged|typeWindowStateChanged`、`flagIncludeNotImportantViews|flagReportViewIds`。
  * 独立声明 `BIND_DEVICE_ADMIN`（`@xml/whhhlxfkse`）与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 强化防卸载与保活。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为基于 MalwareBazaar 2022–2026 收录样本的本地单包实测逆向归档）
* **真实下载样本**：
  * `Cerberus` APK（SHA-256：`5362c4101f153eedaca5344cdec4897af155b364dd1609ad19a495af745fcc50`）：
    * 样本总库归档：[Cerberus_5362c4101f153eed.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Cerberus_5362c4101f153eed.apk)
    * 原始样本文件：[Cerberus__5362c4101f.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Cerberus__5362c4101f.apk)
    * 本地静态审计档案：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Cerberus__5362c4101f/静态审计报告.md)
