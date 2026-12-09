# [sample] APT_Boogr_SikhNet_ForgedBrianActonWhatsAppCert_SamsungDecoy_9ef7031c（定向间谍样本 Sikh Net：伪造 WhatsApp 创始人证书、三星包结构掩护与静默无障碍键录）

* **攻击类型**：APT 定向移动间谍攻击（Android）· 宗教社区应用外壳伪装、系统组件命名混淆、伪造名人签名与全局无障碍键盘记录
* **活跃时间与地区**：2018 年样本（`MalRadar_2014_2021` / `Pool02_UTG_NoA11y`）；关联南亚 DoNot APT（APT-C-35）定向监测行动（针对锡克教社区人群，原文未披露具体感染规模）
* **涉事软件与样本**：
  * **伪装应用**：`Sikh Net`（包名 `com.system.android.sikhnet`，TargetSDK `22`，含 1 个未加壳 DEX 共 `2,172,860` 字节，AndroidManifest 声明 `22` 项权限）
  * **伪造签名证书**：`Common Name: Brian Acton, Organizational Unit: WhatsApp Inc., Organization: Engineering, Locality: US, State/Province: California, Country: 95050`（与同库 DoNot APT 样本 `920f18c5` 共享同一伪造证书模板）
  * **内嵌诱饵包结构**：DEX 内嵌完整 16 个 `com.samsung.android.updater` 骨架类（`BuildConfig`、`R`、`R$anim` 等）
  * **恶意家族**：`Boogr-DoNot-Cluster`
  * **外联外壳与无障碍组件**：远端 WebView 地址 `http://www.thaidateclub.com/gallery0.htm`；无障碍服务类 `com.system.android.sikhnet.nine.ninere`（`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围全局通配未限定 `packageNames`）
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`SEND_SMS`、`WRITE_SETTINGS`
  * **SHA-256**：`9ef7031c21675175d39c99e0afa32d9e1a99b53572ae014126bd8374ead4f708`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Boogr-DoNot-Cluster_9ef7031c21675175.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：宗教社区应用伪装与假系统包名投递

* **行为序列与强迫交互**：
  1. 攻击者以锡克教社区资讯应用 `Sikh Net` 名义面向特定群体定向分发恶意 APK。
  2. 包名故意构造为 `com.system.android.sikhnet` 冒充系统组件，同时在 DEX 中打包 16 个 `com.samsung.android.updater` 类模拟三星系统更新组件以混淆识别，并复用伪造 WhatsApp 联合创始人 `Brian Acton` 的签名证书。
* **真实诱骗原话 / 界面文案**：原文未披露应用投放前的外部社工对话原话。

#### 阶段 2：冷启动加载远端 WebView 外壳页

* **行为序列与强迫交互**：
  1. 用户点击桌面 `Sikh Net` 图标启动 `com.system.android.sikhnet.MainActivity`（布局 `R$layout.activity_main` 内含 `R$id.webview`）。
  2. `MainActivity.onCreate()` 硬编码加载远端 HTTP 网页 `http://www.thaidateclub.com/gallery0.htm`；加载过程中标题栏显示 `"Loading..."`，加载完成后标题栏被更改为 `"Sikh Net"` 掩盖真实来源。
  3. 应用本地未包含任何引导弹窗、悬浮遮罩、`assets` 本地教学网页或 `ACTION_ACCESSIBILITY_SETTINGS` 设置页跳转代码，亦无拒权重跳循环；若存在引导用户开启无障碍的说辞，仅可能通过该远端 WebView 页面动态投放。
* **真实诱骗原话 / 界面文案**：

> **【应用界面与硬编码 WebView 标题/地址】**
> * `"Loading..."`（页面加载进度阶段标题栏显示：“加载中……”）
> * `"Sikh Net"`（桌面显示名及页面加载完成后的标题栏文本：“锡克网络”）
> * `"http://www.thaidateclub.com/gallery0.htm"`（冷启动 WebView 实际加载的远端网页地址）

#### 阶段 3：系统设置内名称复用混淆与手动授权

* **行为序列与强迫交互**：
  1. 由于应用内无设置页跳转逻辑，需依赖外部社工或远端网页诱导用户自行前往系统 `设置 → 无障碍 → 已安装服务` 手动开启服务。
  2. 在系统无障碍列表中，服务项 `android:label` 与 `res/xml/accessibility.xml` 的 `android:description` 均直接复用 `@string/app_name`，仅显示为 `"Sikh Net"`，完全隐藏键盘记录与窗口内容读取功能说明。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表项与功能说明文本】**
> * `"Sikh Net"`（系统无障碍服务名称及功能说明字段完全一致，未提供用途解释）

#### 阶段 4：后台常驻轮询与加密全局键盘记录

* **行为序列与强迫交互**：
  1. `MainActivity.onCreate()` 同步拉起常驻后台服务 `com.system.android.sikhnet.ten`；`ten.onDestroy()` 通过 `AlarmManager` 设定每 20 秒自动重拉以维持后台存活。
  2. 无障碍服务 `ninere` 获权后，`ninere.onAccessibilityEvent()` 监听 `typeViewTextChanged`(16)、`typeWindowStateChanged`(8) 与 `typeViewFocused`(32) 事件，抓取跨应用输入文本与包名并缓存至 `ninelo`，交由 `ninere$keyclass.run()` 线程外发。
  3. 同步触发 `ten$runto.run()` 轮询外发通道，利用硬编码密钥种子生成 AES-128 加密流回传采集数据，并配合短信、通话录音与通讯录读取权限完成全方位监控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **签名与伪装类结构**：APK 含 1 个未加壳 DEX（`2,172,860` 字节），内置 `com.samsung.android.updater` 命名空间下的 16 个完整混淆类，核心恶意类采用数字模式化命名（`nine/ninere`、`ten/ten$runto`、`one/onere`、`eight/eightre`）规避关键词检索。
* **无障碍与加密核心代码锚点**：
  * `res/xml/accessibility.xml`：`canRetrieveWindowContent="true"`，未限定 `packageNames`（全局通配监听），`android:description="@string/app_name"`。
  * `com.system.android.sikhnet.MainActivity.onCreate` / `MainActivity$1.onProgressChanged`：加载远端 `http://www.thaidateclub.com/gallery0.htm` 并拉起 `ten` 服务。
  * `com.system.android.sikhnet.nine.ninere.onAccessibilityEvent` / `ninere$keyclass.run`：全应用文本抓取与线程外发。
  * `com.system.android.sikhnet.ten.ten$runto.gkey`：使用硬编码种子 `"this is agdfhgdfh key"` 经 `SHA1PRNG` 派生 AES-128 加密密钥。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Analysis of DoNot Android Sample (360 威胁情报中心)](https://ti.360.net/blog/articles/analysis-of-donot-andriod-sample/)
  * （关联本地主事件档案：`[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案.md`）
* **真实下载样本**：
  * **来源池**：`MalRadar_2014_2021` / `Pool02_UTG_NoA11y`
  * **SHA-256**：`9ef7031c21675175d39c99e0afa32d9e1a99b53572ae014126bd8374ead4f708`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Boogr-DoNot-Cluster_9ef7031c21675175.apk`
  * **本地实测 APK 路径**：[boogr__9ef7031c21.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/boogr__9ef7031c21.apk)
  * **本地静态审计档案**：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/boogr__9ef7031c21/静态审计报告.md)
