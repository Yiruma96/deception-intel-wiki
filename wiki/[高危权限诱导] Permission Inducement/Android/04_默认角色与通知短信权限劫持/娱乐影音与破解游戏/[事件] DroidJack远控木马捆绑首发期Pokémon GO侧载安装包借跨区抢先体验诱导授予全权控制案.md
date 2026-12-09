# [事件] DroidJack远控木马捆绑首发期Pokémon GO侧载安装包借跨区抢先体验诱导授予全权控制案

* **攻击类型**：高危权限诱导 / 商业远控木马（RAT）重打包侧载与一次性敏感权限全权授予诱导
* **活跃时间与地区**：2016 年 7 月 7 日 09:19:27 UTC（距 `Pokémon GO` 于 2016 年 7 月 4 日在澳大利亚与新西兰首发不足 72 小时，7 月 6 日登陆美国；恶意 APK 被上传至恶意文件库，虽当时暂未在野大规模捕获活跃分发流，但 C2 域名解析至土耳其 IP `88.233.178.130`，典型面向尚未开服地区的全球玩家群体）；关联本地在野仿冒政务实样 `AgenziaEntrate`（`21d178e0`）首次捕获于 2023 年 3 月 27 日 · 全球范围 / 意大利
* **涉事软件与样本**：
  * **后门游戏包裹体**：伪装应用名 `Pokémon GO`，植入商业 Android 远控套件 `DroidJack`（又名 `SandroRAT`），新增恶意类/包 `a`、`b`、`net.droidjack.server`；恶意 APK SHA-256：`15db22fd7d961f4d4bd96052024d353b3ff4bd135835d2644d94d74c925af3c4`、MD5：`d350cc8222792097317608ea95b283a8`（对照正版 APK SHA-256：`8bf2b0865bef06906cd854492dece202482c04ce9c5e881e02d2b6235661ab67`）；硬编码动态 DNS C2 `pokemon.no-ip.org`（TCP/UDP 端口 `1337`，解析 IP `88.233.178.130`）。
  * **关联本地在野实样（`DroidJack / SandroRAT` 意大利政务仿冒变体）**：伪装应用名 `AgenziaEntrate`（原始交付文件名 `infofs.apk`，文件大小 `260,479` 字节），包名 `net.droidjack.server`，签名证书 `META-INF/CERT.RSA`（复用测试证书 `lorenz@londatiga.net, Bandung, ID`），实测声明 23 项高危权限（无 `BIND_ACCESSIBILITY_SERVICE` 声明），SHA-256 `21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337`（本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/DroidJack_(SandroRAT)_21d178e0688a_21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/DroidJack_(SandroRAT)_21d178e0688af591.apk`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（借热门手游分区分批上架时间差与侧载教程引流）

* **行为序列与强迫交互**：
  1. 2016 年 7 月 4 日，任天堂授权的 AR 手游 `Pokémon GO` 率先在澳大利亚与新西兰上架，7 月 6 日在美国开放下载，其余国家与地区玩家在官方应用商店内无法搜到正版安装包。
  2. 面对全球玩家的抢先体验需求，多家主流媒体与科技网站相继刊发从第三方来源下载 APK 并“侧载（side-loading）”的安装教程；攻击者在官方首发不到 72 小时内，将商业远控木马 `DroidJack`（`SandroRAT`）重打包注入 `Pokémon GO` 安装包并上传至第三方文件库，借势分流搜索“跨区直装包”的玩家。
  3. 在同类家族的在野延伸变体（本地实样 `21d178e0`）中，攻击者则伪装为意大利国家税务局 `AgenziaEntrate`（原始文件名 `infofs.apk`），借助官方税务机构名义诱导用户下载侧载。
* **真实诱骗原话 / 界面文案**：

> **【公开媒体刊载的 Android 侧载拆盾指引原文（被攻击者借势利用的引流语境）】**
> * `"To install an APK directly you'll first have to tell your Android device to accept side-loaded apps. This can usually be done by visiting Settings, clicking into the Security area, and then enabling the "unknown sources" checkbox."`（要直接安装 APK，您首先必须让 Android 设备接受侧载应用。通常可通过进入“设置”，点击“安全”区域，然后勾选启用“未知来源”复选框来完成。）

*(注：Proofpoint 报告未记录特定第三方分发网站本身的宣传原话。)*

#### 阶段 2：诱导进入与拆盾侧载（开启“未知来源”完成安装）

* **行为序列与强迫交互**：
  1. 受害玩家按照网络流传的侧载步骤进入系统设置 `Settings -> Security`，主动勾选启用 `"unknown sources"`（允许未知来源应用）复选框，解除 Android 系统对非官方商店安装包的防护拦截。
  2. 玩家执行下载后的篡改版 `Pokémon GO` APK（SHA-256 `15db22fd...`）完成安装。由于包裹体保留了原版游戏的图标、名称与界面资源，用户在安装过程中难以察觉其已混入远控后门。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段安装器自定义话术。

#### 阶段 3：端内强迫交互与高危权限批量授权

* **行为序列与强迫交互**：
  1. **游戏壳掩护下的权限越权膨胀（`Pokémon GO` 后门版）**：正版 `Pokémon GO` 仅请求拍照/录像、网络及 GPS 精确定位、读写 SD 卡、查找/使用设备账号、完全网络访问、查看网络连接、蓝牙配对、控制震动与防休眠等常规权限（见下第一张图）。而植入 `DroidJack` 的后门版则在权限清单中额外塞入了十余项与 AR 手游毫无关联的敏感监控权限，包括：**直接拨打电话（附橙色资费警示）、读取手机状态与身份、编辑/读取/接收/发送短信或彩信（附资费警示）、录音、修改/读取通讯录、读取/写入通话记录、读取网页书签与浏览历史**（见下第二张图）。急于试玩的玩家在安装或首次启动授权界面一次性点击批准全部权限。
  2. **政务仿冒实样全盘权限索取（`21d178e0` / `AgenziaEntrate`）**：模拟器动态实测显示，该实样启动即弹出标题为 `"Choose what to allow AgenziaEntrate to access"` 的系统级权限勾选列表，将 `SMS`、`Microphone`、`Files and media`、`Phone`、`Location`、`Camera`、`Contacts`、`Call logs` 全部开关默认置于开启状态，诱导用户点击右下角 `Continue` 一次性放行全套隐私权限（见下第三张图）。
* **真实诱骗原话 / 界面文案**：

> **【篡改版 Pokémon GO 越权清单与 DroidJack 实样运行时权限页原话】**
> * 后门版 `Pokémon GO` 新增高危权限描述：`"directly call phone numbers (this may cost you money)"`（直接拨打电话，可能产生费用）、`"read phone status and identity"`（读取手机状态和身份）、`"edit your text messages (SMS or MMS)"` / `"read your text messages (SMS or MMS)"` / `"receive text messages (SMS)"` / `"send SMS messages (this may cost you money)"`（编辑、读取、接收及发送短信/彩信）、`"record audio"`（录制音频）、`"modify your contacts"` / `"read your contacts"`（修改及读取联系人）、`"read call log"` / `"write call log"`（读写通话记录）、`"read your Web bookmarks and history"`（读取网页书签与历史记录）
> * 在野实样 `AgenziaEntrate` 运行时权限页原文：`"Choose what to allow AgenziaEntrate to access"`（选择允许 `AgenziaEntrate` 访问的内容：SMS `send and view SMS messages`、Microphone `record audio`、Files and media、Phone `make and manage phone calls`、Location、Camera、Contacts、Call logs `read and write phone call log`；按钮 `Cancel` / `Continue`）

![阶段 3 实景对照（报告原图）：正版 Pokémon GO 仅请求相机、定位、SD卡存储、账号与网络等游戏常规权限](../../../../assets/report_screenshots/p1_perm/www-proofpoint-com-0b2dd52ff9_2e0ffb2f.png)

![阶段 3 实景（报告原图）：植入 DroidJack 后的 Pokémon GO 越权新增拨号、读写收发短信、录音、通讯录、通话记录与浏览器历史权限（红框标注部分）](../../../../assets/report_screenshots/p1_perm/www-proofpoint-com-0b2dd52ff9_e06ed326.png)

![阶段 3 实景（本机实拍）：DroidJack 仿意大利税务局实样（21d178e0）运行期弹出的全盘敏感权限授权界面，所有隐私开关默认开启](../../../../assets/samples/android/21d178e0688a_emu_step1.png)

#### 阶段 4：前台正常游戏掩护与后台全功能远程监控

* **行为序列与强迫交互**：
  1. 受害者完成安装并启动篡改版 `Pokémon GO` 后，前台正常渲染与官方正版完全一致的启动画面与游戏体验，使得受害者不会怀疑自己已安装恶意软件。
  2. 在后台，`DroidJack`（`SandroRAT`）控制模块向硬编码 C2 域名 `pokemon.no-ip.org` 的 TCP/UDP `1337` 端口发起回连（分析时解析为土耳其 IP `88.233.178.130`），赋予攻击者对受害手机近乎完全的控制能力——包括窃听与拦截短信验证码、远程录音拍照、窃取通话记录与联系人、实时追踪位置及获取浏览器历史；若该设备连接至企业网络，还可能进一步波及企业内网资源。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`Pokémon GO` 重打包对比逆向（Proofpoint）**：
  * 将恶意样本（`15db22fd7d961f4d4bd96052024d353b3ff4bd135835d2644d94d74c925af3c4`）与正版游戏 APK（`8bf2b0865bef06906cd854492dece202482c04ce9c5e881e02d2b6235661ab67`）反编译对比，发现攻击者向原包类目录额外注入了 `a`、`b` 与 `net.droidjack.server` 三个命名空间，并在配置中硬编码动态域名 `pokemon.no-ip.org` 及 `1337` 通信端口。
* **关联本地在野实样字节实证（`21d178e0` / `AgenziaEntrate`）**：
  * **身份背离与签名指纹**：APK 体积 `260,479` 字节，包名直接保留商业远控家族标志 `net.droidjack.server`，桌面显示名却设为意大利权威税务机构 `AgenziaEntrate`，签名证书 `META-INF/CERT.RSA` 指向印尼开发者测试证书（`lorenz@londatiga.net, Bandung, ID`），与政务机构毫无关联。
  * **无障碍零声明 + 23 项权限静默窃密**：实测 `classes.dex`（`545,008` 字节）未加壳，包内共 12 个条目；`AndroidManifest.xml` 未声明 `BIND_ACCESSIBILITY_SERVICE` 或 `AccessibilityService`（仅 DEX 中出现 `AccessibilityNodeInfo` 字符串），而是直接声明 23 项高危权限，覆盖 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`WRITE_CONTACTS`、`CAMERA`、`RECORD_AUDIO`、`READ_CALL_LOG`、`WRITE_CALL_LOG` 等，配合低 `targetSdk` 特性绕过无障碍行为审计直接实施远程窃密；包内静态未见明文 URL 字符串。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DroidJack Uses Side-Load: Backdoored Pokemon GO Android App Found](https://www.proofpoint.com/us/threat-insight/post/droidjack-uses-side-load-backdoored-pokemon-go-android-app)
* **真实下载样本**：
  * [MalwareBazaar 样本归档 (`21d178e0`)](https://bazaar.abuse.ch/sample/21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337/) · SHA-256：`21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/DroidJack_(SandroRAT)_21d178e0688a_21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/DroidJack_(SandroRAT)_21d178e0688af591.apk`
