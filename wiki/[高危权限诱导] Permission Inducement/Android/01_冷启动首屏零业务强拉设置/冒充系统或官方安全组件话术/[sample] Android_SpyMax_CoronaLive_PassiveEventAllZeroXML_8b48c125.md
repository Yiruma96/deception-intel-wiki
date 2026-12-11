# [sample] Android_SpyMax_CoronaLive_PassiveEventAllZeroXML_8b48c125（SpyMax 疫情主题 corona live 1.1：零引导纯静默无障碍 + 缺失 XML 元数据全事件监听 + 内嵌二阶段 APK）

* **攻击类型**：高危权限诱导 · Android 纯静默无障碍间谍服务与双层外壳投递（疫情热点伪装 + 远端 WebView 外壳 + 缺失元数据全事件屏幕文本采集 + 内嵌二阶段 APK）
* **活跃时间与地区**：2020 年 COVID-19 疫情期间在野样本（源自 Lookout 2020 年商业监控软件疫情利用报告与 MalRadar 数据集，本机深度取证日期 2026-12-07）· 签名证书含土耳其语占位字段（`sahte@gmail.com` 等），具体受害地区与感染量未在单包档案中披露
* **涉事软件与样本**：伪装桌面应用名 `corona live 1.1`（构建器默认占位包名 `package.name.suffix`，`targetSdk=22`）；内嵌二阶段载荷 `res/raw/slwqmhhqewhpzazxptwikxx4218`（解包为 `com.goyal.website2apk`，显示名同为 `corona live`）；恶意家族 `SpyMax`（`SpyNote / SpyMax` 家族）；签名证书主题 `Email Address: sahte@gmail.com, Common Name: Benim ismim, Organizational Unit: Benim Firmam, Organization: Benim Firmam, Locality: Antan, State/Province: SANANE, Country: rb`；无障碍服务类 `package.name.xixwfcyemxe41912`、启动入口 `package.name.dofnwdaxsirxggzmbgcofnoqgznyhsmupoyafyk4198`、核心后台服务 `xixwfcyemxe41911`、外发组件 `opefguoxadjzqopytxpcmppmurtkpwoykpfquvn4192`；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`CALL_PHONE`、`CAMERA`、`READ_CONTACTS`、`READ_SMS`、`RECORD_AUDIO`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`（清单实测声明 28 项 / 报告统计 29 项；`a11y=1`、`admin=0`、`vpn=0`）；SHA-256 `8b48c12522aad0a2125e71a08403e1c6590295de30a12b97e9c2404caba03d69`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_8b48c12522aad0a2.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：新冠疫情热点伪装与透明远端 WebView 外壳启动

* **行为序列与强迫交互**：
  1. 样本借 2020 年新冠疫情关注度将桌面显示名伪装为 `corona live 1.1`，诱导希望查看疫情实时资讯的受害者下载安装，包名则直接保留 SpyMax 构建器默认值 `package.name.suffix`。
  2. 因 `targetSdkVersion=22`，真机首次运行触发系统权限复核页（`ReviewPermissionsAct`），将短信、通话记录、联系人、文件与媒体、相机、麦克风、位置及电话共 8 组权限开关默认开启，随后弹出旧版 Android 兼容性警告对话框。
  3. 入口 Activity `package.name.dofnwdaxsirxggzmbgcofnoqgznyhsmupoyafyk4198` 采用 `Theme.Translucent.NoTitleBar` 透明主题，在 `onCreate()` 中先判断门控条件（不满足则直接 `finish()`）；门控通过后，加载仅含一个透明背景（`#01ffffff`）全屏 `WebView` 的布局 `res/layout/mampgzvnunms4221`，通过 `wv.loadUrl()` 加载配置字符串资源 `0x7f05000b` 指向的远端网页充当表面外观，同时执行 `startService` 拉起后台服务 `xixwfcyemxe41911` 并释放内嵌 APK。
* **真实诱骗原话 / 界面文案**：

> **【疫情热点主题伪装名称（`res/values/strings.xml`）】**
> * `"corona live 1.1"`（外层宿主应用桌面显示名，资源键 `pnpowsmcwrtv4208`）
> * `"corona live"`（资源键 `ithdqxvbri4207` 及内嵌二阶段封装应用 `app_name` / `sharesubject`）
>
> **【内嵌网页封装壳报错页文案（`assets/404r.html`）】**
> * `"Oops, Some Error Occured!"`（糟糕，发生了一些错误！）
> * `"TRY AGAIN"`（重试）

#### 阶段 2：纯静默无障碍注册与无名条目隐匿

* **行为序列与强迫交互**：
  1. 与主动死循环拉起系统设置页的 `SpyMax` 变体不同，本样本全包不含 `ACTION_ACCESSIBILITY_SETTINGS` 或 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转调用，也不包含任何应用内引导弹窗、本地教学 HTML 或悬浮遮罩。
  2. 清单中声明的无障碍服务 `package.name.xixwfcyemxe41912` 刻意省略 `android:label`、`android:description` 与 `accessibility-service` 元数据 XML，亦未设置 `isAccessibilityTool`；用户在系统无障碍列表中仅能看到随机字母串类名 `package.name.xixwfcyemxe41912` 且没有任何用途说明，需依赖线下社工或外部客服指引用户自行在设置中查找并开启。
  3. 样本内 `wjauzxfrmalphcvyas4193.acc()` 仅静默读取 `Settings.Secure` 的 `"enabled_accessibility_services"` 用于判断权限是否就绪，未开启时不弹窗、不重试、不形成拒权跳转循环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内诱导文案（全包未内置面向用户的无障碍引导说明）。

![阶段 2 实景（本机实拍）：SHA-256 前缀 8b48c12522aa 真机 UTG 8 帧实采，记录 corona live 1.1 在权限复核页一次性索要全部 8 组敏感权限、弹出兼容性警示后退居后台并驻留空通知图标，静态拉起多个随机命名混淆组件均不渲染应用内引导页面](../../../../assets/samples/android/8b48c12522aa_utg_storyboard.png)

#### 阶段 3：双层网页外壳掩护与全事件屏幕文本窃密

* **行为序列与强迫交互**：
  1. 一旦用户在系统设置中开启该无名服务，系统回调 `xixwfcyemxe41912#onServiceConnected()`，服务随即配置 `eventTypes=-1`（全事件监听）、`flags=89`、`feedbackType=16`，且监听范围不限定 `packageNames`（全局通配）。
  2. 此后每当其他应用触发窗口或交互事件，`onAccessibilityEvent()` 便将全部事件分发至 `s()` 方法，把「来源包名 + 应用名称 + 界面可见文本 + 事件类型」写入本地文件，再由 `opefguoxadjzqopytxpcmppmurtkpwoykpfquvn4192.se()` 执行数据外发。
  3. 同时，样本将内嵌于 `res/raw/slwqmhhqewhpzazxptwikxx4218` 的二阶段 APK（`com.goyal.website2apk`，基于 Website 2 APK Builder 生成的同名 `corona live` 网页封装壳，独立包名与独立签名）释放落地，以“外层静默间谍木马 + 内层网页浏览外壳”掩盖恶意窃密活动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与明文可读性**：未加壳标准 APK，主 DEX 完全未加密且无商用加壳特征（1 个 DEX 共 `43,340` 字节）；`AndroidManifest.xml` 实测声明 28 项权限（原归档统计含衍生权限共 29 项），明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`，DEX 命中 `dynamic_dex_loader`。
* **构造指纹与六年跨度关联**：
  * 保留 SpyMax 生成器默认包名 `package.name.suffix`，Activity 与 Service 类名全部使用随机字母串（如 `dofnwdaxsirxggzmbgcofnoqgznyhsmupoyafyk4198`、`xixwfcyemxe41912`、`wjauzxfrmalphcvyas4193`）。
  * 签名证书 Subject 硬编码为土耳其语占位字段（`sahte@gmail.com`、`CN=Benim ismim`、`OU/O=Benim Firmam`、`L=Antan`、`ST=SANANE`、`C=rb`），与 2026-11-16 捕获的 `spymax`（SHA-256：`60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd`）完全一致。
* **缺失元数据静默无障碍配置**：`package.name.xixwfcyemxe41912` 仅声明 `BIND_ACCESSIBILITY_SERVICE` 与 `intent-filter`，缺少 `android:label`、`android:description` 及 `accessibility-service` 元数据 XML；运行期在 `onServiceConnected()` 中动态硬编码 `eventTypes=-1`、`flags=89`、`feedbackType=16`。
* **关键代码与资源锚点**：
  * 启动入口与透明 WebView：`package.name.dofnwdaxsirxggzmbgcofnoqgznyhsmupoyafyk4198#onCreate`、`res/layout/mampgzvnunms4221`
  * 无障碍采集链：`package.name.xixwfcyemxe41912#onServiceConnected`、`#onAccessibilityEvent`、`#s`
  * 静默开关读取与内嵌载荷：`package.name.wjauzxfrmalphcvyas4193#acc`、`res/raw/slwqmhhqewhpzazxptwikxx4218`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Commercial Surveillanceware Operators Latest to Take Advantage of COVID-19 (Lookout)](https://blog.lookout.com/commercial-surveillanceware-operators-latest-to-take-advantage-of-covid-19)
* **真实下载样本**：
  * `SpyMax` APK（SHA-256：`8b48c12522aad0a2125e71a08403e1c6590295de30a12b97e9c2404caba03d69`）：
    * 样本总库归档：[SpyMax_8b48c12522aad0a2.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_8b48c12522aad0a2.apk)
    * 原始样本文件：[SpyMax__8b48c12522.apk](file:///C:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyMax__8b48c12522.apk)
    * 本地静态审计与 UTG 目录：[静态审计报告.md](file:///C:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyMax__8b48c12522/静态审计报告.md)
    * 关联主事件档案：[CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马.md](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[高危权限诱导]%20Permission%20Inducement/[事件]%20CraxsRAT（SpyMax）东南亚假外卖快递App%205分钟窃密木马.md)
