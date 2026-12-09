# [sample] Coper / com.round.mad 伪装 Chrome（TUR 土耳其定向）索取通话管理权限与网银覆盖层窃密样本（657a0826）

* **攻击类型**：密码框诱导 / 高危权限诱导（Android `Coper / Octo` 家族已签名银行木马，面向土耳其区域投递，伪装 `Chrome` 索取通话与短信高敏权限并具备网银/助记词覆盖层窃密特征）
* **活跃时间与地区**：首次捕获 `2025-10-17 21:42:31`（实测分析日期 `2026-12-03`）· 土耳其定向投放（MalwareBazaar 标签含 `TUR`，原文未披露具体发案总量与涉案金额）
* **涉事软件与样本**：投递文件名 `Chrome.apk`；应用显示名 `Chrome`；包名 `com.round.mad`（内部组件命名空间 `com.ahead.*`）；归属家族 `Coper / Octo`（标签 `apk, coper, Octo, signed, TUR`）；APK 体积 `2,514,213` B（1 个未加壳 DEX，`minSdk=26` / `targetSdk=33`，内嵌 3 份 HTML/JS WebView 资产）；高危权限共 33 项（含 `CALL_PHONE`、`FOREGROUND_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`）；核心服务含 `com.ahead.LogSrv` 等；SHA-256 `657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Coper_657a08262d88_657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Coper_657a08262d88b166.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 `Chrome` 启动与通话管理/短信高敏权限诱导

* **行为序列与强迫交互**：
  1. 样本以 `Chrome.apk` 名义在土耳其地区（`TUR`）投放并携带签名（`signed`），安装后表现为 `Chrome` 图标（包名 `com.round.mad`，而组件代码包名则使用混淆后的 `com.ahead.*`）。
  2. 仿真器启动运行后，应用在桌面直接触发 Android 系统运行时权限弹窗，请求授予 `Chrome` 拨打和管理电话权限（`CALL_PHONE`）；同时清单共申请 33 项权限，涵盖短信读取/拦截/发送（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）、应用列表枚举（`QUERY_ALL_PACKAGES`）及忽略电池优化（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`），用于后台常驻及拦截银行二次验证码（OTP）与外呼控制。
* **真实诱骗原话 / 界面文案**：

> **【系统高敏权限授权弹窗（本样本仿真器实采）】**
> * 权限确认文案：`"Allow Chrome to make and manage phone calls?"`（“允许 Chrome 拨打和管理电话吗？”）
> * 按钮选项：`"Allow"`（“允许”）、`"Deny"`（“拒绝”）

![阶段 1 实景（本样本仿真器实采）：伪装 Chrome 在安卓桌面直接拉起系统权限框请求拨打和管理电话权限](../../assets/samples/android/657a08262d88_emu_step1.png)

#### 阶段 2：前台目标监测与 WebView 账密覆盖层窃密（同序列机制参照）

* **行为序列与强迫交互**：
  1. 该样本内置 3 份 HTML/JS WebView 资产，DEX 字符串同时命中 `accessibility`、`update`、`password`、`pin`、`cvv`、`otp`、`seed`、`install`、`overlay`、`chrome`、`security`、`verify`、`credit` 等覆盖整个窃密链条的关键词（不仅涵盖银行登录口令与 OTP，还包含加密钱包助记词 `seed`）。
  2. 后台日志与控制服务（`com.ahead.LogSrv` 等）在监测到目标金融/钱包应用切入前台后，即压栈渲染全屏 WebView 登录覆盖层套取账号口令（以下为同序列 WebView 登录覆盖层机制参照）。
* **真实诱骗原话 / 界面文案**：

> **【WebView 覆盖层登录表单文案（同序列机制参照）】**
> * 表单标题：`"Hey, Login Now"`（“嘿，立即登录”）
> * 输入框占位符：`"Employee ID"`（“员工 ID” / 账号框）
> * 提交与辅助按钮：`"Next"`（“下一步”）、`"Forgot password?"`（“忘记密码？”）

![阶段 2 实景（同序列机制参照）：WebView 覆盖层在目标应用前台渲染全屏账号密码表单窃取登录凭据](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 3：二阶段银行卡号、CVV 与助记词/OTP 联合收割（同序列机制参照）

* **行为序列与强迫交互**：
  1. 基于静态命中的 `cvv`、`credit`、`otp`、`seed` 等凭据关键词，木马在获取初级登录态后可进一步跳转二阶段银行卡核验覆盖层，诱骗受害者输入卡号、CVV 安全码或钱包助记词并点击 `"Continue"`，同时在后台利用已获取的 `READ_SMS`/`RECEIVE_SMS` 权限截获银行交易 OTP 短信完成无感盗刷。
* **真实诱骗原话 / 界面文案**：

> **【二阶段银行卡信息核验覆盖层文案（同序列机制参照）】**
> * 页面标题：`"Enter card details"`（“输入银行卡详细信息”）
> * 卡组织徽标：American Express、VISA、MasterCard、Diners Club、Discover、JCB
> * 输入框占位符：`"Card number"`（“银行卡号”）
> * 提交按钮：`"Continue"`（“继续”）

![阶段 3 实景（同序列机制参照）：仿制银行卡信息填写覆盖层页面诱导输入卡号与支付校验信息](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **包名错位与随机化组件命名**：
  * APK 体积 `2,514,213` B（约 2.4 MB），含 1 个未加壳 DEX 文件，无商用加壳特征；`minSdk=26`、`targetSdk=33`，内置 HTML/JS 资产 3 份。
  * Manifest 包名为 `com.round.mad`，但组件全量采用 `com.ahead.*` 与随机字母/混淆名混合结构（并保留 `com.ahead.LogSrv` 服务名）：
    * **Activities（前 12 个）**：`com.ahead.tdwjlrqtqhhauqf`、`com.ahead.p062p`、`com.ahead.tzmjlgjfdqhfc`、`com.ahead.p045l`、`com.ahead.p075f`、`com.ahead.ycpsttrsga`、`com.ahead.p090h`、`com.ahead.p075m`、`com.ahead.p041j`、`com.ahead.p030x`、`com.ahead.qwwhvefvya`、`com.ahead.p086v`。
    * **Services（前 10 个）**：`com.ahead.cwdgimnuifj`、`com.ahead.p032n`、`com.ahead.danxjuclvds`、`com.ahead.LogSrv`、`com.ahead.gxmctqsouzqgleg`、`com.ahead.p064q`、`com.ahead.vjqrcymgvl`、`com.ahead.p072y`、`com.ahead.p093e`、`com.ahead.smbwxmumbvl`。
* **权限与资产混杂特征**：
  * 清单共声明 33 项权限，关键高敏权限包括：`android.permission.CALL_PHONE`、`android.permission.FOREGROUND_SERVICE`、`android.permission.QUERY_ALL_PACKAGES`、`android.permission.READ_SMS`、`android.permission.RECEIVE_SMS`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`android.permission.SEND_SMS`（未静态声明无障碍服务 XML）。
  * 诱骗语义关键词全覆盖：`accessibility`、`update`、`password`、`pin`、`cvv`、`otp`、`seed`、`install`、`overlay`、`chrome`、`security`、`verify`、`credit`。
  * **第三方宿主/SDK 资产混杂 URL**：静态提取到一批源自第三方应用或 SDK（Instagram、Bilibili、LINE、VlogNow/VN 视频剪辑应用）的接口 URL（如 `api-gw.vlognow.me`、`account.bilibili.com`、`line-apps-*.com` 等），表明样本通过向正常/开源宿主项目或第三方 SDK 资源体注入恶意代码实现重打包伪装。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（657a08262d88）](https://bazaar.abuse.ch/sample/657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a)
* **样本静态提取的第三方/宿主内置 URL（资产混杂痕迹）**：
  * [http://instagram.com/_u/%s](http://instagram.com/_u/%s)
  * [http://static.hdslb.com/images/transparent.gif](http://static.hdslb.com/images/transparent.gif)
  * [http://voom-reboot-status-api.line-apps-beta.com](http://voom-reboot-status-api.line-apps-beta.com)
  * [http://voom-reboot-status-api.line-apps-rc.com](http://voom-reboot-status-api.line-apps-rc.com)
  * [https://account.bilibili.com/answer/base](https://account.bilibili.com/answer/base)
  * [https://api-gw.dev.vlognow.me](https://api-gw.dev.vlognow.me)
  * [https://api-gw.stg.vlognow.me](https://api-gw.stg.vlognow.me)
  * [https://api-gw.vlognow.me](https://api-gw.vlognow.me)
  * [https://api.dev.vlognow.me](https://api.dev.vlognow.me)
  * [https://api.dev.vn.frontrow.com.cn](https://api.dev.vn.frontrow.com.cn)
  * [https://api.stg.vlognow.me](https://api.stg.vlognow.me)
* **真实下载样本**：
  * SHA-256：`657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a`
  * 本地样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Coper_657a08262d88_657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a.zip`
  * 本地样本总库载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Coper_657a08262d88b166.apk`
