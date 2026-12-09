# [事件] Android 2026开发者身份验证与未验证侧载APK阻断机制（Ostorlab）

* **攻击类型**：商店外恶意 APK 侧载分发、匿名换壳重打包逃逸（以 `GodFather`、`BeatBanker/BTMOB` 银行木马为代表），以及针对电话实时社工胁迫关闭防护（“高级流程”）的平台验证与抗胁迫阻断机制演进
* **活跃时间与地区**：2025 年 8 月（宣布方案）→ 2025 年 11 月（抢先体验）→ 2026 年 1 月 27 日（Ostorlab 初版分析发布，后续更新至 2026 年 11 月状态）→ 2026 年 3 月 19 日（预告“高级流程”）→ 2026 年 3 月 30 日（向所有开发者开放验证）→ 2026 年 4–6 月（系统服务 `Android Developer Verifier` 推送至多数设备）→ 2026 年 6 月 18 日（公布首批 4 国与 7 个参与应用商店）→ 2026 年 8 月（全球推出高级流程、有限分发账号与 Console API）→ **2026 年 9 月 30 日起正式强制执行**（**巴西、印度尼西亚、新加坡、泰国**）→ 2026 年 11 月 19 日（宣布 **2027 年 1 月启动全球推广**，有限分发设备上限从 20 台提至 50 台） · 定量指标：适用 **Android 8（API 级别 26）及以上**认证设备；覆盖 **7 家**参与应用商店；Play Console 已自动注册已验证开发者中超过 **99%** 的应用；完整分发账号一次性费用 **25 美元**，有限分发账号免费、最多分享至 **50 台**已知设备；高级流程内置 **24 小时**强制等待期，可授权 **7 天或无限期**
* **涉事软件与样本**：
  * **点名涉事恶意家族**：`GodFather`、`BeatBanker/BTMOB`（Android 银行恶意软件，在 Google Play 之外传播并在下架后通过匿名更换名称与包名不断重发）
  * **系统验证组件与接口**：`Android Developer Verifier`（包名 `com.google.android.verifier`）、`Google Play Services`、`Play Console`、`Android Developer Console`、`Android Developer ID Status API`、`Android Developer Console API`
  * **首批覆盖应用商店（7 家）**：`Google Play`、`Galaxy Store`（Samsung）、`HONOR App Market`（Honor）、`OPPO App Market`（OPlus）、`Palm Store`（Transsion）、`V-Appstore`（vivo）、`GetApps`（Xiaomi）
  * **哈希与 C2**：本报告为机制与生态威胁分析，未披露具体样本 SHA-256 哈希或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商店外恶意 APK 诱导与匿名换壳逃逸（威胁背景）

* **行为序列与强迫交互**：
  1. 长期以来，针对移动端的诈骗活动经常诱导受害者在 Google Play 之外安装恶意 APK（如 `GodFather` 和 `BeatBanker/BTMOB` 等 Android 银行木马）。
  2. 当一个恶意应用被举报下架后，匿名的黑产运营者可几乎零成本地更换名称并注册新软件包名重新发布，使传统“单包拦截 + 用户自愿点击跳过警告”的防线疲于奔命。
  3. 同时，诈骗者常常在通话过程中稳住受害者，通过实时口头指导诱使其一步步关闭设备端的安全保护措施。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诈骗活动诱导用户从 Google Play 之外安装恶意 APK，并在应用被下架后频繁更换名称重新发布；面对系统防护阻拦时，诈骗者常在电话中稳住受害者，一步步指导对方关闭安全保护措施以放行安装。

#### 阶段 2：设备端 `com.google.android.verifier` 强制核验与未验证 APK 拦截

* **行为序列与强迫交互**：
  1. Google 通过 Google Play 服务向运行 Android 8（API 级别 26）或更高版本的认证 Android 设备部署系统服务 `Android Developer Verifier`（包名 `com.google.android.verifier`；2026 年 4 月起出现在系统服务设置中，6 月起自动安装到大多数设备上）。
  2. 开发者需先完成身份验证并注册包名与签名证书的 SHA-256 指纹：Google Play 上已验证开发者的合规应用（含 Play App Signing）已自动注册（占比超 99%）；仅在 Play 外分发的开发者需在 `Android Developer Console` 支付 25 美元（完整分发账号）完成个人或组织（含 D-U-N-S 编号与 Google Search Console 验证站点）身份认证，针对已有包名还须上传含控制台代码片段且经私钥签名的 APK 证明所有权（多开发者共用包名时，签名密钥占已知安装量 50% 以上者优先，否则安装量达 50 次或以上者可注册）；学生和业余爱好者可使用免费的“有限分发账号”（无需身份证件，需开启两步验证的 Google 账号与付款资料，可分享至最多 50 台设备）。
  3. 自 2026 年 9 月 30 日起，在巴西、印度尼西亚、新加坡和泰国面向手机和平板电脑强制执行：当用户尝试从 7 家参与应用商店之一安装或更新应用时，设备校验包名是否已注册到经过验证的开发者名下；若未注册，系统直接阻断安装并显示错误页面 `"Unable to Install App. This app can't be installed from an unverified developer."`（提供 `Cancel` 与 `Learn More` 选项）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方具体话术（注：图中拦截界面为系统正规安全提示）。

![阶段 2 实景（报告原图）：Android 设备阻断来自未经验证开发者的应用安装，弹出“Unable to Install App. This app can't be installed from an unverified developer.”系统拦截页](../assets/report_screenshots/p1_perm/blog-ostorlab-co-addb5f033b_3698a8d2.png)

#### 阶段 3：抗胁迫“高级流程”与未受检通道的残余社工攻击面

* **行为序列与强迫交互**：
  1. Google 最初公布强制阻断计划时引发了社区争议（部分用户批评其取消了“用户自行承担风险接受警告”的选择并限制“Android 自由”）。作为回应，Google 于 2026 年 8 月在全球推出专为抵御实时电话胁迫而设计的**高级流程（Advanced Flow）**，并保留 `adb install` 与有限分发两种替代路径。
  2. 若用户希望放行未验证应用，“高级流程”强制要求依次完成以下高摩擦操作：① 开启开发者选项，进入 `设置 > 系统 > 开发者选项`，打开 `Allow apps from unverified developers`；② 系统要求用户确认“没有人在指导您进行此更改”；③ **重启手机并重新验证身份**（直接切断远程访问会话与正在进行的通话，阻断骗子实时遥控/语音指挥）；④ **强制等待 24 小时**，随后通过指纹、面部识别或设备 PIN 码确认；⑤ 选择允许未验证应用生效 **7 天或无限期**（此后每次安装仍弹出警告并提供 `Install anyway` 按钮，且完成后可关闭开发者选项以兼容拒绝在开发者模式下运行的银行应用）。目前不存在可跳过 24 小时等待期的 ADB 命令。
  3. **当前未覆盖攻击面与对抗演进**：在 2027 年 1 月开启全球推广并扩展到所有国家和来源之前，**从网站直接旁加载**、**从非参与名单第三方应用商店安装**，以及**通过 `adb install` 安装**的应用暂不受开发者验证检查（AOSP 构建版本、未认证设备及受全面制裁国家设备亦不执行检查）。Ostorlab 指出，该防护的上限取决于 Google 识别伪造或被盗身份的能力，同时安全团队仍需警惕诈骗者诱导受害者自行走完“高级流程”。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Ostorlab 警示，诈骗者可能试图诱导受害者在设备上自行操作完成“高级流程”（包括开启 `Allow apps from unverified developers` 并度过 24 小时等待期）以放行未注册恶意软件，或利用暂不受检查的网站直接旁加载、非名单第三方应用商店及 ADB 通道实施投递。

![阶段 3 实景（报告原图）：Reddit 用户（OldDirtyGurt、gtedvgt、walale12）对 Google 限制旁加载自由表达不满的社区讨论截图](../assets/report_screenshots/p1_perm/blog-ostorlab-co-addb5f033b_afb7fa30.png)

![阶段 3 实景（报告原图）：Google 公布保留旁加载的“高级流程”后，Reddit 用户（mpanase、rockpilp 等）表示认可与欣慰的社区讨论截图](../assets/report_screenshots/p1_perm/blog-ostorlab-co-addb5f033b_17f2367b.png)

#### 阶段 4：全球推广扩展与企业端安全审计盲区提醒

* **行为序列与强迫交互**：
  1. 2026 年 11 月 19 日，Google 宣布自 2027 年 1 月起先通过上述七家应用分发商启动全球推广，随后在数月内把检查范围扩大到所有国家和所有安装来源；一旦检查生效，若用户关闭高级流程，未注册应用的更新也将失败。
  2. 通过企业 MDM 受管应用商店向受管设备分发的应用免予强制验证（因 IT 管理员已审核），而分发至非受管设备或通过链接传播的内部工具、合作伙伴 APK 与测试版构建则必须提前注册包名并妥善保管签名密钥（丢失密钥将无法注册该包名）。
  3. Ostorlab 强调，开发者身份验证仅能将包名关联至实名个人或组织并增加换壳作恶成本，**并不代表应用代码本身安全**；使用已被验证但遭盗用或伪造的开发者身份签发的恶意 APK 仍需依赖应用层动静态安全检测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ostorlab (2026-01-27) — 2026 Android Developer Verification & Sideloading Enforcement](https://blog.ostorlab.co/zh/android-requires-developer-verification-starting-from-2026.html)
