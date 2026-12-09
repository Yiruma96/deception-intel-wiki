# [事件] ERMAC V3 与 PixPirate 银行覆盖层与即时支付劫持

* **攻击类型**：密码框诱导 · Android 银行木马动态 WebView 覆盖层注入（Overlay Injection）与无障碍服务（Accessibility Service）即时支付自动劫持（ATS）
* **活跃时间与地区**：2023–2026 年 · 全球与拉丁美洲（巴西等）
  * **ERMAC V3.0**：2023 年底 V2.0 融合 Hook 僵尸网络代码库；2024 年 3 月 6 日 Hunt.io 发现并获取 `Ermac 3.0.zip` 完整源码泄露；2025 年 7 月至 8 月仍在全球监测到活跃的 C2 服务器、数据外传服务器与管理面板在线，覆盖 **700 余款**银行、购物及加密货币应用（支持 **71 种语言**），内置地理围栏屏蔽 11 个独联体国家/地区（`ua, ru, by, tj, uz, tm, az, am, kz, kg, md`）。
  * **PixPirate 及拉美银行木马生态**：2023 年 2 月起捕获活跃实样，至 2026 年持续在拉美活跃；Zimperium 2026 年报告统计全球共有 **34 个**恶意软件家族针对 **90 个国家**的 **1,243 款**移动银行与金融科技应用，其中拉丁美洲有 **21 个家族**积极针对 **12 个国家**的 **68 款**核心银行与金融科技应用，PixPirate 专门针对其中 **12 款**巴西移动银行应用及 Pix 即时支付体系。
* **涉事软件与样本**：
  * **ERMAC V3.0 MaaS 套件与基础设施**：基于泄露的 Cerberus 与 Hook 代码演进的 Kotlin Android 后门（构建常用包名 `com.amazon.zzz` 或随机化混淆包名）、PHP/Laravel 后端、React 管理面板（页面标题 `ERMAC 3.0 PANEL`）、Golang 数据外传服务（`server_go`，HTTP Basic Auth 头 `Www-Authenticate: Basic realm="LOGIN | ERMAC"`）、Web Builder（标题 `ERMAC 3.0 BUILDER`，集成 `obfuscapk`）；高危权限及能力含无障碍服务、设备管理器、悬浮窗覆盖（WebView）、短信截获、键盘记录、通讯录/Gmail 读取、前置拍照与文件管理。
    * `Ermac 3.0.zip` 泄露源码归档 SHA-256：`175d4adc5fc0b0d8eb4b7d93b6f9694e4a3089e4ed4c59a2828d0667a9992aaa`
    * `server_go` 编译外传服务端 SHA-256：`8c81cebbaff9c9cdad69257f50af0f5208a0d5923659b4e0c3319333f9e8d545`
    * 活跃 C2/面板/外传节点 IP：`141.164.62.236:80/443`、`43.160.253.145:80/8080/8089`、`91.92.46.12:80`、`206.123.128.81:80`、`121.127.231.163:8082`、`121.127.231.198:8082`、`121.127.231.161:8082`、`172.191.69.182:8089`、`98.71.173.119:8089`、`20.162.226.228:8089`、`5.188.33.192:443`
    * 关联本地 `Ermac` 实样（伪装加密收益应用 `CrpyoCollector`）：包名 `com.heruhifosexowe.piwi`，35 项权限、11 个 Launcher 别名、AOSP 测试签名，SHA-256：`4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580`（`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ermac_4ccf02c87de6c0bf.apk`）
  * **PixPirate 家族与关联实样**：
    * 关联本地 `PixPirate` 实样：包名 `com.dam.ninth`，应用名 `Revised Bonus Authenticator`（无桌面 `LAUNCHER` 入口），随机词典签名证书（`CN=kiss, OU=philosophy, O=dairy, L=royal, ST=scarce, C=settlement`），无障碍服务 `com.drunk.disk.chairman`、设备管理器 `com.drunk.disk.reality` 及通知监听服务，声明 `INSTALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW` 等 25 项权限，内嵌国产开源 Auto.js Rhino 脚本引擎，SHA-256：`911fa473f75d48e28384023b4a008d6d0877ad0fa58f9ebf38da1b02a1481314`（`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/PixPirate_911fa473f75d48e2.apk`）
  * **同域及同谱系关联家族与本地实样**：
    * **TeaBot / Anatsa**（本地实样伪装 `VoiceMail`）：三英文词包名 `angry.grant.doll`，无障碍类 `genuine.fever.clerk.ioABoidawOanwDopaWND`，泄露 AOSP 测试签名（`android@android.com`），SHA-256：`b88e7421bc61f4ce20c0694418fc97c1e77cfd3f2053857f87cc47512a55c3d3`（`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TeaBot-Anatsa_b88e7421bc61f4ce.apk`）
    * **Cerberus**（本地实样，ERMAC 早期代码源头家族）：包名 `com.cave.series`，桌面显示名为 27 个连续 ASCII 空格，无障碍与设备管理器标签伪装土耳其语 `ANDROID GUNCELLEME`，Android Debug 私钥签名（`CN=Android Debug, O=Unknown`），SHA-256：`8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4`（`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Cerberus_8beae1f6b21cec17.apk`）
    * Zimperium 2026 同步披露的拉美活跃银行木马家族：全球家族 `TsarBot`（49 款应用）、`CopyBara`（48 款）、`Hook`（34 款）、`zAnubis`（23 款）、`Hydra`（14 款）；拉美区域家族 `BrasDex`（8 款）、`GoatRat`（7 款）、`PixBankBot`（6 款）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：本地化诱饵引流与双阶段 Dropper 侧载投递

* **行为序列与强迫交互**：
  1. **MaaS 构建与本地化伪装**：在 ERMAC V3.0 Web Builder 中，攻击者可为每次行动定制应用名称、C2 地址与加密密钥，并调用 `obfuscapk` 对 APK 进行类名、字符串与 Manifest 属性自动混淆以生成唯一文件哈希。在拉美及全球黑产行动中，攻击者普遍利用 AI 工具实现诱饵文案本地化、脚本编写及高仿钓鱼界面生成，伪装为银行安全插件、系统更新（如 `ANDROID GUNCELLEME`）、语音信箱（`VoiceMail`）或加密收益聚合器（`CrpyoCollector`）。
  2. **双阶段静默投递与隐藏**：以 PixPirate 为代表的巴西即时支付木马常采用双阶段 Dropper 架构分发。受害者被诱导点击钓鱼链接侧载第一阶段安装器后，Dropper 利用 `PackageInstaller.Session` 静默释放并安装无 `CATEGORY_LAUNCHER` 桌面入口的二阶段核心载荷（如 `Revised Bonus Authenticator`），规避用户后续从桌面察觉与卸载。
* **真实诱骗原话 / 界面文案**：权威报告主要侧重后端架构与载荷能力分析，未逐字披露第一阶段引流短信/网页原文（关联实样展示的诱饵应用显示名为 `CrpyoCollector`、`VoiceMail`、`Revised Bonus Authenticator` 及 `ANDROID GUNCELLEME`）。

#### 阶段 2：环境规避、桌面隐身与设备信息回传

* **行为序列与强迫交互**：
  1. **地域围栏与沙箱逃逸**：ERMAC V3.0 Android 后门初始化时首先检测手机运营商所属国家及是否处于模拟器环境；若检测到设备属于 11 个独联体国家/地区（`ua, ru, by, tj, uz, tm, az, am, kz, kg, md`）或运行于分析模拟器，则立即自行卸载并退出。
  2. **多形态桌面隐身**：通过环境校验后，ERMAC 会在首次运行时删除自身桌面启动器图标；本地实样还呈现了 `Ermac`（`4ccf02c8`）声明 11 个 `activity-alias` 图标与名称切换、`Cerberus`（`8beae1f6`）将桌面 `app_name` 硬编码为 27 个连续空白空格等隐身对抗手段。
  3. **设备建档与 C2 轮询**：恶意程序采集设备型号、系统版本、手机号码、SIM 卡信息以及已安装应用列表，经 AES-CBC 加密后回传数据外传服务器，并持续向 C2 轮询指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体交互文案（本阶段以静默后台环境探测、桌面隐身与信道注册为主）。

#### 阶段 3：循环强迫开启无障碍服务与设备管理器权限

* **行为序列与强迫交互**：
  1. **阻断式无障碍授权诱导**：恶意应用通过冷启动弹窗或悬浮提示反复诱导受害者进入系统「无障碍（Accessibility）」设置开启对应服务，以取得全屏窗口内容读取（`canRetrieveWindowContent="true"`）与模拟点击/手势权限。在本地实测 `TeaBot-Anatsa`（`VoiceMail`）中，应用界面底部持续弹出悬浮 Tooltip 提示必须启用无障碍，并引导用户至系统「Downloaded apps」列表点击 `VoiceMail` 开关。
  2. **拒权后死循环重弹与电池优化请求**：在本地实测 `Cerberus`（`com.cave.series`）真机运行流转中，应用以土耳其语全屏引导页指示用户点击 `Devam Et`（继续）并在已安装服务列表点击 `Android Güncelleme`；当用户在系统高危风险弹窗点击 `Deny` 拒绝授权后，木马于 **2 秒后**立即重新拉起同一土耳其语引导页，**5.5 秒后**追加弹出请求允许始终在后台运行的电池优化弹窗，**10.5 秒后**再次回到强制引导页形成循环压迫。
  3. **停用系统防护与夺取设备管理权**：一旦获取无障碍权限，ERMAC 自动利用无障碍节点点击关闭 Google Play Protect 以降低查杀与卸载概率；同时支持 C2 下发 `startadmin` 指令弹出设备管理器激活页，获取 `<force-lock/>` 与 `<wipe-data/>` 权限并防止常规卸载。
* **真实诱骗原话 / 界面文案**：

> **【TeaBot-Anatsa (`VoiceMail`, `b88e7421`) 实采悬浮引导提示】**
> * `"Tooltip: You need enable Accessibility"`（提示：您需要启用无障碍功能）
>
> **【Cerberus (`ANDROID GUNCELLEME`, `8beae1f6`) 实采土耳其语无障碍诱导页】**
> * `"Bir sonraki ekranda erişilebilirlik izni vermeniz gerekmektedir. 1. Devam Et Tıklayınız 2. Yüklü servisler menüsünde veya Android Güncelleme'ye tıklayınız."`（您需要在下一屏幕授予无障碍权限。1. 请点击“继续”（Devam Et） 2. 请在已安装服务菜单中或点击“Android 更新”（Android Güncelleme）。）

![阶段 3 实景（本机实拍）：TeaBot-Anatsa（VoiceMail，SHA-256 b88e7421bc61）底部悬浮提示 You need enable Accessibility 诱导跳转设置](../../assets/samples/android/b88e7421bc61_emu_step1.png)

![阶段 3 实景（本机实拍）：Android 系统无障碍设置列表中的伪装条目 VoiceMail（Off）等待受害者开启授权](../../assets/samples/android/b88e7421bc61_emu_step2.png)

![阶段 3 实景（本机实拍）：Cerberus（com.cave.series，SHA-256 8beae1f6b21c）真机 9 步授权流转与拒权后 +2.0s/+5.5s/+10.5s 循环重弹诱导全过程](../../assets/samples/android/8beae1f6b21c_utg_storyboard.png)

#### 阶段 4：WebView 动态密码框覆盖与 Pix 即时支付静默篡改

* **行为序列与强迫交互**：
  1. **ERMAC V3.0 全屏表单覆盖窃密（700+ 应用）**：木马实时监听前台活动窗口，一旦受害者打开目标列表中的银行、电商或加密货币钱包应用（或由运营者通过 C2 下发 `startinject` 指令），立即从后端 `public/injects/html/` 拉取与目标应用视觉一致的定制 HTML 页面，借助 Android WebView 覆盖渲染于原应用顶部。受害者在假登录框或绑卡/助记词框输入账号、密码、银行卡号或恢复短语后，页面通过 JavaScript 回调 `Android.send_log_injects` 将数据外传至攻击者服务器。此外，ERMAC 还通过全局键盘记录器、拦截全部短信（`getsms`）与读取 Gmail 应用邮件主题/正文（`gmailtitles`、`getgmailmessage`）同步收割 2FA/OTP 验证码。
  2. **PixPirate 黑幕遮蔽与 ATS 即时支付劫持**：在巴西等拉美国家，PixPirate 在用户打开受保护的 12 款目标移动银行应用并完成认证后，利用无障碍专属叠层 `TYPE_ACCESSIBILITY_OVERLAY`（无需额外申请 `SYSTEM_ALERT_WINDOW` 弹窗）配合 `VirtualDisplay` 与 `MediaProjection` 遮挡真实画面，同时借 Auto.js 脚本驱动自动化转移系统（ATS）静默读取界面控件、篡改 Pix 转账目标收款密钥（Pix key）与金额并点击确认，同时拦截短信及通知栏 OTP 验证码完成资金即时转出。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Hunt.io 2025 & Zimperium 2026）】**
> * 当受害者打开目标银行、购物或加密货币应用时，恶意程序即时覆盖渲染与原应用品牌外观一致的定制 HTML 登录/卡密表单，诱导用户输入账户登录凭据、银行卡详情或钱包恢复凭证；在拉美 Pix 转账流程中则在伪造/遮蔽画面掩护下于后台静默完成未授权交易审批。

![阶段 4 实景（报告原图）：Hunt.io 披露的 ERMAC V3.0 后端 public/injects/html/crypt 目录，内含大量加密货币应用仿冒 HTML 注入页及管理更新代码](../../assets/report_screenshots/p2_cred/hunt-io-e97b544c8e_9c42abe5.png)

#### 阶段 5：远控收割、短信蠕虫扩散与防撤权持久化

* **行为序列与强迫交互**：
  1. **全功能远控指令收割**：ERMAC V3.0 支持 C2 下发超过 20 类远程指令，包括利用通讯录群发钓鱼短信扩散（`sendsmsall`）、设置呼叫转移（`forwardcall`）、执行 USSD 查询（`startussd`）、弹出自定义通知钓鱼（`push`）、静默前置拍照（`takephoto`）、远程浏览与窃取文件系统文件（`fmmanager` 的 `ls`/`dl` 模式）、卸载安全或指定应用（`deleteapplication`）以及远控自毁（`killme`）。
  2. **防撤权与屏幕锁定**：依托阶段 3 获取的无障碍与设备管理器权限，此类木马在用户尝试进入系统设置页撤销无障碍或卸载应用时自动监听设置节点并触发返回操作阻止撤权；Cerberus 实样还可随时通过 `<force-lock/>` 锁定屏幕或 `<wipe-data/>` 擦除设备数据销毁取证痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段固定界面文案（ERMAC 的 `push` 命令支持由操作员在 C2 面板动态下发自定义标题与正文通知）。

---

### 真实样本静态逆向与代码对抗特征

* **ERMAC V3.0 源码泄漏架构与核心特征（Hunt.io 2025 披露）**：
  * **五模块 MaaS 工程结构**：`Ermac 3.0.zip`（SHA-256: `175d4adc5fc0b0d8eb4b7d93b6f9694e4a3089e4ed4c59a2828d0667a9992aaa`）包含 `backend`（PHP/Laravel C2 后端）、`frontend`（React 面板）、`golang`（独立编译的 `server_go` HTTP 数据外传服务端）、`docker` 部署配置及 `builder`（Kotlin Android 木马源码与集成 `obfuscapk` 的在线混淆编译面板）。
  * **流量加密与认证机制**：Android 端与 C2 间全部通信采用 **AES-CBC PKCS5** 填充加密，硬编码初始化向量/Nonce 为 `"0123456789abcdef"`；C2 后端默认使用 `ermac_session` Cookie、存在硬编码 JWT 密钥 `"h3299xK7gdARLk85rsMyawT7K4yGbxYbkKoJo8gO3lMdl9XwJCKh2tMkdCmeeSeK"`、硬编码默认账户 `root` / `changemeplease` 及未鉴权注册接口漏洞。
  * **表单注入回调**：自定义 HTML 页面均通过 `Android.send_log_injects` 将表单捕获的账密与卡密回传至宿主木马。
  * **ERMAC 构建特征 YARA 规则（Hunt.io 发布）**：
```yara
rule Ermac_v3 {
  meta:
    author      = "@huntio"
    date        = "2025-08-09"
    description = "ERMAC Android Backdoor"
    version     = "1.0"
  strings:
    $str0  = "com.amazon.zzz" fullword
  condition:
    uint32be(0) == 0x504B0304
      and filesize < 1MB
      and $str0
}
```

![逆向取证实景（报告原图）：Hunt.io AttackCapture 发现的开放目录 141.164.62.236:443 及泄露压缩包 Ermac 3.0.zip](../../assets/report_screenshots/p2_cred/hunt-io-e97b544c8e_bbc2f817.png)

* **关联本地实样深度逆向证据**：
  * **PixPirate（`com.dam.ninth` / `911fa473f75d48e2`）**：APK 未加壳（1 DEX 约 8.84 MB，25 项权限），Manifest 彻底移除 `CATEGORY_LAUNCHER` 入口；`assets/` 目录包含 34 份 JS 文件，实证为武器化编译的国产开源 **Auto.js Rhino 脚本引擎**（含 `assets/init.js` 原版中文注释 `//重定向importClass使得其支持字符串参数` 与 `assets/modules/__RootAutomator__.js`、`__automator__.js`、`__app__.js`），DEX 命中 `a11y_dispatch_gesture`、`mediaprojection_capture`、`virtual_display` 与 **`type_accessibility_overlay`**（绕过单独悬浮窗授权弹窗实现无障碍全屏遮罩）。
  * **Cerberus（`com.cave.series` / `8beae1f6b21cec17`）**：桌面应用名设为连续 27 个 ASCII 空格隐藏图标，无障碍与设备管理器均伪装为 `ANDROID GUNCELLEME`；实测关键 XML 配置如下：
```xml
<!-- res/xml/ykoojnc.xml -->
<accessibility-service
    android:accessibilityEventTypes="0x00000820"
    android:accessibilityFlags="0x00000013"
    android:canRetrieveWindowContent="true" />

<!-- res/xml/hcvtxkwgwp.xml -->
<device-admin>
  <uses-policies>
    <force-lock/>
    <wipe-data/>
  </uses-policies>
</device-admin>
```
  * **Ermac（`com.heruhifosexowe.piwi` / `4ccf02c87de6c0bf`）**：3 DEX 未加壳（约 2.18 MB），声明 35 项权限与 11 个 Launcher `activity-alias`，含 `screen_brightness_zero` 黑屏隐蔽与 `DexClassLoader` 动态加载机制，使用泄露 AOSP 测试密钥签名。
  * **TeaBot-Anatsa（`angry.grant.doll` / `b88e7421bc61f4ce`）**：1 DEX 未加壳（约 5.79 MB），采用三英文单词组合命名包名（`angry.grant.doll`）与无障碍服务类（`genuine.fever.clerk.ioABoidawOanwDopaWND`）规避高熵乱码检测，内嵌 7 份 HTML/JS 资产，DEX 命中 `keyguard_pin_check` 与 `webview_js_interface`，使用泄露 AOSP 公钥签名。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hunt.io: ERMAC V3.0 Banking Trojan Source Code Leak Analysis (2025)](https://hunt.io/blog/ermac-v3-banking-trojan-source-code-leak)
  * [Zimperium: Mobile Fraud in 2026 — Malware Actively Targeting Mobile Banking Apps in LATAM (PixPirate) (2026)](https://zimperium.com/blog/mobile-fraud-in-2026-malware-is-actively-targeting-mobile-banking-apps-in-latam)
* **真实下载样本**：
  * **Ermac (`CrpyoCollector` / `com.heruhifosexowe.piwi`)**：MalwareBazaar 归档 [`https://bazaar.abuse.ch/sample/4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580/`](https://bazaar.abuse.ch/sample/4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580/) ｜ SHA-256：`4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580` ｜ 本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Ermac_4ccf02c87de6_4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ermac_4ccf02c87de6c0bf.apk`
  * **TeaBot-Anatsa (`VoiceMail` / `angry.grant.doll`)**：MalwareBazaar 归档 [`https://bazaar.abuse.ch/sample/b88e7421bc61f4ce20c0694418fc97c1e77cfd3f2053857f87cc47512a55c3d3/`](https://bazaar.abuse.ch/sample/b88e7421bc61f4ce20c0694418fc97c1e77cfd3f2053857f87cc47512a55c3d3/) ｜ SHA-256：`b88e7421bc61f4ce20c0694418fc97c1e77cfd3f2053857f87cc47512a55c3d3` ｜ 本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/TeaBot-Anatsa_b88e7421bc61_b88e7421bc61f4ce20c0694418fc97c1e77cfd3f2053857f87cc47512a55c3d3.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TeaBot-Anatsa_b88e7421bc61f4ce.apk`
  * **Cerberus (`ANDROID GUNCELLEME` / `com.cave.series`)**：MalwareBazaar 归档 [`https://bazaar.abuse.ch/sample/8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4/`](https://bazaar.abuse.ch/sample/8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4/) ｜ SHA-256：`8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4` ｜ 本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Cerberus_8beae1f6b21c_8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Cerberus_8beae1f6b21cec17.apk`
  * **PixPirate (`Revised Bonus Authenticator` / `com.dam.ninth`)**：MalwareBazaar 归档 [`https://bazaar.abuse.ch/sample/911fa473f75d48e28384023b4a008d6d0877ad0fa58f9ebf38da1b02a1481314/`](https://bazaar.abuse.ch/sample/911fa473f75d48e28384023b4a008d6d0877ad0fa58f9ebf38da1b02a1481314/) ｜ SHA-256：`911fa473f75d48e28384023b4a008d6d0877ad0fa58f9ebf38da1b02a1481314` ｜ 本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/PixPirate_911fa473f75d_911fa473f75d48e28384023b4a008d6d0877ad0fa58f9ebf38da1b02a1481314.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/PixPirate_911fa473f75d48e2.apk`
