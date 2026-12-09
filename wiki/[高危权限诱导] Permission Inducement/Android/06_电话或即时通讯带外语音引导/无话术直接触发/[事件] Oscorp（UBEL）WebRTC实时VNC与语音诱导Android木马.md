# [事件] Oscorp（UBEL）WebRTC实时VNC与语音诱导Android木马

* **攻击类型**：Android 银行木马（Malware-as-a-Service）· 短信钓鱼（Smishing）+ 电话语音社工（Vishing）协同 + 零文案强状态机无障碍权限连环逼宫 + WebRTC 实时反向 VNC（Reverse VNC / RPM）+ 超过 150 款应用覆盖层注入（Overlay Attack）+ 设备接管账户盗刷（ATO）
* **活跃时间与地区**：2021 年 1 月末首次出现，2021 年 2 月爆发 Smishing+Vishing 攻击（单起实战从钓鱼短信到双笔盗转耗时 **44 分钟**）；2021 年 5–6 月代码分支以 **UBEL** 之名在黑客论坛售卖；同类在野变体持续活跃至 **2026 年** · 重点波及**意大利及欧洲零售银行**，目标列表另涵盖**美国、日本、澳大利亚**金融机构及加密货币应用（覆盖逾 **150** 款目标 App）
* **涉事软件与样本**：
  * **恶意家族**：`Oscorp`（后期演进及论坛分销品牌 `UBEL`，Cleafy 威胁情报标签 `ASK_BANKER_ANDROID_OSCORP_V1` / `ASK_BANKER_ANDROID_OSCORP_V2`）
  * **伪装应用名称**：`Android System`、`Protezione Clienti` / `Protezione Cliente`（意大利语“客户保护”）、`secureapp.apk`、`deneme`
  * **涉事包名**：`com.cosmos.starwarz`、`com.mapwqpdox201q.pla203eoaowpzmka`、`ycpgmsxy.rqhfesas`
  * **关联本地实测样本（已落盘归档）**：`Protezione Cliente`（包名 `com.cosmos.starwarz`，SHA-256：`0960616a0aeb78083983043d46d7fb6283550f5ea6335a5e88a3194fed9afdf4`，2026 年捕获未加壳单 DEX `1,346,156` 字节，声明 32 项权限含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`）
  * **Cleafy 报告披露 MD5 哈希**：`0d1df5c35c3c43e1b8bb7daec2495c06`、`f73ebc6f645926bf8566220b14173df8`、`eaf0524ba3214b35a068465664963654`、`daba8377d281c48c1c91e2fa7f703511`（`secureapp.apk`）、`1d848ba69a966f9f0ebe46bcb89a10c4`、`8daf9ba69c0dcf9224fd1e4006c9dad3`、`de51b859f41b6a9138285cf26a1fad84`
  * **C2 域名与控制路径**：`montanatony[.]xyz`、`marcobrando[.]xyz`、`quantumbots[.]xyz`、`smoothcbots[.]xyz`、`omegabots[.]xyz`、`callbinary.xyz`、`gogleadser.xyz`；Bot ID 前缀 `RZ-`；覆盖层载荷路径 `/_YTrJWNMmHkAPfdWA4QsfPwufCBhpYGbG/LFwbkjNthZk9jDtvADjnS7FyUPcjKPpb_/` 与 `uploads/injects/<typ>.php?p=<botid>`；AES 通信密钥 `RHBuUXFEhkrbrHaYIZ6VYH3uNIBRnwTe`、`8HCTSX7IcbAkItzuS34zaVqUs4dMKSqV`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：异常登录告警短信（Smishing）窃取网银凭据与手机号

* **行为序列与强迫交互**：
  1. 2021 年 2 月 18 日 11:46 AM，攻击者向受害者发送伪造银行安全告警短信（Smishing），声称检测到“未授权设备”连接了受害者的在线银行账户，诱导其点击短信内的 `areaclient...` 钓鱼链接。
  2. 受害者在钓鱼页面输入并提交真实网银账号凭据与手机号，攻击者即刻收获有效登录信息，为下一阶段的实时语音社工与本机接管做准备。
* **真实诱骗原话 / 界面文案**：

> **【第一条银行异常访问告警短信（11:46 AM 实景短信原文）】**
> * `"ATTENZIONE! un dispositivo non autorizzato risulta connesso al suo conto online se disconosce tale accesso clicca il modulo correlato areaclient..."`（注意！一个未授权设备已连接至您的在线账户，如果您不认识此访问，请点击相关表单链接 `areaclient...`）

![阶段 1 实景（报告原图）：Cleafy 还原的 Oscorp 44 分钟全链时间轴（11:46 钓鱼短信 → 11:50 假客服来电 → 11:52 推装 APK → 12:30 WebRTC 双笔盗转 → 伪造冲正短信）](../../../../assets/report_screenshots/p1_perm/www-cleafy-com-16f97d231e_55ac2cb2.png)

#### 阶段 2：假客服语音来电（Vishing）同步推送伪装 APK 侧载安装

* **行为序列与强迫交互**：
  1. **11:50 AM（仅 4 分钟后）**：冒充银行官方客服的攻击者回拨受害者电话（Vishing），通过实时语音安抚并持续占用受害者通话注意力。
  2. **11:52 AM**：在通话引导的同时，攻击者发出第二条短信附带短链接 `https://bit.ly/37odzmj`，诱导受害者下载安装伪装为 `Protezione Clienti` / `Protezione Cliente`（早期波次亦用 `Android System`）的恶意 APK，在通话指导下完成侧载安装。
* **真实诱骗原话 / 界面文案**：

> **【第二条应用更新分发短信（11:52 AM 实景短信原文）】**
> * `"Si prega di aggiornare la propria app al seguente indirizzo https://bit.ly/37odzmj"`（请通过以下地址更新您的应用：`https://bit.ly/37odzmj`）

#### 阶段 3：透明自隐身 + 独立进程 `.Geny22` 四连系统权限逼宫与防撤权锁死

* **行为序列与强迫交互**：
  1. **隐身驻留与双轨身份分裂**：根据 Cleafy 动态分析与本地 2026 年在野实样 `com.cosmos.starwarz`（`0960616a`）源码及真机 UTG 实测，应用冷启动后 `MainActivity#onCreate` 不展示任何主界面（所有入口 Activity 均设 `Theme.Transparent` 与 `excludeFromRecents=true`），立即调用 `MainActivity#disable()` 隐藏桌面图标，并在独立进程 `.Geny22` 中启动后台服务 `com.cosmos.services.Geny2`，确保主进程被划掉后仍持续运行。其在无障碍列表伪装成 `Protezione Cliente`（服务描述刻意留空串 `""`），而设备管理器则改称 `Android System`。
  2. **8 秒节拍顺序强拉四道权限闸门（源码 `b.b.c.c#run` 实证）**：独立进程 `.Geny22` 通过 `Timer.scheduleAtFixedRate(..., 0L, 8000L)` 每 8 秒轮询状态机，强制串行驱动系统设置页：
     * **闸门 1（无障碍服务）**：若 `AutoService` 未启用，零文案直接强跳 `ACTION_ACCESSIBILITY_SETTINGS`，系统列表呈现带有 Play 图标伪装的 `Protezione Cliente (Off)`；点击后弹出系统全权控制警告框索取「查看和控制屏幕」及「查看和执行操作」权限；只要未启用，每 8 秒重拉设置页。
     * **闸门 2（使用情况访问）**：无障碍一旦开启，下一轮 8 秒定时即强跳 `android.settings.USAGE_ACCESS_SETTINGS`，并利用已获取的 `AutoService` 自动点击放行。
     * **闸门 3（电池优化白名单）**：检测到未加入白名单即强跳 `ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 并休眠 3 秒后衔接下一步。
     * **闸门 4（透明 `React` 批量权限拒权无限重入）**：`React#onCreate` 遍历全部 `PackageInfo.requestedPermissions` 一次性调用 `requestPermissions(..., 124)` 索取短信、录音、相机、通话等全套危险权限；`React#onRequestPermissionsResult` 逐项检查结果，只要**任意一项权限返回 `-1`（拒绝）**，立刻以 `flags=335544320` 再次 `startActivity(React.class)` 自我重入死循环，迫使用户全部点允许。
  3. **跨窗压制与防撤权**：Cleafy 分析指出早期版本借助 `SYSTEM_ALERT_WINDOW` 悬浮窗强迫用户接受无障碍；本地实样 `AutoService` 则在检测到用户试图停用 `Android System` 设备管理器或 `Protezione Cliente` 无障碍时触发 `GLOBAL_ACTION_HOME` 弹回桌面，阻断卸载与撤权。
* **真实诱骗原话 / 界面文案**：

> **【真机无障碍列表与系统全权控制确认框实拍（`com.cosmos.starwarz`）】**
> * 下载的应用列表项名称：`"Protezione Cliente"`（意为“客户保护”）
> * 系统权限确认弹窗：`"Allow Protezione Cliente to have full control of your device?"`（是否允许 `Protezione Cliente` 完全控制您的设备？——列出 `"View and control screen"` 与 `"View and perform actions"`）

![阶段 3 实景（本机实拍）：`com.cosmos.starwarz`（`0960616a`）直接跳入系统 Accessibility 列表，以 Play 图标和「Protezione Cliente」名称诱导开启](../../../../assets/samples/android/0960616a0aeb_raw_frame.png)

![阶段 3 实景（本机实拍）：`com.cosmos.starwarz`（`0960616a`）7 帧真机 UTG 流转（系统无障碍列表 → 详情页空描述 → 系统全权控制确认框）](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：WebRTC 实时反向 VNC 接管、端内转账与伪造冲正短信拖延

* **行为序列与强迫交互**：
  1. 权限就绪后，恶意软件通过内嵌 STUN 服务器与 **WebRTC** 协议（面板称为 `Reverse VNC` 或 `RPM`，对应指令 `screencap` / `url_injection`）绕过 NAT 与防火墙，将受害者手机屏幕与音频实时流式回传至操作员控制台。
  2. 操作员直接借助无障碍服务下发远程点击与输入手势，在**受害者本人已信任的手机设备**上打开银行 App（无需触发新设备注册风控），于 **12:30 PM 与 12:34 PM** 授权发起两笔即时转账（Instant Payments / SEPA 转账，通过钱骡网络洗出）；同时通过 `enab_sil` 静音、`switch_sms` 接管默认短信或 `delete_message` 删信截获银行 OTP，亦可借助 `2FA` 指令调起 Google Authenticator 盗取动态口令或加载 `uploads/injects/<typ>.php` 覆盖层窃取凭据。
  3. 当受害者手机收到两笔真实银行扣款通知短信（`18/02/2021 ore 12:30 - NUOVO ... inviato bonifico di importo ... EUR`）产生怀疑时，操作员于 **12:30 PM** 立即伪造发送一条银行“冲正成功”安抚短信，配合电话话术拖延受害者报警与挂失窗口（全链仅耗时 44 分钟）。
* **真实诱骗原话 / 界面文案**：

> **【转账完成后伪造的银行“冲正成功”安抚短信（12:30 PM 实景短信原文）】**
> * `"Come da lei richiesto le seguenti operazioni sono state stornate correttamente grazie"`（应您的要求，以下操作已成功冲正，谢谢）

---


![样本静态清单（报告原图）：Oscorp/UBEL 变种 FlashPlayer.apk 的 AndroidManifest.xml 组件声明与伪装标签](../../../../assets/report_screenshots/p1_perm/cyble-com-36746ff913_e02037f0.png)

### 真实样本静态逆向与代码对抗特征

1. **Cleafy 逆向剖析（Oscorp / UBEL 共同代码库特征）**：
   * **字符串与流量加密**：部分样本采用开源混淆器 `MichaelRocks/paranoid`（类名 `Deobfuscator$app$Release.getString(...)`）隐藏指令数组 `public static String[] nagasaki`，且 C2 指令与 HTTP(S) 通信载荷均叠加 AES + Base64 加密，共用与 `Cabassous (Flubot)` 相同的加密例程；C2 面板交互与受控端以 `RZ-` 前缀标识 Bot ID。
   * **核心远控指令集（`nagasaki` 数组解码后共 20 项）**：`toast`、`send_message`、`stock_injection`（保存 C2 下发的钓鱼 HTML 至 `Jedi/Injections.txt`）、`forward_call`（通过 `*21* + 号码 + ##` 呼叫转移）、`run_application`、`enab_sil`（静音）、`switch_sms`（`ACTION_CHANGE_DEFAULT` 篡改默认短信应用）、`remove_injection`、`2FA`（拉起 Google 2FA 窃取动态码）、`make_call`、`dev_admin`、`run_ussd`、`block`（写入 `Jedi/block.txt` 启动 `MyService`）、`launch_url`、`fetch_applications`、`delete_message`、`delete_application`、`batt_opt`、`url_injection`（启动 `ramp` 类）、`screencap`（通过 WebRTC 与内置 STUN 采集音视频流）。
   * **覆盖层注入目录**：按前景目标应用包名从 C2 路径 `/_YTrJWNMmHkAPfdWA4QsfPwufCBhpYGbG/...` 下载 HTML/CSS/JS 注入载荷，在合法银行/加密钱包 App 顶部弹出 WebView 伪造登录页。

![静态逆向实景（报告原图）：Cleafy 逆向出的 Oscorp `nagasaki` AES+Base64 加密远控指令数组与解密映射表](../../../../assets/report_screenshots/p1_perm/www-cleafy-com-16f97d231e_e411bcbc.png)

2. **2026 本地实样（`com.cosmos.starwarz` / `0960616a`）全明文关键对抗机制**：
   * **未加壳单 DEX 结构**：`1,346,156` 字节 DEX 明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`READ_SMS`、`RECEIVE_SMS`。
   * **跨进程定时强拉与自我重入闭环**：`MainActivity#disable()` 自隐藏入口图标 → 独立进程 `.Geny22`（`com.cosmos.services.Geny2`）以 `Timer.scheduleAtFixedRate(..., 0L, 8000L)` 在 `b.b.c.c#run` 中串行拉起无障碍、使用情况访问与电池优化 → `React#onRequestPermissionsResult` 检出任一 `-1` 即以 `flags=335544320` 重拉 `React` 自身 → `com.cosmos.chain.Inz` 动态加载 `g.Xz + "uploads/injects/<typ>.php?p=<botid>"`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [UBEL / Oscorp Evolution Analysis - Cleafy](https://www.cleafy.com/cleafy-labs/ubel-oscorp-evolution)
* **真实下载样本**：
  * `com.cosmos.starwarz`（`Protezione Cliente`）：SHA-256 `0960616a0aeb78083983043d46d7fb6283550f5ea6335a5e88a3194fed9afdf4` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Oscorp_0960616a0aeb7808.apk`（[本地样本分析](../../01_%E5%86%B7%E5%90%AF%E5%8A%A8%E5%8D%95%E6%AD%A5%E9%98%BB%E6%96%AD%E4%B8%8E%E6%8B%92%E6%9D%83%E6%AD%BB%E5%BE%AA%E7%8E%AF/%E6%97%A0%E8%AF%9D%E6%9C%AF%E7%9B%B4%E6%8E%A5%E8%A7%A6%E5%8F%91/%5Bsample%5D%20Oscorp_com.cosmos.starwarz_0960616a.md)）
* [A Variant Of OSCORP Masquerades As Flash Player App Targeting Global Users - Cyble](https://cyble.com/blog/a-variant-of-oscorp-masquerades-as-flash-player-app-targeting-global-users)
* **真实下载样本**（Cyble 报告披露本案样本源自 MalwareBazaar 公开索引，无本地 `样本总库_All_Samples` 归档）：
* MalwareBazaar SHA-256：`486d6a713d8c907df70a919729ac685328ab91a8977c2e352165640c4bd4d507`（`FlashPlayer.apk` / `hrevxqea.hgistuqw`）
