# [事件] GPlayed木马克隆官方商店图标循环诱导激活设备管理器并延迟弹出锁屏绑卡表单案

* **攻击类型**：高危权限诱导 · 仿冒官方商店图标侧载 + 定时器循环强索设备管理器与修改系统设置权限 + 延迟触发不可取消锁屏式信用卡 WebView 表单 + 动态 .NET 编译与插件加载（Android 银行与间谍木马）
* **活跃时间与地区**：2018 年 10 月 11 日由 Cisco Talos 披露（样本签名证书签发时间为 2016 年 12 月 26 日，测试截图显示时间为 9 月 10 日） · 界面主要面向**俄语用户**（用户交互页面多采用俄语编写，但模块化架构可极易适配任意语言） · 报告发布时该样本仍处于最终开发与免杀测试阶段（曾作为整包及分拆 DLL 提交至公共杀毒测试平台探测检出率，所有硬编码 C2 链接当时均已失活，尚未发现大规模野外部署）
* **涉事软件与样本**：
  * **恶意家族**：`GPlayed`（基于 .NET Xamarin 框架开发）
  * **伪装名称与包信息**：桌面图标高仿 Google Apps / Google Play，标签为 `"Google Play Marketplace"`（桌面显示截断为 `"Google Play M.."`）；Android 包名 `"verReznov.Coampany"`，Manifest 应用标签 `"Installer"`，Application 名称 `"android.app.Application"`，自定义 Activity 前缀 `com.cact.CAct`
  * **核心程序集**：`Reznov.DLL`（主程序集，含核心根类 `eClient` 及内置原生能力子类如 `GoogleCC`）、`eCommon.dll`（跨平台支持代码与通用数据结构）
  * **签名证书**：序列号 `1142845707 (0x441e710b)`，算法 `sha256WithRSAEncryption`，签发者与主体均标注为 `CN=Reznov and Co., OU=Reznov, O=Preziki, L=New York, S=NY, C=US`（有效期 `Dec 26 03:46:39 2016 GMT` 至 `Dec 2 03:46:39 2116 GMT`）
  * **高危权限**：`BIND_DEVICE_ADMIN`（设备管理员权限）、允许修改/访问设备系统设置权限、短信读取与截获、位置读取、联系人与通话控制、锁屏设密与擦除等
  * **C2 URL**：`hxxp://5.9.33.226:5416`、`hxxp://172.110.10.171:85/testcc.php`、`hxxp://sub1.tdsworker.ru:5555/3ds/`
  * **SHA-256 哈希**：
    * `Package.apk`: `A342a16082ea53d101f556b50532651cd3e3fdc7d9e0be3aa136680ad9c6a69f`
    * `eCommon.dll`（原文 IOC 拼写为 `eCommon.dl`）: `604deb75eedf439766896f05799752de268baf437bf89a7185540627ab4a4bd1`
    * `Reznov.dll`: `17b8665cdbbb94482ca970a754d11d6e29c46af6390a2d8e8193d8d6a527dec3`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：绕过官方商店侧载分发与桌面高仿图标伪装

* **行为序列与强迫交互**：
  1. 攻击者利用部分开发者绕开官方应用商店直接分发安装包带来的安全盲区，通过第三方非官方渠道投递恶意 APK。
  2. 安装完成后，木马在用户桌面生成一个外观与 Google 官方应用极其相似的图标，并使用 `"Google Play Marketplace"` 作为图标名称（在系统桌面窄列布局下显示为 `"Google Play M.."`），与手机原装的 `"Play Store"` 图标并存混淆视线。
* **真实诱骗原话 / 界面文案**：

> **【恶意应用桌面图标及 Manifest 伪装标签】**
> * `"Google Play Marketplace"`（桌面截断显示 `"Google Play M.."`）
> * `"Installer"`（Manifest 应用标签）

![阶段 1 实景（报告原图）：受感染设备桌面左侧出现仿冒 Google 彩标的恶意应用「Google Play M..」，与右侧正版「Play Store」图标形成视觉混淆](../../../../assets/report_screenshots/p1_perm/blog-talosintelligence-c-483d698114_b33475ad.png)

#### 阶段 2：后台多定时器初始化并死循环强索设备管理器与系统设置权限

* **行为序列与强迫交互**：
  1. 设备启动或木马初始化后，先以内部结构填充 `SharedPreferences` 配置，随即拉起三组定时任务：每 **20 秒**轮询一次 C2 心跳、每 **5 秒**检查并自动重新开启被关闭的 Wi-Fi、每 **10 秒**尝试向 C2 注册设备（外泄手机型号、IMEI、手机号、国家、Android 版本与能力清单）并注册系统唤醒锁（`WakeLock`），同步挂钩短信处理器将全部短信内容与发件人实时转发至 C2。
  2. 初始化的最后一步即提权与权限持久化：木马连续向用户弹出系统**设备管理器（`BIND_DEVICE_ADMIN`）激活请求页**以及**允许应用访问/修改设备系统设置（access the device's settings）授权页**。
  3. 定时器被配置为持续监控授权结果——只要受害者未点击批准，哪怕手动关闭上述授权窗口，界面也会在定时器驱动下立即反复重弹，直至受害者被迫同意授权为止。
* **真实诱骗原话 / 界面文案**：
* 原文未披露权限请求阶段自定义弹窗的逐字提示语（系统级设备管理器激活屏与系统设置权限页由木马定时器循环调起，未批准前无法彻底关闭）。

#### 阶段 3：潜伏延迟 3–5 分钟后全屏锁定渲染 Google 主题绑卡表单

* **行为序列与强迫交互**：
  1. 安装并完成提权后，木马并不会立即弹窗索要银行卡，而是**随机等待 3 至 5 分钟**后才触发内置 `eClient` 子类 `"GoogleCC"`。
  2. `"GoogleCC"` 打开一个内嵌 `WebView`，展示仿冒 Google 主题的多步骤支付引导页面（俄语界面），向受害者索取由攻击者后台预设的指定金额费用，谎称需支付并绑定信用卡才可继续使用 Google 服务。
  3. 在样本默认配置下，该多步绑卡界面被设计为**不可取消、不可从屏幕移除（cannot be canceled or removed from the screen）**，实质上形成类似勒索锁屏的强迫交互体验——受害者若不按步骤填完信用卡信息，便无法退出该界面。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（虚假 Google 服务收费绑卡界面）】**
> * `GoogleCC` 弹窗打开 Google 主题页面，多步引导并要求受害者为使用 Google 服务支付指定金额费用，借此索取完整信用卡信息；页面主要以俄语编写并包含 `'test'` / `'testcc'` 等测试期字符串。

#### 阶段 4：信用卡在线校验外泄、JS 网页注入与远程插件/代码热编译扩展

* **行为序列与强迫交互**：
  1. 受害者按多步流程填入的信用卡要素首先经过在线校验，随后通过混淆编码的 HTTP/WebSocket 通道上传至 C2（如测试链接 `testcc.php`）。
  2. 除自带信用卡窃取外，操作者可通过 `AddInject`、`RemoveInject`、`Evaluate` 指令向木马创建的 `WebView` 动态注册并执行 JavaScript 代码片段，在受害者访问任意网站时窃取 Cookie 或篡改账号、手机号等表单字段。
  3. 当内置功能不足时，攻击者还可通过 `LoadPlugin`、`LoadScript` 远程下发外部插件甚至直接在设备端运行时编译执行新的 .NET 源代码，实现免重新打包的持久化能力扩展，并支持锁屏（`LockNow`）、设密（`SetLockPassword`）、静音（`MuteSound`）、拨号/USSD（`CallPhone`、`SendUSSD`）与全盘擦除（`Wipe`）。
* **真实诱骗原话 / 界面文案**：
* 原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Xamarin / .NET 混合跨平台架构与运行时编译器**：
  * 基于 Xamarin 构建，主程序集 `Reznov.DLL` 包含核心类 `eClient` 及其原生能力子类（如 `GoogleCC`）；通用逻辑与数据结构剥离至跨平台程序集 `eCommon.dll`，便于攻击者将桌面端恶意代码低成本移植至移动端。
  * 木马内置 .NET 编译器对象初始化逻辑，支持在打包资源中预置插件或运行时通过 C2 动态接收 .NET 源码并在端侧即时编译执行。

![静态逆向实景（报告原图）：GPlayed 样本 APK 签名证书详情，可见签发者与主体字段「CN=Reznov and Co., OU=Reznov, O=Preziki, L=New York, S=NY, C=US」及百年有效期](../../../../assets/report_screenshots/p1_perm/blog-talosintelligence-c-483d698114_bcf24a46.png)

* **自定义 Base64 字符替换混淆与 C2 双通道传输**：
  * 所有外传数据先序列化为 JSON 并做标准 Base64 编码，随后执行定制字符替换以逃避常规检测：将 `'='` 替换为 `'AAAZZZXXX'`，`'+'` 替换为 `'|'`，`'/'` 替换为 `'.'`。
  * 通信优先采用 HTTP 标准请求，失败后自动回退至 WebSocket（WebSocket 上仅写入查询参数部分），请求格式如下：

```text
<server path>?q=<IMEI>-<REQUEST CODE>:<Obfuscated Base64 encoded data>
```

* **全量 27 个 C2 控制响应码（Request / Response Codes）**：
  * `Error`、`Registration`、`Ok`、`Empty`、`SendSMS`、`RequestGoogleCC`、`Wipe`、`OpenBrowser`、`SendUSSD`、`RequestSMSList`、`RequestAppList`、`RequestLocation`、`ShowNotification`、`SetLockPassword`、`LockNow`、`MuteSound`、`LoadScript`、`LoadPlugin`、`ServerChange`、`StartApp`、`CallPhone`、`SetPingTimer`、`SMSBroadcast`、`RequestContacts`、`AddInject`、`RemoveInject`、`Evaluate`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GPlayed Trojan - .Net playing with Google Market](https://blog.talosintelligence.com/gplayedtrojan)
