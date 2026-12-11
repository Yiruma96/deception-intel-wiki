# [sample] GoldPickaxe（com.lsewzhl.evzhtsy / b72d9a6b）仿冒泰国 Digital Pension 政务应用诱开无障碍与 AI 刷脸生物特征窃取木马样本剖析

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用 + 伪造政务 KYC 刷脸活体生物特征窃取（假冒政府工作人员社交引流 + 抄袭官方政务简介掩护无障碍权限 + 端内诱录人脸视频与证件照用于 Deepfake 换脸盗刷）
* **活跃时间与地区**：2024 年在野捕获（MalwareBazaar 收录；本机分析日期 2026-12-06）· 针对泰国中老年退休群体定向投放，冒充泰国财政部会计总署（Comptroller General's Department）人员实施社工诈骗，具体受害人数与涉案金额未在单包档案中披露
* **涉事软件与样本**：伪装桌面应用名 `Digital Pension`（包名 `com.lsewzhl.evzhtsy`，`targetSdk=32`）；家族 `GoldPickaxe`（与 `GoldFactory` 华语黑产团伙同源）；无障碍服务类 `com.ojbk.mookno.service.HelpService`（配置文件 `res/xml/dmh.xml`，服务描述资源键 `yq1`）；声明权限共 18 项，含 `BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 等，内嵌 14 份 HTML/JS 资产；SHA-256 `b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GoldPickaxe_b72d9a6bd2c3_b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GoldPickaxe_b72d9a6bd2c350f4.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充泰国政务人员 LINE 引流与侧载安装

* **行为序列与强迫交互**：
  1. 诈骗分子通过即时通讯工具 LINE 主动联系受害者，冒充泰国财政部会计总署（กรมบัญชีกลาง）工作人员，以「领取或更新退休金/养老金福利」为名发送钓鱼下载链接。
  2. 受害者点击链接后，被迫通过浏览器侧载安装高仿官方图标与名称的恶意 APK `Digital Pension`（随机字母包名 `com.lsewzhl.evzhtsy`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（LINE 社工引流说辞）】**
> * 诈骗分子冒充泰国政府部门工作人员，向受害者谎称需要下载安装官方 `Digital Pension` 应用以「领取/更新养老金福利」。

#### 阶段 2：单步借口弹窗阻断与拒权循环重弹引导（行为序列参照）

* **行为序列与强迫交互**：
  1. 应用启动后展示权限要求提示框，以政务或金融账户安全核验为必需前置条件，要求受害者授予系统权限才能继续使用核心业务功能。
  2. 当用户取消或拒绝授权返回后，应用不提供合法降级或跳过出口，而是持续重复弹出同类强制授权限窗，逼迫用户进入系统「无障碍」设置列表。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内弹窗逐字泰语原文。

![阶段 2 实景（同序列本机实拍参照）：BAWAG PSK Security 同序列 9 帧真机 UTG 参照流转，展示单步显性借口弹窗 Permission required（Enable permission ... to continue）引导跳转无障碍列表、并在点击 Deny 返回后间隔 +2.0s / +10.5s 反复重弹诱导弹窗（RELAUNCHED_LURE_DIALOG）的强迫交互形态](../../../../assets/samples/android/21a682236b42_utg_storyboard.png)

#### 阶段 3：整段抄袭政府官网简介掩护开启无障碍服务

* **行为序列与强迫交互**：
  1. 受害者跳转至系统「无障碍」列表并点开 `Digital Pension` 条目详情页（绑定服务 `com.ojbk.mookno.service.HelpService`）。
  2. 恶意软件并未在服务描述中提及任何「读取屏幕内容」或「模拟手势点击」等无障碍能力用途，而是在 `res/xml/dmh.xml` 的 `android:description`（资源键 `yq1`）中整段抄袭泰国会计总署的官方泰语政务简介，占满详情页说明区，使中老年退休受害者误以为其是政府正规系统升级必需组件而打开开关。
  3. 面对系统弹出的无障碍全权控制高危警告弹窗，受害者因受官僚长文麻痹而确认授予权限，导致设备屏幕读取与后台短信读取能力落入木马控制。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务详情页描述原文（提取自 `res/xml/dmh.xml` -> `yq1`）】**
> * `"DigitalPensionคือแอพพลิเคชั่นจากกรมบัญชีกลางพัฒนาระบบบำเหน็จบำนาญและสวัสดิการรักษาพยาบาล (Digital Pension) เพื่อบูรณาการฐานข้อมูลภาครัฐ ปรับปรุงระบบการสั่งจ่ายและการจ่ายตรงเบี้ยหวัด บำเหน็จบำนาญ และเงินอื่นในลักษณะเดียวกัน รวมถึงเชื่อมโยงข้อมูลจากระบบจ่ายตรงเงินเดือน..."`（DigitalPension 是由泰国会计总署开发的养老金与医疗福利系统（Digital Pension）应用程序，用于整合政府数据库、改进津贴、退休金及同类款项的直接发放流程，并对接薪资直发系统……）

![阶段 3 实景（同序列本机实拍参照）：BetterLauncher 同序列 9 帧真机 UTG 参照流转，展示应用说明页跳转 Android 系统 Accessibility 列表、服务开关详情页以及系统最终弹出的 Allow ... to have full control of your device?（含 View and control screen 与 View and perform actions 警告）授权弹窗](../../../../assets/samples/android/69f1433daddd_utg_storyboard.png)

#### 阶段 4：端内假 KYC 刷脸诱导与 AI 换脸银行盗刷

* **行为序列与强迫交互**：
  1. 获取无障碍与短信权限后，恶意应用在端内展示仿冒「退休金实名活体认证」页面，要求受害者拍摄身份证件正反面并录制人脸视频。
  2. 页面引导受害者严格配合做出「张嘴」「眨眼」「左右转头」等活体检测动作；若首次识别故意报错，则诱导用户反复重录多角度高清人脸视频。
  3. 团伙同步利用无障碍与短信权限截获短信验证码及设备指纹，将采集到的高清人脸视频与证件素材用于在自有设备上对泰国银行 App 实施视频流注入（AI Deepfake 换脸），绕过银行大额转账生物核验完成资金收割。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（端内假 KYC 活体核验指令）】**
> * 应用内以「退休金实名活体认证」为名引导用户拍摄身份证件并完成「张嘴/眨眼/左右转头」动作录制人脸视频，在提示首次识别失败后要求重新录制多角度视频。

---

### 真实样本静态逆向与代码对抗特征

* **容器与静态可读性**：未加壳标准 APK，仅含 1 个未加密 DEX 文件（共 `5,318,140` 字节），无商用加壳保护特征；`AndroidManifest.xml` 明文声明 18 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 等，内嵌 HTML/JS 资产共 14 份。
* **华语黑产开发指纹与外部品牌完全割裂**：应用包名随机化为 `com.lsewzhl.evzhtsy`，桌面显示名与图标完全本地化为泰国官方政务服务 `Digital Pension`，但其注册的无障碍服务类却保留了中文网络用语开发命名 `com.ojbk.mookno.service.HelpService`（与 Group-IB 披露的华语背景 `GoldFactory` 团伙开发特征吻合）。
* **「长文本官文掩护」对抗策略**：不同于部分仅填数个字符或留空的黑产样本，本样本利用 `res/xml/dmh.xml` 引用长达整段的官方泰语政务介绍 `yq1` 填满系统无障碍说明区，全文只字不提无障碍控制功能，专门绕过仅以描述长度判定异常的启发式检查。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地样本库单包实测逆向归档）
* **真实下载样本**：
  * `GoldPickaxe` APK / 加密归档包（MalwareBazaar 来源 · SHA-256：`b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875`）：
    * 样本总库归档（APK）：[GoldPickaxe_b72d9a6bd2c350f4.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GoldPickaxe_b72d9a6bd2c350f4.apk)
    * 样本总库归档（ZIP，密码 `infected`）：[GoldPickaxe_b72d9a6bd2c3_b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GoldPickaxe_b72d9a6bd2c3_b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.zip)
    * 本地解包样本：[b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b72d9a6bd2c350f4/b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.apk)
    * 本地加密归档包：[b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.zip)
