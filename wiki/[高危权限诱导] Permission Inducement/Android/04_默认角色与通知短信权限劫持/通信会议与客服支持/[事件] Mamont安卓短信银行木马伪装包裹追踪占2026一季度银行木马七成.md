# [事件] Mamont安卓短信银行木马伪装包裹追踪占2026一季度银行木马七成

* **攻击类型**：高危权限诱导 · Android 短信与通知拦截型银行木马（批发包裹追踪/私信相册/战事名单多主题社工投放、零无障碍默认短信角色抢占与通知读取权窃取验证码）
* **活跃时间与地区**：2024 年 10 月起持续演化，2025 年下半年出现战事名单与多图相册等高焦虑社工变体，并在 2026 年第一季度（Q1）达到占比峰值 · 主要针对**俄语区及独联体/东欧**（精确锁定俄罗斯 Android 手机用户） · 披露定量指标：
  * 2024 年 10–11 月仅以「包裹追踪 App」伪装发动的 `Mamont` 攻击即被拦截超过 **31,000 次**；
  * 卡巴斯基《2026 年第一季度移动威胁统计报告》显示，2026 年 Q1 全球共拦截 **2,676,328 次**移动恶意与不需要软件攻击，新发现 Android 恶意安装包 **306,070 个**，其中手机银行木马（`Trojan-Banker`）达 **162,275 个**（继 2025 Q4 增长 50% 后环比再增 **50%**），占全部检出应用的 **52.96%**，跃居第一大移动恶意软件类型；
  * 在受银行木马攻击的全部移动用户中，**`Mamont` 家族变种占比高达 73.5%（超七成）**，远超 `Faketoken`、`Rewardsteal`、`Creduz` 等其他家族；
  * 在 2026 Q1 全球十大手机银行木马受攻击用户占比榜（TOP 10）中，**`Mamont` 家族包揽前五名及前十中的九席**：`Mamont.jo`（**15.75%**）、`Mamont.jx`（**9.22%**）、`Mamont.jg`（**7.08%**，排名上升 24 位）、`Mamont.gg`（**4.48%**）、`Mamont.ks`（**3.98%**）、`Mamont.hl`（**3.27%**）、`Mamont.iv`（**3.08%**）、`Mamont.jb`（**3.07%**）、`Mamont.jv`（**2.79%**）；在全品类移动恶意软件 TOP 20 中，`Mamont.jo`（5.28%，第 4）、`Mamont.jx`（3.09%，第 7）、`Mamont.jg`（2.37%，第 11）与 `Mamont.gg`（1.50%，第 18）同步上榜。
* **涉事软件与样本**：
  * **恶意家族**：`Trojan-Banker.AndroidOS.Mamont`（含 `.jo`、`.jx`、`.jg`、`.gg`、`.ks`、`.hl`、`.iv`、`.jb`、`.jv` 等 Q1 高频子变种）
  * **伪装载体与多主题诱饵**：批发「快递包裹追踪 App」、社区免费家电追踪 App、私信「照片」文件（如本地实样 `ru.putisha.gay` / `'Photo (9 штук)'`）、高焦虑时事战事名单（如本地实样 `io.dlhvtcbide.sqtqvrx54` / `'СВО Списки [2024-2025]'`，混排拉丁 `C`/`c` 与西里尔字母，并冒充俄本土信使 MAX 通知服务 `ru.messenger.max.NotificationService` 与 Telegram 通知提示）
  * **C2 与报告样本哈希**：报告披露 C2 域名 `apisys003[.]com`；报告样本 MD5：`12936056e8895e6a662731c798b27333`；本地实样动态 WebView 探测访问目标分别包括 `https://photricity.com/flw/ajax/` 与 `https://200.zona.media/`
  * **高危权限与系统能力**：后台运行权限、系统通知读取权（`BIND_NOTIFICATION_LISTENER_SERVICE`）、默认短信应用角色接管（`Set ... as your default SMS app?`）、短信读写与发送（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`）、通话拦截与 USSD 请求（`PROCESS_OUTGOING_CALLS`）
  * **关联本地实样**：
    * **实样 A（`Photo (9 штук)` / `ru.putisha.gay`）**：体积 2,340,236 字节，810 条目，含 `classes.dex` 与 `META-INF/CERT.RSA`，SHA-256：`c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0`
    * **实样 B（`СВО Списки [2024-2025]` / `io.dlhvtcbide.sqtqvrx54`，2025-08-14 捕获）**：体积 3,176,841 字节，826 条目，含 16 个 DEX 与原生库 `libwsclient.so`，SHA-256：`334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（批发低价引流、照片诱饵与高焦虑战事名单投放）

* **行为序列与强迫交互**：
  1. **电商批发与 Telegram 引流**：攻击者运营一批宣传大宗低价批发商品的钓鱼网站，并在联系信息中附带专属私密 Telegram 聊天链接，引导买家私信「经理」下单；同时承诺**货到付款、无需任何预付款**，并索要收货信息（若收货地为白俄罗斯明斯克等俄罗斯境外地区则直接拒单，专门筛选俄罗斯手机号用户）。
  2. **即时通讯「照片」与高焦虑社会话题直投**：在个人社交渠道，攻击者继续使用陌生私信「照片」诱饵（如本地实样 `c68b29ef` 伪装为 `'Photo (9 штук)'`，即「照片（9 张）」）以及紧扣俄语区社会焦虑的时事名单诱饵（如 2025-08 捕获实样 `334f4374` 伪装为 `'СВО Списки [2024-2025]'`，即特别军事行动人员名单），通过私聊或群聊直接发送 `.apk` 安装包诱导受害者点开查看。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * **批发购物免预付诱骗**：Telegram「经理」告知受害者无需任何预付款、可货到付款（`pay on delivery with no advance payment whatsoever`），降低心理防线后收集地址与联系方式。
> * **陌生照片与时事名单诱饵**：在即时通讯中询问能否辨认照片中的人物，或借「特别军事行动人员名单（`СВО Списки [2024-2025]`）」「多张照片合集（`Photo (9 штук)`）」名称吸引点击安装。

#### 阶段 2：诱导进入与下载 / 侧载（发送虚假运单号与钓鱼下载链接）

* **行为序列与强迫交互**：
  1. 在批发骗局中，买家下单次日即收到 Telegram「经理」发来的虚假发货通知，内含一串「快递运单号（tracking number）」以及钓鱼下载链接，声称必须安装专用手机物流应用并输入该运单号才能查看包裹轨迹。
  2. 受害者点击钓鱼链接或在即时通讯聊天窗直接点击收到 `.apk` 文件后，绕过官方应用商店完成 `Mamont` 安装包侧载（2026 Q1 团伙快速批量生成大量换壳变体以逃避检测，导致单季涌现超 16.2 万个银行木马安装包）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * **物流追踪装包引导**：诈骗「经理」次日通知订单已发出，要求点击附带链接下载安装专用「包裹追踪应用」，并输入指定运单号查询物流详情。

#### 阶段 3：端内强迫交互与权限授权（“零无障碍”默认短信抢占与伪装 Telegram 通知索权）

* **行为序列与强迫交互**：
  1. **WebView 网页掩护加载与运单登记**：打开假「包裹追踪 App」后，早期版本引导输入运单号并向 C2 回传设备信息（C2 返回 `200` 后展示假订单加载页）；而在本地真机实测的两款 2025–2026 实样中，应用启动后先在后台 `WebView` 加载特定目标网页（`Photo (9 штук)` 请求 `https://photricity.com/flw/ajax/`，`СВО Списки [2024-2025]` 请求 `https://200.zona.media/`）作为内容幌子。
  2. **抢占默认短信应用角色（替代高感知无障碍服务）**：为绕开高版本 Android 对无障碍服务的严格限制，近期 `Mamont` 变体彻底放弃无障碍服务，改为在启动瞬间直接拉起 Android 系统原生角色切换弹窗，强行诱导用户将恶意应用设为**默认短信应用（Default SMS App）**（真机实拍可见界面弹出 `"Set Photo (9 штук) as your default SMS app?"` 与 `"Set СВО Списки [2024-2025] as your default SMS app?"` 对话框）。
  3. **假冒 Telegram 引导开启通知使用权**：在 `СВО Списки [2024-2025]`（`334f4374`）变体中，恶意软件进一步弹出俄语提示框，谎称「需要通知访问权限以接收来自 Telegram 及其他应用的通知」，诱导受害者点击跳转系统「通知使用权（Notification access）」设置页为其放行全局通知监听。
* **真实诱骗原话 / 界面文案**：

> **【实样真机触发的默认短信角色劫持系统对话框（实样 `c68b29ef` & `334f4374` 实拍）】**
> * `"Set Photo (9 штук) as your default SMS app?"`（将 Photo (9 штук) 设为您的默认短信应用？）
> * `"Set СВО Списки [2024-2025] as your default SMS app?"`（将 СВО Списки [2024-2025] 设为您的默认短信应用？）
>
> **【伪装 Telegram 骗取通知读取权弹窗文案（实样 `334f4374` 披露原话）】**
> * `"Требуется доступ к уведомлениям"`（直译：需要通知访问权限）
> * `"Для получения уведомлений от Telegram и других приложений необходимо предоставить..."`（直译：为了接收来自 Telegram 和其他应用的通知，必须授予……）

![阶段 3 实景（本机实拍）：Mamont 实样 ru.putisha.gay 伪装 Photo (9 штук) 在 WebView 加载幌子页上方弹出默认短信应用劫持框](../../../../assets/samples/android/c68b29ef6a0f_emu_step1.png)

![阶段 3 实景（本机实拍）：Mamont 实样 io.dlhvtcbide.sqtqvrx54 伪装 СВО Списки（2024-2025）弹出默认短信应用劫持框](../../../../assets/samples/android/334f43745236_emu_step1.png)

#### 阶段 4：通知/短信拦截、定制弹窗窃密与短信银行盗刷

* **行为序列与强迫交互**：
  1. **精准截留银行推送与短信 OTP**：获得默认短信角色或通知监听权限后，木马在后台静默监听全部系统推送通知及短信收件箱，第一时间将银行入账提醒与一次性验证码转发至 C2 服务器（如 `apisys003[.]com`）。
  2. **WebSocket 远程指令控制与短信银行盗刷**：借助 WebSocket JSON 长连接，攻击者可调用 `oldsms` 拉取近 3 天历史短信，利用 `sms` / `smsTwo` 及 `call` / `callTwo` 指令操纵主副卡向银行短信服务号发送转账短信或 USSD 代码，并利用截获的验证码完成扣款。
  3. **远程定制弹窗收割凭据与防卸载隐藏**：通过 `custom`（展示带自定义诱导文本的输入弹窗）与 `photo`（展示带自定义诱导文本的相册图片上传弹窗）指令进一步套取登录密码与证件照；并可通过 `hide` 与 `changeIcon`（切换透明图标）隐藏自身桌面痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段 `custom` / `photo` 指令实时下发的具体动态文案。

---

### 真实样本静态逆向与代码对抗特征

1. **WebSocket JSON 指令架构与双服务机制（Securelist 报告）**：
   * 应用启动两项后台服务：推送通知转发服务与 WebSocket C2 监听服务；WebSocket 协议以 `"type"` 字段分发 `call`、`callTwo`、`changeIcon`（`useAlternativeIcon`）、`custom`（`text`）、`hide`、`oldsms`、`photo`（`text`）、`show`、`sms`（`text`, `number`）、`smsTwo`（`text`, `number`）。
2. **关联本地实样静态对抗与抗解析特征**：
   * **实样 A（`Photo (9 штук)`，`SHA-256: c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0`）**：
     * 体积 `2,340,236` 字节，含 `810` 个条目及 `classes.dex`、`META-INF/CERT.RSA`；打包条目采用了非常规 ZIP 压缩方法（导致常规静态解析报错 `That compression method is not supported`）。
     * 采用极简零无障碍路线（无无障碍相关权限触发），结合包名 `ru.putisha.gay` 与拉丁/西里尔混排诱饵名称 `'Photo (9 штук)'`，配合默认短信角色劫持与定向通知过滤窃取验证码。
   * **实样 B（`СВО Списки [2024-2025]`，`SHA-256: 334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372`）**：
     * 体积 `3,176,841` 字节，含 `826` 个条目、`16` 个 DEX 文件及原生动态库 `libwsclient.so`，并通过 `AndroidManifest.xml` 加密（需密码解锁）以及 NP Manager 8.0 控制流混淆（包内残留 `assets/protected_by_np/ApkControlFlowConfusion_8.0_*.txt`）对抗静态清单解析。
     * 应用名 `'СВО Списки [2024-2025]'` 中混排同形字符，通知服务名称伪装为俄罗斯本土官方通讯应用 MAX 的 `ru.messenger.max.NotificationService`，完全舍弃无障碍服务而专攻默认短信与通知使用权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kaspersky Securelist: Mamont Banker Disguised as Parcel App](https://securelist.com/mamont-banker-disguised-as-parcel-tracking-app/115006)
  * [Kaspersky Securelist: Q1 2026 Mobile Malware Statistics](https://securelist.com/malware-report-q1-2026-mobile-statistics/119819)
* **真实下载样本**：
  * `Mamont`（`Photo (9 штук)` / `ru.putisha.gay`）：[MalwareBazaar](https://bazaar.abuse.ch/sample/c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0/) | SHA-256 `c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0` | 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Mamont_c68b29ef6a0f_c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Mamont_c68b29ef6a0f8d49.apk`
  * `Mamont`（`СВО Списки [2024-2025]` / `io.dlhvtcbide.sqtqvrx54`）：[MalwareBazaar](https://bazaar.abuse.ch/sample/334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372/) | SHA-256 `334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372` | 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Mamont_334f43745236_334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Mamont_334f437452363ad5.apk`
* [Mobile Threat Report 2025 - Securelist](https://securelist.com/mobile-threat-report-2025/119076)
* `Mamont`（`Foto(13).` / `com.example.application`）：[MalwareBazaar](https://bazaar.abuse.ch/sample/e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd/) | SHA-256 `e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd` | 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Mamont_e8295e6cfc8f_e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Mamont_e8295e6cfc8fbc9d.apk`
