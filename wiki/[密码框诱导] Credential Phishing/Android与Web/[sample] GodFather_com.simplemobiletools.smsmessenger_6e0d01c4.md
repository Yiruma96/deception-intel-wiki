# [sample] GodFather 开源短信包名劫持木马（`Mar Müzik` / `com.simplemobiletools.smsmessenger` / `6e0d01c4`）样本剖析

* **攻击类型**：密码框诱导 · 劫持开源应用包名与远程客服命名空间、滥用无障碍覆盖与录屏能力的 Android 银行木马
* **活跃时间与地区**：2023-05-16（关联事件归档日期） · 土耳其语区（以土耳其音乐播放器 `Mar Müzik` 为桌面诱饵） · APK 全包 `4,577,162` 字节，声明 `15` 项权限，内置 `2` 个 Launcher 入口
* **涉事软件与样本**：
  * **恶意家族**：`GodFather`
  * **伪装应用与包名**：桌面显示名 `Mar Müzik`，劫持知名开源短信应用包名 `com.simplemobiletools.smsmessenger`（`minSdk=26` / `targetSdk=31`）
  * **签名证书**：自动化混淆工具 `Obfuscapk` 默认证书 `CN=Obfuscapk, OU=Obfuscapk, O=Obfuscapk, C=IT`（签发文件 `META-INF/OBFUSCAT.RSA`）
  * **无障碍服务类（原档案登记）**：`com.rsupport.mvagent.Parrot`（冒用合法远程支持厂商 RSUPPORT 命名空间）
  * **权限与 DEX 能力**：Manifest 声明 `15` 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）；DEX 实测命中 `AccessibilityService`、`dispatchGesture`、`AccessibilityNodeInfo`、`MediaProjection`、`createVirtualDisplay`；原档案另登记 `findById`、`findByText`、`globalAction`、`getRootInActiveWindow`、`KeyguardManager`、`PackageInstaller$Session` 及 `TYPE_ACCESSIBILITY_OVERLAY` 能力
  * **SHA-256**：`6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GodFather_6e0d01c4c547_6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GodFather_6e0d01c4c547d235.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：开源应用包名盗用与音乐软件马甲投递

* **行为序列与强迫交互**：
  1. 攻击者将木马重打包为开源短信项目包名 `com.simplemobiletools.smsmessenger`，但在桌面图标与显示名称上伪装为土耳其语音乐播放器 `Mar Müzik`，同时注册 `2` 个 Launcher 入口。
  2. 该变体刻意放弃传统的短信/通话类敏感权限声明，仅申请精简后的基础权限集合，以音乐娱乐工具的低警惕身份诱导受害者完成安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：隐蔽命名空间伪装与无障碍服务诱导授权

* **行为序列与强迫交互**：
  1. 安装启动后，木马借助 `BIND_ACCESSIBILITY_SERVICE` 引导受害者前往 Android 系统无障碍设置列表开启服务（原档案记录其服务类藏身合法远程客服厂商 RSUPPORT 命名空间 `com.rsupport.mvagent.Parrot` 下，企图利用部分策略对远控白名单前缀的宽松处理）。
  2. 受害者在系统无障碍授权提示框中确认允许完全控制设备后，样本即获得读取屏幕节点、监听应用切换与执行模拟手势的权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内额外诱导文字。

![阶段 2 实景（同序列机制参照）：Android 无障碍权限诱导典型真机流转图，从应用引导自动跳转系统 Accessibility 服务列表并点击目标服务，最终弹出「Allow ... to have full control of your device?」系统全权授权确认框](../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：监测银行应用切前台并动态触发账号密码与卡密覆盖层

* **行为序列与强迫交互**：
  1. 无障碍服务持续借助 `QUERY_ALL_PACKAGES` 与窗口内容检索定位受害者设备上安装的金融/银行客户端。
  2. 当目标网银或支付应用切入前台时，木马在宿主应用上方覆盖伪造登录与银行卡核验界面（本地静态核验确认 APK 未内嵌静态 HTML 资产文件，覆盖层页面系运行期动态加载或经字符串/WebView 表单渲染），诱导受害者输入账号密码及银行卡 CVV 信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段逐字覆盖层文案；本地字符串取证命中 `bank`、`cvv`、`password`、`login`、`signin`、`credential` 等银行凭据采集 UI 关键词。

![阶段 3 实景（同序列机制参照）：侦测目标应用切前台后压栈的通用 WebView 登录表单参照画面，页面呈现「Hey, Login Now」标题、账号输入框与「Next」按钮](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 3 实景（同序列机制参照）：网银覆写中串联的银行卡号与安全码核验 WebView 覆盖层参照画面，显示「Enter card details」、卡组织标识、「Card number」输入框与蓝色「Continue」按钮](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

#### 阶段 4：虚拟屏录屏与手势自动化盗刷

* **行为序列与强迫交互**：
  1. 在取得银行登录凭据与卡密信息后，样本通过 `MediaProjection` 与 `createVirtualDisplay` 获取屏幕实时镜像，窃取动态验证码及操作反馈。
  2. 结合 `dispatchGesture` 无障碍模拟手势与锁屏口令探测能力，攻击者可在受害者设备无感状态下发起远控转账与资金转移。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **三重身份碰撞与 `Obfuscapk` 签名特征**：
  * 应用层伪装为土耳其语音乐应用 `Mar Müzik`，包名却盗用开源项目 `com.simplemobiletools.smsmessenger`，内部服务命名空间另套用远程支持厂商 `com.rsupport.mvagent.Parrot`（注：RSUPPORT 类名与部分 DEX API 映射系出自原分析档案记录）。
  * 尽管刻意隐藏在开源与商业包名之下，其签名文件 `META-INF/OBFUSCAT.RSA` 仍直接保留了开源混淆工具 `Obfuscapk` 的默认测试签名信息：`CN=Obfuscapk, OU=Obfuscapk, O=Obfuscapk, C=IT`。
* **权限与字符串边界**：
  * `AndroidManifest.xml` 实测声明 `15` 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES` 与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`。
  * DEX 字节实测命中 `AccessibilityService`、`dispatchGesture`、`AccessibilityNodeInfo`、`MediaProjection`、`createVirtualDisplay`；UI 字符串命中 `bank`、`cvv`、`password`、`login`、`signin`、`credential`，APK 包内无静态 HTML 资产（动态下发/构建覆盖层）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原归档未附外部网页报告链接（归属家族事件：`[事件] GodfatherTech教父科技与飞鹰框架182家银行覆盖层.md`）。
* **真实下载样本**：
  * **SHA-256**：`6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GodFather_6e0d01c4c547_6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GodFather_6e0d01c4c547d235.apk`
