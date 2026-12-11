# [事件] Asacub借钓鱼短信诱装并覆盖俄罗斯网银登录界面窃取账密

* **攻击类型**：移动银行木马与恶意权限诱导（Android 钓鱼短信诱骗侧载安装 → 强迫授予设备管理器/无障碍服务与默认短信应用权限 → 银行卡盗刷、短信 OTP 拦截及目标网银应用覆盖/阻断）
* **活跃时间与地区**：2015 年首次现身（前身为 `Trojan-SMS.AndroidOS.Smaps`，2015 年底第 4 版起定名 Asacub；2016 年活跃 5.X.X–8.X.X 版本并于 12 月改版 C&C 路径生成规则；2017 年春夏季大规模分发 9.X.X–1.X.X 版本并在当年移动银行木马攻击量排名中居首，超过 Svpeng 与 Faketoken；2018 年以 5.0.0 和 5.0.3 版本最为活跃，Kaspersky Threats 检出记录日期为 `2018-09-06`） · 重点针对俄罗斯及周边东欧/中亚国家 · 定量指标：98% 的感染（225,000 例）集中在俄罗斯（Kaspersky Threats 统计占比 Top 10 为：俄罗斯 98.57%、乌克兰 0.60%、土耳其 0.20%、白俄罗斯 0.10%、德国 0.10%、哈萨克斯坦 0.08%、格鲁吉亚 0.06%、吉尔吉斯斯坦 0.06%、亚美尼亚 0.05%、美国 0.05%，另波及波兰等国）。
* **涉事软件与样本**：
  * **伪装应用名称**：`Photo`、`Message`、`Avito Offer`、`MMS Message`（关联本地样本另见 `Svpeng` 桌面名 `Avito` / 无障碍名 `Play Google`、`Cerberus` 伪装名 `Android Güncelleme`）
  * **常见投放 APK 文件名**：`photo_[number]_img.apk`、`mms_[number]_img.apk`、`avito_[number].apk`、`mms.img_[number]_photo.apk`、`mms[number]_photo.image.apk`、`mms[number]_photo.img.apk`、`mms.img.photo_[number].apk`、`photo_[number]_obmen.img.apk`
  * **恶意家族**：`Trojan-Banker.AndroidOS.Asacub`（早期前身 `Trojan-SMS.AndroidOS.Smaps`）；关联本地样本家族：`Cerberus`、`Svpeng`
  * **钓鱼下载域名与 IP**：域名 `mmsprivate[.]site`、`photolike[.]fun`、`you-foto[.]site`、`mms4you[.]me`；下载 IP `185.174.173.31`、`185.234.218.59`、`188.166.156.110`、`195.22.126.160`、`195.22.126.80`、`195.22.126.81`、`195.22.126.82`、`195.22.126.83`
  * **C2 服务器 IP**：`155.133.82.181`、`155.133.82.240`、`155.133.82.244`、`185.234.218.59`、`195.22.126.160`、`195.22.126.163`、`195.22.126.80`、`195.22.126.81`、`5.45.73.24`、`5.45.74.130`
  * **高危权限**：未知来源应用安装权限、设备管理器（Device Administrator / `BIND_DEVICE_ADMIN`）、无障碍服务（`AccessibilityService` / `BIND_ACCESSIBILITY_SERVICE`）、默认短信应用权限（短信读取/接收/发送）、通话与通讯录读取等
  * **报告披露 SHA-256（Asacub，共 11 个）**：`158c7688877853ffedb572ccaa8aa9eff47fa379338151f486e46d8983ce1b67`、`3aedbe7057130cf359b9b57fa533c2b85bab9612c34697585497734530e7457d`、`f3ae6762df3f2c56b3fe598a9e3ff96ddf878c553be95bacbd192bd14debd637`、`df61a75b7cfa128d4912e5cb648cfc504a8e7b25f6c83ed19194905fef8624c8`、`c0cfd462ab21f6798e962515ac0c15a92036edd3e2e63639263bf2fd2a10c184`、`d791e0ce494104e2ae0092bb4adc398ce740fef28fa2280840ae7f61d4734514`、`38dcec47e2f4471b032a8872ca695044ddf0c61b9e8d37274147158f689d65b9`、`27cea60e23b0f62b4b131da29fdda916bc4539c34bb142fb6d3f8bb82380fe4c`、`31edacd064debdae892ab0bc788091c58a03808997e11b6c46a6a5de493ed25d`、`87ffec0fe0e7a83e6433694d7f24cfde2f70fc45800aa2acb8e816ceba428951`、`eabc604fe6b5943187c12b8635755c303c450f718cc0c8e561df22a27264f101`
  * **关联本地下载实样**：
    * `Cerberus`（包名 `com.share.seed`，显示名 `Android Güncelleme`）：SHA-256 `a78eb5e01531b42d8380be1d6a507f10610c95557716bb2173b331f80e7d2d81`（样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Cerberus_a78eb5e01531_a78eb5e01531b42d8380be1d6a507f10610c95557716bb2173b331f80e7d2d81.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Cerberus_a78eb5e01531b42d.apk`）
    * `Svpeng`（包名 `com.ketchapp.sky`，桌面名 `Avito`，无障碍服务名 `Play Google`）：SHA-256 `3427862a88b3feb9a64bbfff087e519bcd9eca87f04fb4f70f715b12080c71b5`（样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_3427862a88b3feb9.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：钓鱼短信群发与看图/分类信息诱饵引流

* **行为序列与强迫交互**：
  1. 攻击者向目标手机号大规模群发钓鱼短信（SMS Spam），以“查看照片或彩信（MMS）”为诱饵并附带一次性或短周期下载链接；在后继感染设备后，木马还可通过 C2 下发的指令码 `19`，自动读取受害者通讯录姓名并替换进诱骗文本模板，向通讯录联系人继续群发短信实现裂变传播。
  2. 受害者点击短信链接后跳转至高仿彩信或分类信息平台（如俄罗斯分类广告平台 Avito 主题）的下载落地页，页面展示相同的“查看照片/MMS”提示与 APK 下载按钮。
  3. 落地页下发伪装成 `Photo`、`Message`、`Avito Offer` 或 `MMS Message` 的恶意 APK（常见命名如 `photo_[number]_img.apk`、`mms_[number]_img.apk`、`avito_[number].apk` 等）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼短信包含链接并诱使受害者查看一张照片或彩信（"phishing SMS containing a link and an offer to view a photo or MMS" / "prompt the user to download photos"）；跳转落地页展示相近的看图诱导文案，并提供恶意 APK 下载按钮。

#### 阶段 2：诱导开启未知来源安装并侧载落地

* **行为序列与强迫交互**：
  1. 受害者点击落地页按钮下载恶意 APK 后，必须在 Android 设备设置中允许“安装来自未知来源的应用（unknown sources）”，随后手动确认完成木马侧载安装。
  2. 安装完成后，木马向攻击者 C2 服务器发送初始化 JSON 请求（经 RC4 加密与 Base64 编码），上报设备型号、Android 系统版本、移动运营商（`cell`）、国家代码、IMEI（可选）及木马版本号（如 `5.0.3`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 安装过程中木马生成的用户提示信息通常存在语法与拼写错误，并混用西里尔字母与拉丁字母（同形字混淆）。

#### 阶段 3：循环弹窗强迫授予设备管理器、无障碍服务与默认短信权限

* **行为序列与强迫交互**：
  1. 首次启动或安装阶段，Asacub 会根据版本向受害者弹出系统级权限申请窗口，要求授予**设备管理器权限（Device Administrator）**或**无障碍服务权限（AccessibilityService）**，并在获权后将自身设置为**默认短信应用（default SMS app）**，随后隐藏桌面图标从屏幕消失。
  2. 若受害者忽视或拒绝授权请求，木马每隔几秒便会重新弹出权限申请窗口，形成持续性拒权打扰循环直至用户妥协。
  3. 同源俄语/东欧移动银行木马本地实样实测显示出高度一致的强迫授权模式：
     * **Svpeng 实样（`3427862a88b3`，桌面伪装 `Avito`）**：弹出权限选择界面要求同时开启 `SMS`、`Contacts`、`Phone` 权限；若无障碍服务未开启，则解密运行期 AES 加密的俄语 Toast 提示并直接调用 `startActivityForResult` 跳入系统无障碍设置，用户返回未授权即再次强制跳转，其无障碍服务名倒序伪装为 `Play Google`。
     * **Cerberus 实样（`a78eb5e01531`，伪装 `Android Güncelleme`）**：在系统无障碍设置列表内冒用系统更新名称并辅以强制性引导文案，诱导用户开启无障碍后进一步配合悬浮窗覆盖与设备管理器防卸载。
* **真实诱骗原话 / 界面文案**：

> **【关联实样 `Svpeng` 权限请求页原话（实拍核验）】**
> * `"Choose what to allow Avito to access"`（选择允许 Avito 访问的内容）
> * `"SMS: send and view SMS messages"`（短信：发送和查看短信）
> * `"Contacts: access your contacts"`（通讯录：访问您的通讯录）
> * `"Phone: make and manage phone calls"`（电话：拨打和管理通话）
>
> **【关联实样 `Svpeng` 静态审计转述话术】**
> * 以 `Avito` 为桌面名、无障碍服务名倒序伪装为 `Play Google`，在无障碍未开启时弹出 AES 解密后的俄语 Toast（含“完全安全”“请勿断网”语义），催促用户完成设置。
>
> **【关联实样 `Cerberus` 无障碍界面原话（实拍核验）】**
> * `"Erişilebilirliği Başlat (Açmazsanız Çalışmaz)"`（开启无障碍服务（若不开启则无法运行））
> * `"Android Güncelleme"`（Android 更新）

![阶段 3 实景（本机实拍）：Svpeng 实样 3427862a88b3 假冒 Avito 请求 SMS、Contacts 与 Phone 权限界面](../../../../assets/samples/android/3427862a88b3_emu_step1.png)

![阶段 3 实景（本机实拍）：Cerberus 实样 a78eb5e01531 土耳其语无障碍诱导按钮“Erişilebilirliği Başlat (Açmazsanız Çalışmaz)”](../../../../assets/samples/android/a78eb5e01531_emu_step1.png)

![阶段 3 实景（本机实拍）：Cerberus 实样 a78eb5e01531 在系统无障碍列表中伪装为“Android Güncelleme”](../../../../assets/samples/android/a78eb5e01531_emu_step2.png)

#### 阶段 4：短信 OTP 静默劫持、资金自动划转与阻断官方网银查账

* **行为序列与强迫交互**：
  1. 成为默认短信应用后，Asacub 对收到的每条新短信按 `type: 2` 结构提取发件人号码（`n`）和 Base64 编码的短信正文（`t`）静默转发给 C2 服务器。
  2. 针对绑定至受害者手机号的俄罗斯大型银行卡业务，攻击者通过 C2 下发指令（如早期样本命令 `sent&&&` 向服务短号发送 `АВТОПЛАТЕЖ 1000 50`（自动支付）或 `BALANCE`（查询余额），以及 5.0.3 版本的指令码 `11` 发送指定内容短信至目标号码），直接借助短信指令将受害者绑定银行卡内的资金转账至指定银行卡或手机号账户。
  3. 当银行发回包含一次性验证码（OTP）和账户余额变动的确认短信时，Asacub 予以静默拦截，部分版本还可自动解析短信内的确认码并回发至目标号码以完成盗刷确认。
  4. 为防止受害者事后察觉异常或冻结账户，Asacub 接收指令码 `40` 后会强制关闭设备上的指定杀毒软件与官方移动银行客户端，使受害者无法打开网银客户端查询余额或修改安全设置。
  5. 同类在野银行木马（如本地 `Cerberus` 实样 `a78eb5e01531`）还进一步通过 `ACTION_MANAGE_OVERLAY_PERMISSION`、`webview_js_interface`、`keyguard_pin_check` 及 `screen_brightness_zero` 在后台调黑屏幕并弹出高仿网银登录/锁屏 PIN 覆盖层窃取账户密码。
* **真实诱骗原话 / 界面文案**：Kaspersky 原文未披露 Asacub 覆盖层本身的具体弹窗原话（仅明确其与高仿俄语网银注入及禁用官方网银/杀软应用机制）；关联银行指令参数出现俄语银行短信指令 `"АВТОПЛАТЕЖ 1000 50"`（自动充值/自动扣款 1000 50）及 `"BALANCE"`（余额查询）。

---

### 真实样本静态逆向与代码对抗特征

1. **Asacub C2 通信协议与指令集（Kaspersky Securelist 逆向实证）**：
   * **通信与加密**：通过 HTTP POST 请求发送至 `/<随机或半随机路径>/index.php`（2016 年后响应采用 gzip 压缩，C2 顶级域名集中为 `.com`）；请求与响应载荷均使用 **RC4 算法加密 + Base64 编码**，加密密钥与 C2 地址硬编码于木马内部。
   * **设备初始化上报（`type: 1`）**：
     ```json
     {
       "type": 1,
       "data": {
         "model": "string",
         "ver": "5.0.3",
         "android": "string",
         "cell": "string",
         "x": 0,
         "country": 0,
         "imei": 0
       },
       "id": "hex"
     }
     ```
   * **C2 指令下发格式与 `5.0.3` 关键指令码**：服务器返回 `{"command": int, "params": {..., "timestamp": int, "x": int}, "waitrun": int}`（延迟毫秒数）：
     * 指令 `2`：上传设备通讯录联系人列表至 C2
     * 指令 `7`（参数 `to`）：拨打指定电话号码
     * 指令 `11`（参数 `to`, `body`）：向指定号码发送指定内容短信（用于触发银行短信转账）
     * 指令 `19`（参数 `text`, `n`）：将通讯录联系人姓名填入模板 `text` 并群发短信扩展传播
     * 指令 `40`（参数 `text`）：强制关闭指定包名的杀毒软件与移动银行应用
   * **拦截短信实时转发格式（`type: 2`）**：`{"type": 2, "data": {"n": "sender", "t": "base64_sms_body"}, "id": "hex"}`；指令执行回执采用 `type: 3`。
2. **Asacub 混淆与静态对抗特征**：
   * 使用字符串拼接、类/方法重命名、原生 C/C++ `.so` 动态库实现核心逻辑（规避仅分析 Dalvik 字节码的静态扫描工具），部分版本对内置字符串采用与 C2 通信同款的加密算法（不同密钥）加密；界面字符串混用西里尔与拉丁同形字。
3. **关联本地在野样本静态逆向特征**：
   * **`Cerberus` 实样（`a78eb5e01531`，1 个未加壳 DEX，3,700,740 字节）**：包名 `com.share.seed`，显示名 `Android Güncelleme`，TargetSDK 30，签名证书使用泄露的 AOSP 测试密钥（`android@android.com`, `Android`, Mountain View, US）；`AndroidManifest.xml` 声明 35 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES` 等），无障碍组件内部使用随机化类名 `com.lizard.ketchup.xvrcwxapn.ctld`，DEX 明文包含 `DexClassLoader`、`keyguard_pin_check`、`screen_brightness_zero` 与 `webview_js_interface`。
   * **`Svpeng` 实样（`3427862a88b3`，1 个未加壳 DEX，535,448 字节）**：包名冒用游戏厂商 `com.ketchapp.sky`（代码内另混杂 `com.edujoy.Word_Search`、`com.hotheadgames.google.free.valor`、`com.IntellectPA.unstcek` 包前缀），桌面名 `Avito`，无障碍服务标签倒序伪装为 `Play Google`，类名/方法名随机化（如 `ft1oqa6yj5e`、`qufopikswv`、`nb58j73fo6q`），DEX 声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`，并将诱导俄语 Toast 文本以 AES 加密存储，运行期解密后配合 `startActivityForResult` 循环拉起无障碍设置。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The rise of mobile banker Asacub - Kaspersky Securelist](https://securelist.com/the-rise-of-mobile-banker-asacub/87591)
  * [Trojan-Banker.AndroidOS.Asacub - Kaspersky Threats](https://threats.kaspersky.com/en/threat/Trojan-Banker.AndroidOS.Asacub)
* **真实下载样本**：
  * Cerberus（SHA-256：`a78eb5e01531b42d8380be1d6a507f10610c95557716bb2173b331f80e7d2d81`，来源池：`MalwareBazaar_Live_2026`） — 本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Cerberus_a78eb5e01531_a78eb5e01531b42d8380be1d6a507f10610c95557716bb2173b331f80e7d2d81.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Cerberus_a78eb5e01531b42d.apk`
  * Svpeng（SHA-256：`3427862a88b3feb9a64bbfff087e519bcd9eca87f04fb4f70f715b12080c71b5`） — 本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_3427862a88b3feb9.apk`
