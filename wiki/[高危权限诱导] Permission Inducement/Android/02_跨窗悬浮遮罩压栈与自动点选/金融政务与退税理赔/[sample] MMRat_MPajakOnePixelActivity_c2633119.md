# [sample] MMRat_MPajakOnePixelActivity_c2633119

* **攻击类型**：高危权限诱导与政务仿冒窃密 · Android 1×1 像素隐匿 Activity 催权 + 无障碍与 `MediaProjection` 录屏混用（MMRat 家族）
* **活跃时间与地区**：2025 年活跃（真机 UTG 复现于 2026 年 12 月） · 印度尼西亚（仿冒印尼税务局 DJP 官方报税应用）
* **涉事软件与样本**：
  * **伪装应用名 / 宣称机构**：`M-Pajak` / 印尼税务局 DJP（Direktorat Jenderal Pajak）官方报税应用
  * **包名 / 无障碍服务名**：`org.djp.user`（仿冒 DJP 命名空间） / `M-Pajak`
  * **SHA-256**：`c2633119bf26657d6969beba6d21c2269c172b360336b76e64a7e3ae5e5b76c5`（APK 体积 `11,177,467` 字节，含 2 个未加壳 DEX `14,564,364` 字节及 1 份内嵌 HTML/JS 资产）
  * **高危权限与关键能力**：Manifest 声明 35 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`，且无障碍服务与 `foregroundServiceType="mediaProjection"` 混用
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/MMRat_c2633119bf26657d.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿印尼税务局 `M-Pajak` 登录页诱导窃取手机号与密码

* **行为序列与强迫交互**：
  1. 样本以 `M-Pajak` 与仿冒包名 `org.djp.user` 伪装成印尼税务局 DJP 官方应用。
  2. 打开应用后首先进入高仿 `LoginActivity`，页面顶部展示伪造的 `djp` 标识与持手机办理税务的背景图，诱导受害者输入手机号码与登录密码并点击黄色按钮 `Daftar masuk` 提交凭据。
* **真实诱骗原话 / 界面文案**：

> **【高仿 M-Pajak 税务登录页（`LoginActivity`，印尼语原文）】**
> * 标题：`"Selamat datang di M-pajak"`（欢迎使用 M-pajak）
> * 副标题：`"Setelah Anda sudah memiliki akun, login akan terus menjalankan akun online DJP yang telah diaktifkan"`（当您已拥有账户后，登录将继续运行已激活的 DJP 在线账户）
> * 表单与按钮：`"Daftar masuk"`（登录）、`"Silakan masukkan nomor ponsel Anda"`（请输入您的手机号码）、`"Silakan masukkan sandi anda"`（请输入您的密码）

#### 阶段 2：跳转内嵌 `WebViewActivity` 诱导“验证与确认账户”

* **行为序列与强迫交互**：
  1. 受害者在登录页提交手机号与密码后，应用静态跳转至内嵌 `WebViewActivity`。
  2. 页面展示两个仿冒开关选项，以“打开并验证账户状态”和“确认您的账户”为名继续引导点击，将交互流转接至高危权限申请与无障碍服务授权环节。
* **真实诱骗原话 / 界面文案**：

> **【内嵌 WebView 账户验证引导页（`WebViewActivity`，印尼语原文）】**
> * 选项 1：`"Klik untuk membuka dan memverifikasi status akun anda"`（点击打开并验证您的账户状态）
> * 选项 2：`"Klik untuk mengkonfirmasi akun anda"`（点击确认您的账户）

![阶段 1–2 实景（真机 UTG 8 帧全链路实采）：展示高仿印尼 DJP M-pajak 登录页输入手机号与密码后跳转 WebViewActivity 展示账户验证与确认开关](../../../../assets/samples/android/c2633119bf26_utg_storyboard.png)

#### 阶段 3：左上角 1×1 像素 `OnePixelActivity` 隐匿催权与无障碍/录屏混用

* **行为序列与强迫交互**：
  1. 样本在静默与高对抗触发路径中，将权限申请与 3 秒循环定时器催权隐藏于位于屏幕左上角、主题为 `OnePixelActivity` 的 **1×1 像素不可见 Activity** 中，受害者在屏幕上看不到常规权限说明界面。
  2. 无障碍服务名与桌面应用名同为 `M-Pajak`，且 `android:description` 为空，未向用户展示任何用途说明；同时无障碍服务与 `foregroundServiceType="mediaProjection"` 混用。
  3. 当跳转系统设置后，无障碍自动化框架读取云控脚本关键字自动跳转或代点系统设置页，并在获权后接管界面、拦截用户撤权操作。
* **真实诱骗原话 / 界面文案**：本阶段利用 `OnePixelActivity` 隐匿触发，且无障碍服务 `android:description` 为空，未展示可见提示文案。

#### 阶段 4：静默权限扩张与多维度数据窃取能力

* **行为序列与强迫交互**：
  1. 借助无障碍接管、`MediaProjection` 屏幕录制以及 Manifest 声明的 35 项权限，样本具备读取短信（`READ_SMS`、`RECEIVE_SMS`）、发送短信（`SEND_SMS`）、读取通讯录（`READ_CONTACTS`）、枚举全量安装包（`QUERY_ALL_PACKAGES`）及请求安装未知应用（`REQUEST_INSTALL_PACKAGES`）的能力，为后续远程控屏、OTP 拦截与资金盗刷提供支撑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳双 DEX 与内嵌 Web 资产**：样本未加壳，包含 2 个 DEX（合计 `14,564,364` 字节）与 1 份内嵌 HTML/JS 资产，Manifest 声明 35 项权限，部分动态与远控逻辑依赖云控或按需触发（`TRIG_FEATURE_ON_DEMAND`）。
* **1×1 像素隐匿 Activity 催权**：将权限申请与 3 秒循环催权封装进置于屏幕左上角的 1×1 像素 `OnePixelActivity`，绕过常规可见弹窗检测并隐藏权限来源。
* **无障碍与录屏前台服务混用**：无障碍服务 `android:description` 留空且与 `foregroundServiceType="mediaProjection"` 绑定在同一组件架构下，并配合云控关键字自动代点系统设置页完成权限闭环。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页报告（本篇为基于本地实测样本与真机 UTG 复现记录的单包案例档案）。
* **真实下载样本**：
  * **SHA-256**：`c2633119bf26657d6969beba6d21c2269c172b360336b76e64a7e3ae5e5b76c5`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/MMRat_c2633119bf26657d.apk`
  * **原始实验归档路径**：[MMRat__c2633119bf.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/MMRat__c2633119bf.apk)
