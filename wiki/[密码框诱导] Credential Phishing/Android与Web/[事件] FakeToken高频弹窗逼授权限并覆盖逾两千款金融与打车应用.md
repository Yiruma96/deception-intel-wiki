# [事件] FakeToken高频弹窗逼授权限并覆盖逾两千款金融与打车应用

* **攻击类型**：密码框诱导 · Android 银行木马高频循环弹窗强迫授权、动态全屏应用覆盖层窃密（Overlay Phishing）、短信/通话窃听及文件加密勒索
* **活跃时间与地区**：2016 年 7 月至 2017 年 8 月（2016 年 7 月起出现加密变种，2016 年 12 月及 2017 年 8 月由卡巴斯基连续披露） · 全球 **27 个国家**（集中于俄罗斯、乌克兰、德国、泰国；`Faketoken.q` 重点瞄准俄罗斯及独联体国家）
  * **规模与覆盖范围**：卡巴斯基累计检测到 **数千个**具备加密能力的 Faketoken 安装包，受害者超过 **16,000 名**；单个 C&C 下发的攻击列表覆盖全球 **2,249 款**金融应用，本地化钓鱼提示语库涵盖 **77 种语言**；加密变种针对 **89 种**文件扩展名实施 AES 加密并添加 `.cat` 后缀。
* **涉事软件与样本**：
  * **涉事恶意家族**：`Trojan-Banker.AndroidOS.Faketoken`（含 2016 年加密勒索变种及 2017 年 `Faketoken.q` 变种，一阶段 Dropper 检出名 `Trojan-Banker.AndroidOS.Fyec.az`）；同代覆盖层关联家族 `BankBot`。
  * **伪装载体与仿冒目标**：常伪装为 `Adobe Flash Player`、导航应用 `Yandex.Navigator`、图片下载短信诱饵及休闲游戏；覆盖仿冒目标包含 `Gmail`、`Google Play Store`、`Android Pay`、全球 **2,249 款**金融银行应用以及俄罗斯地区的打车预约、机票酒店预订与交警部门（Main Directorate for Road Traffic Safety）交通罚单缴费应用；另下载 8 款社交/即时通讯/浏览器图标替换快捷方式。
  * **权威报告披露 MD5 哈希**：`7faec9e6e630478ea5faa4a35f999c9f`、`64d59186e4f7af1bf06b3321fed00712`、`CF401E5D21DE36FF583B416FA06231D5`（`Faketoken.q`）。
  * **关联本地 `BankBot` 实样（2017 年假游戏延迟弹窗与 Google 服务条款伪装实证）**：应用显示名 `Jewels Star Classic`，包名 `com.mygamejewelsclassic.app`（`TargetSDK=22`，10 项权限，签名证书 `CN=GameLab`），无障碍服务名伪装 `Google Service`（类 `com.mygamejewelsclassic.app.MyAccessibilityService`），关联二阶段载荷 `/Download/app.apk` 与伪 Google 包名 `com.w8fjgwopjmv.ngfes.app`，SHA-256：`6e2efaf4f1895d6468e8b628ce20b361635094ee39f2451689b2ef5e36c6e8ea`（`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BankBot_6e2efaf4f1895d64.apk`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：热门工具伪装、图片短信诱饵与双阶段 Dropper 隐藏

* **行为序列与强迫交互**：
  1. **常用工具与游戏壳投递**：早期 `Faketoken` 常伪装为 `Adobe Flash Player`、游戏或导航工具（如 `Yandex.Navigator`）诱导用户侧载；关联本地 `BankBot` 实样则直接将恶意组件嵌入正常可玩的 Unity 宝石消除游戏 `Jewels Star Classic` 中，启动初期展示正常游戏加载与菜单界面以规避沙箱和用户警觉。
  2. **群发图片短信引流与双阶段拆包（`Faketoken.q`）**：2017 年 `Faketoken.q` 通过群发短信附带诱导“下载查看图片”的链接传播（图标设计为图片样式）。用户安装后，经过服务器端混淆的一阶段 Dropper（`Trojan-Banker.AndroidOS.Fyec.az`）在运行后解密并加载加密的 `.dat` 核心功能模块，随后立刻隐藏自身桌面快捷方式图标。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Kaspersky Securelist 2016 & 2017）】**
> * `Faketoken` 伪装成 `Adobe Flash Player`、`Yandex.Navigator` 等软件与游戏诱导安装；`Faketoken.q` 则借群发短信向用户发送“下载图片”的提示（`"a prompt to download some pictures"`）诱骗点击安装。

#### 阶段 2：循环刷新权限弹窗逼权、伪造系统更新与抄袭服务条款

* **行为序列与强迫交互**：
  1. **高频循环弹窗强迫授予设备管理与高危权限**：`Faketoken` 激活后立即冒充 `Yandex.Navigator` 等应用请求「设备管理员（Administrator）」权限；只要用户点击拒绝，木马便**不断反复刷新并重弹请求窗口**，迫使受害者最终同意。得手后，木马以同样不断重弹的强迫方式依次索要短信、文件、联系人、发短信、拨号权限以及「在其他应用上层显示（悬浮窗）」权限。
  2. **强抢默认短信应用权以拦截验证码**：在最后准备步骤中，`Faketoken` 请求成为系统「默认短信应用（Default SMS application）」，借此在较新版本 Android 上静默窃取短信。由于木马接管发信接口在部分机型上报错，用户一旦手动改回原短信应用，木马会立刻再次循环弹窗逼抢默认短信权。
  3. **延迟 1 分钟假 `Google Service` 弹窗与条款伪装（关联 `BankBot 6e2efaf4` 实证）**：在本地 `BankBot` 实样中，游戏启动后由 `AlarM` 广播接收器与 `MyIntentService` 后台睡眠 **1 分钟**，随后弹出不可取消（`setCancelable(false)`）且仅有单一 `OK` 按钮的 `Main2Activity` 对话框，迫使点击进入系统无障碍设置页；并在跳转前后通过 `TYPE_SYSTEM_ALERT` 挂载半透明全屏 `Google service update` 进度遮罩压制用户操作，同时在无障碍列表说明中整段抄袭 Google 官方服务条款原文，将全屏窗口读取权限包装为“同意 Google 服务条款”。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Kaspersky Securelist 2016）】**
> * 若用户拒绝设备管理员权限请求，`Faketoken` 会持续反复刷新该权限申请窗口（`"repeatedly refreshes the window asking for these rights, which leaves the victim with little choice"`）；后续的短信、文件、通讯录、通话权限及被用户改回后的默认短信应用权限，均通过不断重弹窗口逼迫授权。
>
> **【关联本地实样 `BankBot` (`Jewels Star Classic`, `6e2efaf4`) 实测诱骗原话】**
> * 不可取消引导弹窗（`Main2Activity`）：标题 `"Google Service"`，正文 `"For applications to work properly, enable Google Service!"`，唯一按钮 `"OK"`（Google 服务 / 为使应用正常工作，请启用 Google 服务！/ 确定）
> * 半透明全屏假更新浮层（`res/layout/floatingview.xml`）：`"Google service update"` / `"Wait..."`（Google 服务更新 / 请稍候……）
> * 抄袭 Google 官方服务条款充当系统无障碍服务描述（`android:description`）：`"The Services are provided by Google Inc. (“Google”), located at 1600 Amphitheatre Parkway, Mountain View, CA 94043, United States. By using our Services, you are agreeing to these terms. Please read them carefully..."`（服务由位于美国加州山景城的 Google Inc. 提供。使用我们的服务即表示您同意这些条款，请仔细阅读……）

![阶段 2 实景（本机实拍）：关联本地实样 BankBot（Jewels Star Classic，SHA-256 6e2efaf4f189）真机测试的前置权限请求、旧版系统兼容性弹窗及 Unity 消除游戏掩护界面](../../assets/samples/android/6e2efaf4f189_utg_storyboard.png)

#### 阶段 3：77 种语言通知钓鱼与逾两千款金融 / 打车应用瞬时覆盖窃卡

* **行为序列与强迫交互**：
  1. **应用快捷方式克隆与 77 国语言通知诱导**：`Faketoken` 从服务器下载包含 8 款社交、即时通讯与浏览器应用图标的压缩包，尝试删除旧快捷方式并重建指向原应用的快捷方式；随后下载涵盖 **77 种语言**的钓鱼短语库，匹配受害者系统语言展示钓鱼通知，点击后打开仿冒 **Gmail** 登录页，并直接覆盖原版 Gmail 与 **Google Play** 界面诱骗输入邮箱密码与银行卡信息。
  2. **2,249 款金融与出行支付应用瞬时配色覆盖**：木马从 C&C 拉取目标应用列表（卡巴斯基实测样本内含 **2,249 款**全球金融应用）和 HTML 模板；2017 年 `Faketoken.q` 则将覆盖重点扩至 **Android Pay**、**Google Play Store**、打车预约、机票酒店预订以及交通罚单缴费应用。后台进程一旦监测到上述目标应用启动，在数毫秒内渲染出与原应用主题配色完全一致的假覆盖层（部分未完成测试版本存在排版错位瑕疵），利用“服务必须绑定银行卡方可使用”的业务前提诱导受害者输入完整银行卡资料。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Kaspersky Securelist 2016 & 2017）】**
> * 木马依据设备系统语言从 77 种语言短语库调用不同钓鱼消息通知，诱导用户点击进入 Gmail 密码窃取页；当用户打开 Google Play、网银或强制绑卡才可使用服务的打车、订票与交通罚单应用时，即时用配色一致的仿冒界面替代原窗口，提示受害者输入其银行卡数据（`"prompting the victim to enter his or her bank card data"`）。

#### 阶段 4：短信 mTAN/OTP 截获、通话录音、防撤权与文件加密勒索

* **行为序列与强迫交互**：
  1. **短信验证码劫持与特定号码通话录音**：获取受害者银行卡信息后，攻击者利用木马的动态短信掩码拦截功能窃取银行发送的 mTAN/OTP 交易验证码并转发至 C&C 完成盗刷。`Faketoken.q` 更增加了通话监听机制，在受害者拨打或接听指定电话号码时后台自动录音并在通话结束后回传服务器。
  2. **无障碍自动确认与防撤权回环（关联 `BankBot 6e2efaf4` 实证）**：在集成无障碍服务的本地 `BankBot` 实样中，`MyAccessibilityService` 获权后即在 `onServiceConnected` 释放内置 `assets/app.apk` 至 `/Download/app.apk` 诱导/自动安装二阶段载荷，同时在 `onAccessibilityEvent` 中监听 `com.android.settings:id/main_content`，自动点击 `android:id/button1` 确认弹窗开关并连续派发 3 次 `performGlobalAction(1)`（返回键）阻止用户退出设置页或撤销权限。
  3. **全设备远控与 `.cat` 文件加密勒索**：`Faketoken` 支持 C&C 下发锁屏勒索、向所有联系人或指定列表群发短信、下载安装任意文件、卸载指定应用以及通过钓鱼 HTML 页面内置接口直接触发**恢复出厂设置（Reset to factory settings）**；部分变种收到加密指令后遍历外置存储中 **89 种扩展名**的多媒体与文档文件，采用 C&C 下发的密钥与 IV 进行 AES 加密并统一改名为 `.cat` 后缀实施敲诈。
* **真实诱骗原话 / 界面文案**：原文未披露锁屏或加密勒索界面的具体赎金文案。

---

### 真实样本静态逆向与代码对抗特征

* **`Faketoken` & `Faketoken.q` 技术机制特征（Kaspersky 披露）**：
  * **双阶段混淆投递（`Faketoken.q`）**：由服务端加壳混淆的 Dropper（`Trojan-Banker.AndroidOS.Fyec.az`）在运行时解密加载加密的 `.dat` 核心载荷，规避静态特征匹配。
  * **HTML 覆盖模板原生接口桥接**：来自 C&C 的 HTML 钓鱼页不仅用于窃取账密与银行卡数据，还可通过调用恶意应用暴露的原生方法读取设备信息（含 Gmail 账户地址）甚至直接执行恢复出厂设置。
  * **文件加密机制**：遍历设备外置存储与存储卡上预设的 **89 种**文件扩展名（涵盖照片、音乐、视频与文档），从 C&C 获取对称密钥与初始向量（IV）执行 AES 加密，并将受感染文件重命名为 `.cat`。
* **关联本地 `BankBot` 实样（`Jewels Star Classic` / `com.mygamejewelsclassic.app` / `6e2efaf4f1895d64`）静态逆向代码特征**：
  * **单字节 XOR 字符串混淆**：仅声明 10 项权限且未加壳（1 DEX 约 2.80 MB），关键字符串通过 `c.H`（使用 `'|'`/`'}'` 交替异或）与 `n.ALLATORIxDEMO`（使用 `0x09`/`0x13` 交替异或）混淆，解密还原出 `'android.settings.ACCESSIBILITY_SETTINGS'`、`'For applications to work properly, enable Google Service!'`、`'Google Service'`、`'/Download/app.apk'`、`'com.w8fjgwopjmv.ngfes.app'`、`'com.android.settings:id/main_content'` 与 `'android:id/button1'`。
  * **全屏假更新悬浮遮罩**：`MainActivity` 与 `HUD` 服务分别以 `WindowManager.addView(res/layout/floatingview.xml, TYPE_SYSTEM_ALERT=2003, alpha=0.75)` 在跳往设置页前后叠加显示 `Google service update` + `ProgressBar` + `Wait...` 遮蔽真实设置操作。
  * **无障碍配置与防撤权逻辑**：`res/xml/accessibility_service_config.xml` 设置 `accessibilityEventTypes="typeAllMask"`、`canRetrieveWindowContent="true"`、`settingsActivity="com.moba11y.basicaccessibilityservice.SettingsActivity"`，引用 `@string/aa`（整段 Google 服务条款原文）；`MyAccessibilityService.onServiceConnected` 将事件掩码设为 `-1`（`flags=91`），并在 `onAccessibilityEvent` 中自动点击 `android:id/button1` 及连续执行 3 次 `performGlobalAction(1)` 阻挠撤权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The banker that encrypted files - Kaspersky Securelist](https://securelist.com/the-banker-that-encrypted-files/76913)
  * [Booking a Taxi for Faketoken - Kaspersky Securelist](https://securelist.com/booking-a-taxi-for-faketoken/81457)
* **真实下载样本**：
  * **BankBot (`Jewels Star Classic` / `com.mygamejewelsclassic.app`)**：SHA-256：`6e2efaf4f1895d6468e8b628ce20b361635094ee39f2451689b2ef5e36c6e8ea` ｜ 本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BankBot_6e2efaf4f1895d64.apk`
