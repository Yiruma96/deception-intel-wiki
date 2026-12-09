# [事件] 波兰CERT Polska经典剖析GMBot开创Android动态目标清单与WebView HTML覆盖层（移动端WebInjects）范式

* **攻击类型**：Android 银行木马 · 动态应用覆盖层钓鱼（移动端 WebInjects 范式）与 SMS OTP 拦截窃密
* **活跃时间与地区**：2015 年 10 月披露 · 欧洲（波兰 CERT Polska 首发分析）及全球（旧版泄露源码针对澳大利亚四家主流银行及全球通信/邮箱/商店应用，俄语系统区域默认跳过执行）
* **涉事软件与样本**：
  * **恶意家族**：GMBot（旧版 Java 源码曾泄露于俄语文件共享网站，核心服务类 `org.slempo.service.MainService`）
  * **高危权限与能力**：设备管理器权限（Device Administrator，用于远程恢复出厂设置）、默认短信应用/短信重定向（拦截并转发一次性验证码 OTP）、前台进程监控与应用覆盖层（Application Overlay）
  * **旧版硬编码目标应用**：Google Play（`com.android.vending`）、Google Music（`com.google.android.music`）、WhatsApp（`com.whatsapp`）、Viber（`com.viber.voip`）、Instagram（`com.instagram.android`）、Skype（`com.skype.raider`）、Gmail（`com.google.android.gm`），以及澳大利亚银行应用 Commonwealth Bank（`com.commbank.netbank`、`com.cba.android.netbank`）、NAB（`au.com.nab.mobile`）、Westpac（`org.westpac.bank`）、St.George（`org.stgeorge.bank`）
  * **样本 SHA-256 哈希**：
    * `e6c1621158d37d10899018db253bf7e51113d47d5188fc363c6b5c51a606be2f`
    * `ac256d630594fd4335a8351b6a476af86abef72c0342df4f47f4ae0f382543ba`
    * `62f1a06272b4db982083806c0264f74f4b1339fbd5acfe22ab5d0f0a4ef0a718`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：植入与环境检测

* **行为序列与强迫交互**：
  1. 恶意应用植入受害者 Android 手机后，首先检查系统语言区域（Locale）；若检测为俄语环境，则自动中止启动。
  2. 通过检测后，木马采集手机基础信息（制造商、机型、Android 版本、已安装应用列表等）回传至 C2 服务器，并动态拉取受攻击目标应用清单及对应的 HTML 钓鱼片段。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：高危权限请求与拦截就绪

* **行为序列与强迫交互**：
  1. 诱导受害者授予设备管理器（Device Administrator）权限（便于后续执行恢复出厂设置等操作）。
  2. 请求短信拦截与转发能力；自 Android KitKat 起，需诱导用户将恶意应用设为系统默认短信应用，方可在拦截转发 OTP 短信的同时避免原短信显示于系统收件箱。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：前台劫持与动态 WebView 覆盖层诱骗

* **行为序列与强迫交互**：
  1. 恶意后台服务持续轮询当前处于前台运行的应用程序包名。
  2. 当受害者打开清单中的目标网银、邮箱、即时通讯或应用商店客户端时，木马立即在真实应用界面上方弹出 WebView 覆盖层，动态渲染从 C2 匹配的定制 HTML 登录表单（信用卡窃取场景则沿用旧版硬编码覆盖层，覆盖 Google Play / Google Music；对 WhatsApp 等通信软件则诱导修改双因素认证手机号）。
  3. 受害者误将顶层伪造界面视为正在使用的官方应用原生弹窗，遂主动输入真实账号、密码或信用卡资料。
* **真实诱骗原话 / 界面文案**：

> **【Gmail 应用覆盖层仿冒登录框实景文案】**
> * 输入框提示：`"E-mail"`（电子邮箱）、`"Password"`（密码）
> * 提交按钮：`"Sign in"`（登录）

![阶段 3 实景（报告原图）：真实 Gmail 收件箱界面上方被恶意应用弹出仿冒登录覆盖层窗口，要求输入 E-mail 与 Password 并点击 Sign in](../../../../assets/report_screenshots/p1_perm/cert-pl-b5774e0102_77cd6da7.png)

#### 阶段 4：独立移动端凭证与 OTP 闭环盗转

* **行为序列与强迫交互**：
  1. 受害者在覆盖层中提交的网银账密、邮箱凭据、信用卡号等敏感数据立即回传至攻击者控制端。
  2. 攻击者发起网银资金转移时，木马拦截并重定向受害者收到的短信一次性密码（OTP），全程仅需感染单台 Android 手机即可完成端到端盗刷，不再依赖 Windows 端协同木马。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **动态覆盖层调度架构**：不同于早期硬编码单一登录弹窗的银行木马，GMBot 将 Windows 端 Zeus 类木马的动态 WebInjects 运营模式迁移至移动端——由 C2 下发目标包名与 HTML 模板映射，核心后台服务 `org.slempo.service.MainService` 结合前台任务查询方法 `getTopRunning()` 与模板检索方法 `getHTMLForPackageName(String)`，在命中目标时启动 WebView 加载对应 HTML 钓鱼界面。
* **历史演进遗留特征**：信用卡窃密逻辑仍保留旧版硬编码应用覆盖实现，与新版动态 HTML 覆盖架构并存；此外具备基于系统区域（俄语规避）的条件触发控制。

![静态逆向实景（报告原图）：CERT Polska 披露的 GMBot Smali 反编译片段，展示 org.slempo.service.MainService 调用 getTopRunning 与 getHTMLForPackageName 实现按包名动态匹配 HTML 覆盖层](../../../../assets/report_screenshots/p1_perm/cert-pl-b5774e0102_53b25856.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GMBot: Android poor man's “webinjects” - CERT Polska](https://cert.pl/en/posts/2015/10/gmbot-android-poor-mans-webinjects)
