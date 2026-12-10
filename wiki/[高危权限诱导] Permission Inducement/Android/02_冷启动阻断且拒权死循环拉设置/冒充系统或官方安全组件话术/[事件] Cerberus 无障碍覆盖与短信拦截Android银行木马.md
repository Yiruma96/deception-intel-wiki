# [事件] Cerberus 无障碍覆盖与短信拦截 Android 银行木马

* **攻击类型**：Android 银行木马与高危权限诱导（伪装工具/更新应用侧载 + WebView 仿系统引导诱导开启无障碍服务 + 设备管理器防卸载 + 动态覆盖层钓鱼与短信拦截）
* **活跃时间与地区**：2019 年 6 月在地下论坛以 MaaS（恶意软件即服务）形式开始出租（作者声称此前已私有运营两年），2019 年 8 月由 ThreatFabric 公开披露；此后源码流出衍生出多代变种，本地在野样本持续活跃至 2023–2025 年 · 目标覆盖法国（7 款银行 App）、美国（7 款银行 App）、日本（1 款银行 App）、土耳其及全球多国用户（初代活跃目标清单共 30 款特定应用）
* **涉事软件与样本**：
  * **恶意家族**：`Cerberus`（MaaS Android 银行木马）
  * **2019 年初代披露样本（均伪装 `Flash Player`）**：
    * `com.uxlgtsvfdc.zipvwntdy`（SHA-256：`728a6ea44aab94a2d0ebbccbf0c1b4a93fbd9efa8813c19a88d368d6a46b4f4f`）
    * `com.ognbsfhszj.hqpquokjdp`（SHA-256：`fe28aba6a942b6713d7142117afdf70f5e731c56eff8956ecdb40cdc28c7c329`）
    * `com.mwmnfwt.arhkrgajn`（SHA-256：`ffa5ac3460998e7b9856fc136ebcd112196c3abf24816ccab1fbae11eae4954c`）
    * `com.wogdjywtwq.oiofvpzpxyo`（SHA-256：`6ac7e7ed83b4b57cc4d28f14308d69d062d29a544bbde0856d5697b0fc50cde4`）
    * `com.hvdnaiujzwo.fovzeukzywfr`（SHA-256：`cfd77ddc5c1ebb8498c899a68ea75d2616c1c92a0e618113d7c9e5fcc650094b`）
    * `com.gzhlubw.pmevdiexmn`（SHA-256：`3f2ed928789c200e21fd0c2095619a346f75d84f76f1e54a8b3153385850ea63`）
  * **重点目标清单（30 款应用）**：含 `Chase Mobile`（`com.chase.sig.android`）、`Bank of America`（`com.infonow.bofa`）、`Wells Fargo Mobile`（`com.wf.wellsfargomobile`）、`Capital One® Mobile`（`com.konylabs.capitalone`）、`USAA Mobile`、`U.S. Bank`、`Fifth Third`、`Boursorama Banque`、`BNP Paribas`、`Société Générale`、`Crédit Agricole`、`Banque Populaire`、`Caisse d'Epargne`、`ING`、`楽天銀行`（`jp.co.rakuten_bank.rakutenbank`），以及 `Play Market`、`Gmail`、`Outlook`、`Yahoo Mail`、`WhatsApp`、`Telegram`、`WeChat`、`Instagram`、`Snapchat`、`Twitter`、`Uber`、`Viber`、`imo` 等 15 款非银行应用
  * **关联本地实测恶意样本（4 份均已落盘）**：
    1. `Android Telegram.apk`（包名 `GOOD.BYE.GOOGLE`，显示名 `Android Telegram`，AOSP 测试密钥，SHA-256：`c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c`，归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Cerberus_c19cf001efb8_c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c.zip`）
    2. `base.apk`（伪装 `Youtube Vanced`，包名 `com.timber.funny`，SHA-256：`28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b`，归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Cerberus_28cf23f76582_28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b.zip`）
    3. `Cerberus__a8ecd43776.apk`（包名 `com.safe.census`，桌面显示名为 15 个连续空格，无障碍服务名 `'Lütfen izin Veriniz'`，SHA-256：`a8ecd437766e7960bf5002c553dc047f50db750818bee1a3f0ffdff1633f0d1b`，归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_a8ecd437766e7960.apk`）
    4. `Android-Update.apk`（包名 `com.cable.liar`，显示名 `Android Güncelleme`，AOSP 测试密钥，SHA-256：`047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb`，归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Cerberus_047e3ecdb04d_047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（伪装工具 / 第三方客户端 / 系统更新分发）

* **行为序列与强迫交互**：
  1. 在 2019 年初代传播中，Cerberus 伪装成 `Flash Player` 等常用组件或系统更新工具，通过地下租赁客户搭建的钓鱼页或短信渠道诱导用户下载侧载。
  2. 在后续源码流出衍生的本地实样中，攻击者紧贴用户刚需或高频沟通工具进行伪装：包括仿冒去广告第三方客户端 `Youtube Vanced`（因正版长期依赖非商店侧载，天然降低用户对未知来源告警的戒心）、仿冒 `Android Telegram`、冒充人口普查工具 `com.safe.census`（桌面图标名称由 15 个连续空格隐藏）以及土耳其语系统更新 `Android Güncelleme`。
* **真实诱骗原话 / 界面文案**：
  * 伪装应用名称：`"Flash Player"`、`Youtube Vanced`、`"Android Telegram"`、`"Android Güncelleme"`（土耳其语「Android 更新」）、以及由 15 个连续空格组成的隐身桌面标签。

#### 阶段 2：诱导安装与端内环境/权限初始化

* **行为序列与强迫交互**：
  1. 恶意 APK 在设备首次启动后，立即从应用抽屉中隐藏自身图标（或配合 `NoDisplay` / `excludeFromRecents` 隐匿 Activity 实现桌面无痕），并通过设备加速度计传感器实现简易计步器反沙箱校验——只有当真实用户持有手机移动、计步次数超过阈值 `constants.limit` 时才激活核心恶意逻辑。
  2. 在 `Android Telegram`（`c19cf001`）等重打包实样中，应用首先拉起系统权限勾选页，要求用户一次性允许访问相机、文件与媒体、通话记录、联系人、麦克风、短信、电话与位置等多项高敏权限。
* **真实诱骗原话 / 界面文案**：

> **【本地实样 `c19cf001` 运行期权限请求页原话】**
> * 界面标题：`"Choose what to allow Android Telegram to access"`（选择允许 Android Telegram 访问的内容）
> * 权限条目：`"Camera"`、`"Files and media"`、`"Call logs"`、`"Contacts"`、`"Microphone"`、`"SMS"`、`"Phone"`、`"Location"`，底部按钮 `"Cancel"` / `"Continue"`（取消 / 继续）

![阶段 2 实景（本机实拍 · 本地实样 c19cf001efb8）：伪装 Android Telegram 的 Cerberus 样本在启动阶段请求相机、通话记录、联系人、短信、电话、位置等全量权限](../../../../assets/samples/android/c19cf001efb8_emu_step1.png)

#### 阶段 3：循环强迫开启无障碍服务与自动提权驻留

* **行为序列与强迫交互**：
  1. 激活后，Cerberus 立即弹出全屏或高仿系统样式的 WebView 引导页，强迫用户前往系统设置开启无障碍服务（Accessibility Service）。
  2. 在本地实测样本中，攻击者使用多语言命令式诱导话术或高仿无障碍列表：
     * `com.safe.census`（`a8ecd437`）利用 WebView 引导跳转到系统无障碍列表，并在列表名称中直接写入土耳其语祈使句 `'Lütfen izin Veriniz'`（请授予权限），底部附带大号指引按钮 `Enable 'Lütfen izin Veriniz'`，同时刻意不提供任何功能描述（`description` 留空）。
     * `com.cable.liar`（`047e3ecd`）先在 WebView 中呈现高仿土耳其语系统无障碍界面 `"Erişilebilirlik Hizmeti"`，将条目命名为 `"Erişilebilirliği Başlat (Açmazsanız Çalışmaz)"`（启动无障碍——不开启则无法运行）并用箭头动画反复指引点击；随后跳转真机系统无障碍设置页显示 `"Android Güncelleme"` 并触发 `"Allow Android Güncelleme to have full control of your device?"` 授权框；一旦用户点击 `Deny` 拒权退回桌面，木马立即在后台重新拉起引导页，并循环弹出 `"Let app always run in background?"` 电池优化白名单弹窗（`RELAUNCHED_LURE_DIALOG`），形成拒权死循环。
  3. 用户一旦在系统框中允许开启无障碍服务，Cerberus 立即滥用无障碍自动点击能力，在无需用户进一步交互的情况下自授发送短信、拨打电话等危险权限，并自动关闭 Google Play Protect 防护且阻止用户进入设置卸载木马。
* **真实诱骗原话 / 界面文案**：

> **【本地实样 `a8ecd437` 无障碍服务命名与底部引导按钮原话】**
> * 无障碍列表条目名：`"Lütfen izin Veriniz"`（土耳其语：请授予权限）
> * 底部引导按钮：`"Enable 'Lütfen izin Veriniz'"`（启用 'Lütfen izin Veriniz'）
>
> **【本地实样 `047e3ecd` 仿系统 WebView 引导页与后台保活弹窗原话】**
> * 仿系统设置页标题：`"Erişilebilirlik Hizmeti"` / `"İndirilen Hizmetler"`（无障碍服务 / 已下载的服务）
> * 强迫诱导条目：`"Erişilebilirliği Başlat (Açmazsanız Çalışmaz)"`（启动无障碍（不开启则无法运行））
> * 系统终态确认框：`"Allow Android Güncelleme to have full control of your device?"`（允许 Android 更新完全控制您的设备吗？）
> * 拒权回弹后台保活框：`"Let app always run in background? Allowing Android Güncelleme to always run in the background may reduce battery life."`（允许应用始终在后台运行？允许 Android 更新始终在后台运行可能会缩短电池续航。）

![阶段 3 实景（本机实拍 · 本地实样 a8ecd437766e）：Cerberus 样本通过 WebView 引导跳转至无障碍列表页，条目名称直接写作土耳其语命令式文案 Lütfen izin Veriniz（请授予权限）](../../../../assets/samples/android/a8ecd437766e_utg_storyboard.png)

![阶段 3 实景（本机实拍 · 本地实样 047e3ecdb04d）：高仿土耳其语系统无障碍引导页，以 Erişilebilirliği Başlat (Açmazsanız Çalışmaz) 配合居中箭头诱导点击](../../../../assets/samples/android/047e3ecdb04d_raw_frame.png)

![阶段 3 实景（本机实拍 · 本地实样 047e3ecdb04d 完整 UTG 流转）：从高仿 WebView 引导页到系统“完全控制设备”授权框，以及用户点击 Deny 拒权后触发回弹弹窗的完整死循环过程](../../../../assets/samples/android/047e3ecdb04d_utg_storyboard.png)

#### 阶段 4：前景监听、钓鱼覆盖窃密与 C2 远控收割

* **行为序列与强迫交互**：
  1. 获得权限并注册至僵尸网络后，Cerberus 利用无障碍服务实时监听 `AccessibilityEvent.getPackageName()`，捕获用户当前打开的前台应用包名。
  2. 当目标包名命中 C2 下发的银行、支付或社交邮箱清单（如 15 款银行 App 及 Gmail、WhatsApp、Telegram、Play Market 等，或特定信用卡/邮箱分组 `CC_apps` / `MAIL_apps`）时，木马立即启动 `InjectActivity` 在正版 App 上方弹出高度仿真的 WebView 钓鱼覆盖层（分为账号密码凭据窃取页与信用卡信息窃取页两类），诱骗受害者输入登录密码或银行卡资料。
  3. 同时，木马通过键盘记录（Keylogging）、短信读取与转发（`getSMS` / `sendSms`）、通讯录窃取（`getContacts`）、呼叫转移（`forwardCall`）以及执行 USSD 指令（`startUssd`）截获银行短信验证码与资金确认通知；攻击者还可通过 C2 远程下发 `push`（伪造通知诱开指定应用）、`startApp`、`deleteApplication`、`openUrl` 等指令实施锁屏、远程转账或删除安全软件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体银行覆盖页文字，但 ThreatFabric 报告证实其包含两类钓鱼覆盖界面（银行/邮箱登录凭据窃取页面与信用卡卡号/有效期/CVV 信息窃取页面）。

---


![阶段 2 实景（本机实拍 · 本地实样 4defa1f795d6）：AccessActivity 弹出仅含 OK 按钮的英文分步引导对话框并拦截返回与菜单键](../../../../assets/samples/android/4defa1f795d6_raw_frame.png)

![阶段 2 实景（本机实拍 · 同序列系统机制参照）：假冒 Play Store 核心组件更新的四步无障碍开启教学页，诱导点击 GO TO SETTINGS](../../../../assets/samples/android/fb61404d33ac_emu_step1.png)

![阶段 3 实景（本机实拍 · 本地实样 4defa1f795d6 完整 UTG 流转）：从 AccessActivity 引导弹窗到系统无障碍列表、Test Service 零描述详情页及完全控制设备授权弹窗全过程](../../../../assets/samples/android/4defa1f795d6_utg_storyboard.png)

![阶段 3 实景（本机实拍 · 同序列系统机制参照）：系统无障碍列表页顶部叠加 Update / Attention required 引导横幅与后台保活授权框](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

### 真实样本静态逆向与代码对抗特征

* **反沙箱传感器计步器门控（ThreatFabric 逆向代码片段）**：
  * 注册加速度传感器监听器（`sensorService.registerListener(this, this.accelerometer, 3)`），计算三轴加速度变化量 `Math.abs(Gx + Gy + Gz - curGx - curGy - curGz) / interval * 10000f > 600f` 累加步数，仅当步数达到 `constants.limit` 时才放行后续恶意行为，以此绕过静止的自动化分析沙箱。
  ```java
  if(localSensor.getType() == 1) {
      float[] values = sensorEvent.values;
      float Gx = values[0];
      float Gy = values[1];
      float Gz = values[2];
      long timestamp = System.curTimeMillis();
      if(timestamp - this.previousTimestamp > 100L) {
          long interval = timestamp - this.previousTimestamp;
          this.previousTimestamp = timestamp;
          if(Math.abs(Gx + Gy + Gz - this.curGx - this.curGy - this.curGz)
              / (((float)interval)) * 10000f > 600f) {
              this.increaseStepCount();
          }
          this.curGx = Gx;
          this.curGy = Gy;
          this.curGz = Gz;
      }
  }
  if(Integer.parseInt(
      this.utils.readConfigString(arg7, this.constants.step)) < this.constants.limit) {
      goto skip;
  }
  ```
* **无障碍前台包名监听与覆盖层注入逻辑（ThreatFabric 逆向代码片段）**：
  * 读取 `accesibilityEvent.getPackageName().toString()` 匹配 `CC_apps`（`grabbCC`）或 `MAIL_apps`（`grabMails`），若本地已缓存对应注入 HTML 配置（长度 `> 10`），则封装 `JSONObject` 调用模块拉起 `InjectActivity` 实施界面覆盖。
  ```java
  this.foregroundAppPackage = accesibilityEvent.getPackageName().toString();
  String target = this.strings.empty;
  if(this.strings.CC_apps.contains(this.foregroundAppPackage)) {
      target = this.strings.grabbCC;
  }
  else if(this.strings.MAIL_apps.contains(this.foregroundAppPackage)) {
      target = this.strings.grabMails;
  }
  Utils utils = this.utils;
  String v1_10 = target.isEmpty() ? this.foregroundAppPackage : target;
  if(utils.readConfigString(this, v1_10).length() > 10) {
      JSONObject config = new JSONObject();
      config.put(this.strings.params, this.strings.startViewInject);
      config.put(this.strings.packageAppStart, this.foregroundAppPackage);
      config.put(this.strings.nameInject, target);
      config.put(this.strings.packageProject, this.getPackageName());
      config.put(this.strings.packageView, InjectActivity.class.getCanonicalName());
      this.utils.callModule(this, config.toString());
  }
  ```
* **本地在野变种静态对抗演化特征（4 份落盘实样实测）**：
  1. **`GOOD.BYE.GOOGLE` 重打包样本（`c19cf001`）**：`targetSdk=22`，单 `classes.dex`（164,616 字节，未加壳），Manifest 声明 35 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`）；ARSC 表残留手机端逆向工具 MT 管理器重复键 `MT_Bin_dup_0x7f0c0020` 及跨代换皮名 `Android Telegram` / `Android Covid`；无障碍组件 `com.android.tester.C1` 省去静态 `meta-data` XML 改在运行期动态配置，使用泄露 AOSP 测试密钥（`android@android.com`）重签。
  2. **仿 `Youtube Vanced` 样本（`28cf23f7`）**：`com.timber.funny`，`targetSdk=29`，单 `classes.dex`（1,174,660 字节，未加壳），Manifest 声明 35 项权限，同时申报 `AccessibilityService`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`，借高频侧载应用掩盖功能与权限的极端背离。
  3. **15 空格隐身标签样本（`a8ecd437`）**：`com.safe.census`，单 `classes.dex`（1,474,732 字节），Manifest 声明 35 项权限并内嵌 4 份 HTML/JS 资产；桌面 `android:label` 为 15 个连续空格，另有 4 个 Activity（`fyygvslonj`、`dpugiw`、`lvawixefqmeze`、`hkmetfanmljay`）采用空标签及 `NoDisplay` / `excludeFromRecents` 属性隐藏入口，类名全量随机化，无障碍配置为 `iwxj.xml`。
  4. **土耳其语更新与大厂资产灌水样本（`047e3ecd`）**：`com.cable.liar`（`Android Güncelleme`，`targetSdk=30`），单 `classes.dex`（2,011,944 字节），AOSP 测试密钥签名；向 `assets/` 批量混入 65 份拷贝自修图应用 PicsArt 的 Lottie/JSON 与广告脚本（如 `lottie_scavenger_gift_screen.json`、`notification_permission_card_animation.json`、`subscription_free_vs_paid_defaults.json` 含 `picsart.com/privacy-policy`，以及 `vpaid_html_template.html`、`aatkit.com`）以稀释静态检测特征；无障碍配置 `res/xml/uuujc.xml`（服务类 `com.ujirteg.qlowvkvdwx.bxqppotueb.kuofsogpbnjo`）将 `accessibilityEventTypes` 从全量 `0xFFFFFFFF` 精准收敛为 `0x00000820`（仅监听 `TYPE_WINDOW_STATE_CHANGED | TYPE_WINDOW_CONTENT_CHANGED`），配合 `res/xml/lno.xml`（`ecoiaazxjradrd`）的 `<force-lock/>` 与 `<wipe-data/>` 设备管理策略。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cerberus: A New Banking Trojan From the Underworld - ThreatFabric](https://www.threatfabric.com/blogs/cerberus-a-new-banking-trojan-from-the-underworld)
* **真实下载样本**：
  * **样本 1（`Android Telegram` / `GOOD.BYE.GOOGLE`）**：[MalwareBazaar SHA-256 `c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c`](https://bazaar.abuse.ch/sample/c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c/) ｜ 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Cerberus_c19cf001efb8_c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c.zip` 及 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_c19cf001efb893cf.apk`
  * **样本 2（仿 `Youtube Vanced`）**：[MalwareBazaar SHA-256 `28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b`](https://bazaar.abuse.ch/sample/28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b/) ｜ 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Cerberus_28cf23f76582_28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b.zip` 及 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_28cf23f76582b137.apk`
  * **样本 3（`com.safe.census` / 15 空格隐身标签）**：SHA-256 `a8ecd437766e7960bf5002c553dc047f50db750818bee1a3f0ffdff1633f0d1b` ｜ 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_a8ecd437766e7960.apk`
  * **样本 4（`com.cable.liar` / `Android Güncelleme`）**：[MalwareBazaar SHA-256 `047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb`](https://bazaar.abuse.ch/sample/047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb/) ｜ 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Cerberus_047e3ecdb04d_047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.zip` 及 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_047e3ecdb04d695b.apk`
* **样本 1（`Google Play` / `Google Update` HTML 仿冒样本）**：SHA-256 `4254670ea5f353263570792a8ff4a1e6ea35999c2454fa1ec040786d7be33b69` ｜ 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_4254670ea5f35326.apk`
* **样本 2（`com.framull.test` 吞键阻断样本）**：SHA-256 `4defa1f795d69d38168bffecbc19f571c61a095862713fd91cb646f344ef53c0` ｜ 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_4defa1f795d69d38.apk`
* **样本 3（`Chrome` / `qAERL.json` 伪装样本）**：SHA-256 `454ffcf9ef438d5d3eee894d0b2f21326935857da76d5720a8dc0eeda8280f59` ｜ 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_454ffcf9ef438d5d.apk`
