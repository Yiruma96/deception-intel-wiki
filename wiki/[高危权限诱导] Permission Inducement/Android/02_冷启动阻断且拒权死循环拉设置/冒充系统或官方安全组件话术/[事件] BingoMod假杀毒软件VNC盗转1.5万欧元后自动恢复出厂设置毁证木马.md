# [事件] BingoMod假杀毒软件VNC盗转1.5万欧元后自动恢复出厂设置毁证木马

* **攻击类型**：高危权限诱导（短信钓鱼侧载 + 单按钮本地 HTML 阻断逼授无障碍与设备管理器 + 实时 VNC 设备接管盗转 + 盗刷后恢复出厂设置毁证）
* **活跃时间与地区**：2024 年 5 月末首次发现，2024 年 7 月持续活跃 · 意大利零售银行用户（程序内置英语、罗马尼亚语与意大利语三语切换；单笔欺诈 Instant/SEPA 转账高达 15,000 欧元；代码注释与 VirusTotal 上传 IP 指向罗马尼亚）
* **涉事软件与样本**：
  * **恶意家族**：`BingoMod`（早期核心组件曾命名 `ChrUpdate`）
  * **伪装应用与包名（Cleafy IoC 披露）**：
    * v1：`APP Protection` / `Antivirus Cleanup` / `Chrome Update`（`com.djokovic.chromeupdate`，MD5 `8b173081ea73ee0ed223d5703bb5fcd1`、`bb8a2e045fdc2017b2171ff57286b05c`、`3f6dfc31e152d39d52388ec7673f64d5` 等）、`InfoWeb`（`com.coffeestainstudios.goatsimulator`，MD5 `7574c1cc849108f911652571a73e2447`）、`SicurezzaWeb` / `WebSecurity`（`com.ccandroid.suite`，MD5 `03b486cc13618d806a79d794ba138b43`、`e9a58a77a042986ea5fdfdc6b2a396c0`）、`WebsInfo`（`com.bimiboo.coloring`、`com.halfbrick.joyride`）
    * v1.1–v1.9.4：`WebInfo`（`com.tocaboca.tocahairsalon4`）、`APKAPPSCUDO`（`com.danza.perfectarcher`、`com.kanko.negruzzi`），以及 `com.vonation.hitenhit`、`com.pescado.hitenhit`、`com.primo.eternalache`、`com.bleuinc.xperinz`、`com.pelosi.polskaball`、`com.deco.canta`
  * **C2 基础设施**：`101.99.92.10`、`103.155.92.11`（命令传输使用 Socket 通道，截屏流回传使用独立 HTTP 通道）
  * **本地归档实样（SHA-256）**：`p50f9cd20.pe806e63b.pe1a3069b`（桌面名 `Sicurezza Dispositivo`）— SHA-256 `1faeeec49012ef73fbe7fabcb325b0b849f64a967c9d0d777c80da9870a34b70`（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BingoMod_1faeeec49012ef73.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：短信钓鱼（Smishing）投递与假杀毒/浏览器更新侧载

* **行为序列与强迫交互**：
  1. 攻击者通过短信钓鱼（Smishing）向目标发送下载链接，诱导受害者绕过官方应用商店侧载安装 APK。
  2. 所有在野变体均伪装为合法的设备安全防护或浏览器更新工具（如 `APP Protection`、`Antivirus Cleanup`、`Chrome Update`、`SicurezzaWeb`、`WebSecurity`、`Sicurezza Dispositivo` 等），并刻意采用知名手游或工具类的伪装包名以混淆视听。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Cleafy 报告）】**
> * 恶意应用以「需要保护设备安全的合法杀毒/安全工具或浏览器更新」为名通过短信钓鱼诱导侧载，安装后又以「应用正常运行所必需」为借口要求启用无障碍服务。

#### 阶段 2：冷启动零业务单按钮阻断页逼授权限与拒权死锁

* **行为序列与强迫交互**：
  1. **零业务单按钮阻断**：本地实样 `Sicurezza Dispositivo`（`1faeeec49012ef73`）冷启动后不提供任何安全扫描界面，直接在 WebView（`p50f9cd20.pe806e63b.pe1a3069b.peb3e8c60`）加载本地 `assets/index1.html`，展示盾牌勾选图标与意大利语强制提示。
  2. **剥夺拒绝入口**：页面底部仅提供唯一橙框按钮 `Prosegui`（继续），没有任何“拒绝 / 暂不开启 / 跳过”控件。
  3. **3 步直跳与拒权死锁**：真机动态 UTG 实测表明，点击 `Prosegui` 后 3 步即直达系统 `AccessibilitySettingsActivity` 无障碍列表；若用户在系统全控警告弹窗点击 `Deny` 并按 Back 键返回，2 秒及 10.5 秒后仍被死锁回同一 `Prosegui` 诱导页（`TRAPPED_ON_LURE_SCREEN`），无法退出至任何正常功能页。
* **真实诱骗原话 / 界面文案**：

> **【本地 HTML 强阻断页逐字原话（实样 `Sicurezza Dispositivo` / `1faeeec4`）】**
> * `"Per abilitare correttamente l'app è necessario consentire tutti i permessi. Clicca sul pulsante \"Prosegui\" in basso per continuare."`（直译：为了正确启用本应用，必须允许全部权限。请点击下方的“继续（Prosegui）”按钮以继续。）
> * 顶部泄露调试标识符：`AnroidRAA`（疑似 `AndroidRAT` 拼写失误）

![阶段 2 实景（本机实拍）：实样 Sicurezza Dispositivo（1faeeec49012）冷启动实拍单帧——奶油底盾牌图标与意大利语“必须允许全部权限”强迫文案，底部仅保留唯一按钮 Prosegui。](../../../../assets/samples/android/1faeeec49012_raw_frame.png)

#### 阶段 3：无障碍手势自授权、载荷自解压与加载遮罩锁屏

* **行为序列与强迫交互**：
  1. **自解压与锁屏遮罩**：一旦受害者开启无障碍服务（及设备管理器权限），APK 立即开始自解压执行核心恶意载荷，并在前台叠加加载页（`assets/loadingscreen.html` / `indexloading.html`）锁定或遮挡用户操作界面，同时收集设备信息并建立 C2 通信通道。
  2. **无障碍代点授权录屏与剩余权限**：木马利用无障碍 `dispatchGesture` 模拟点击，自动替用户同意系统弹出的 `MediaProjection` 屏幕录制授权请求及其他高危权限，随后调用 `performGlobalAction` 关闭系统设置界面掩人耳目。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（本机实拍）：实样 Sicurezza Dispositivo（1faeeec49012）真机 UTG 9 帧全链路实拍——展示冷启动单按钮诱导页（含 AnroidRAA 泄露字样）、3 步跳至系统无障碍列表、服务详情页及系统全控弹窗，并在 Deny 拒权后弹回死锁在同一诱导页。](../../../../assets/samples/android/1faeeec49012_utg_storyboard.png)

#### 阶段 4：实时 VNC 控屏、凭据/TAN 窃取与人工操作员大额盗转

* **行为序列与强迫交互**：
  1. **后台静态采集**：通过无障碍服务实施击键记录（窃取登录凭据与账户余额），并拦截金融机构的 SMS 交易认证码（TAN）。
  2. **双通道实时 VNC 控屏**：通过 `MediaProjection` 定时截取设备屏幕并以 HTTP 通道传回攻击端模拟直播流，同时经 Socket 通道下发无障碍操作指令（`<LAUNCH>`、`<MOVEAT>`、`<CLICKAT>`、`<SETTEXT>`），使远程操作员得以如同本人持机般实时操作受害者手机。
  3. **操作员手动覆盖层与短信扩散**：BingoMod 不按预设包名自动弹覆盖层，而是由攻击者远程下发 `<OV>` 指令手动触发钓鱼覆盖层，并可调用 `<FAKESMS>` / `<NOTIFY>` 伪造通知或向通讯录群发钓鱼短信扩散。
  4. **端侧欺诈转账（ODF / ATO）**：操作员在受害者本机合法网银会话内直接录入并授权 Instant/SEPA 即时转账，规避银行侧基于异地设备或行为异常的检测模型，单笔盗转金额高达 15,000 欧元。
* **真实诱骗原话 / 界面文案**：原文未披露覆盖层与钓鱼短信的逐字原话。

#### 阶段 5：防卸载锁定与盗刷后设备擦除及恢复出厂设置毁证

* **行为序列与强迫交互**：
  1. **抗清除与屏蔽安全应用**：木马通过阻止修改系统设置（特别是针对自身的权限与管理设置）、使用 `<BLOCKAPP>` 阻断指定安全软件运行以及 `<UNINSTALL>` 卸载安全软件来维持驻留。
  2. **擦除存储与完整恢复出厂设置毁证**：欺诈转账成功后，攻击者下发 `<WIPE>` 指令利用设备管理器权限擦除设备外部存储数据；随后通过 VNC 远程控制能力直接进入系统设置界面执行完整恢复出厂设置，彻底抹除取证痕迹以阻碍事后溯源调查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **混杂混淆与明文资产共存**：早期样本变量清晰；后续版本引入控制流平坦化（code-flattening）与字符串运行时解密（如实样 `1faeeec4` 中 `pabd43f57$pcfbb0ac7$p7c2dd2fd.a(long)` 隐藏 `WebView.loadUrl` 与 `Intent action`），使 VirusTotal 检出率明显下降。但实样内嵌的 `assets/index1.html`、`assets/indexloading.html`、`assets/loadingscreen.html` 为明文 HTML。
* **真机实测 Manifest 与能力特征（`1faeeec49012`）**：未加壳单 DEX（10,925,120 字节），AndroidManifest 声明 25 项权限，明文包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`；无障碍服务同时开启 `retrieveWindow` 与 `performGestures`，并具备受限设置（`restricted_settings`）与防卸载（`anti_removal`）处理逻辑。
* **三语分支与发育期指纹**：Cleafy 逆向发现代码包含英语、罗马尼亚语（混杂英文单词）与带拼写错误的意大利语三语切换分支，且 v1.4.3b 仍残留 v1.0 旧包名日志及罗马尼亚语注释；`PingUtil` 类在演化版本中引入了异步回调发送 C2 保活信号。
* **远控指令集清单（Cleafy Appendix 2，约 40 项）**：涵盖权限与设备接管（`<GETADMIN>`、`<GRANT>`、`<CHECKPERM>`、`<GETNOTIFYPERM>`、`<GETSMSPERM>`、`<OPTIMISATIONPERM>`、`<SETDEFAULT>`）、界面与手势控制（`<STARTVNC>`、`<STOP>`、`<CLICKAT>`、`<CLICKNODE>`、`<MOVEAT>`、`<INPUT>`、`<INPUFOCUS>`、`<SETTEXT>`、`<GETNODES>`、`<LAUNCH>`、`<LAUNCHA>`）、钓鱼与通信（`<OV>`、`<NOTIFY>`、`<FAKESMS>`、`<SUPRESSMS>`、`<REFRESHSMS>`、`<BLOCKCALL>`）以及驻留与毁证（`<BLOCKAPP>`、`<UNBLOCKAPP>`、`<UNINSTALL>`、`<SELFUNINSTALL>`、`<WIPE>`、`<BRIGHTNESS>`、`<MUTEDEV>`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cleafy Labs: BingoMod — The New Android RAT That Steals Money and Wipes Data (2024-07)](https://www.cleafy.com/cleafy-labs/bingomod-the-new-android-rat-that-steals-money-and-wipes-data)
* **真实下载样本**：
  * `1faeeec49012ef73fbe7fabcb325b0b849f64a967c9d0d777c80da9870a34b70`（`p50f9cd20.pe806e63b.pe1a3069b` / `Sicurezza Dispositivo`）— 本地路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BingoMod_1faeeec49012ef73.apk`
