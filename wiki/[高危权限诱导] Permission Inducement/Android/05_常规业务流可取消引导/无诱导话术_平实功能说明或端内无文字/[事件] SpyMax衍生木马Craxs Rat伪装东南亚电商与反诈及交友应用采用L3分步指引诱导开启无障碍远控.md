# [事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控

* **攻击类型**：Android 远控木马与银行欺诈（`CraxsRAT` / `SpyMax` 衍生家族；钓鱼站点与社交广告引流 + 伪装本地食品/电商/物流/反诈/交友 APK + 多语言分步引导开启无障碍服务 `AccessibilityService` + 激活设备管理器 `BIND_DEVICE_ADMIN` 与后台保活 + 屏幕/键盘/锁屏手势窃密及实时远程接管银行转账）
* **活跃时间与地区**：2024 年 5 月 – 7 月在马来西亚大规模爆发（东南亚与欧洲同步活跃，Group-IB 2024 年 6–7 月披露），在马来西亚共追踪逾 190 款同系列恶意样本；受害者设备主要集中于马来西亚吉隆坡（70.1%）、八打灵再也（10.3%）、赛城（4.3%）、莎阿南（3.4%）等 12 座城市，欺诈者操作设备同样高度集中于吉隆坡（70.2%）及新加坡（0.9%）；关联在野 `SpyMax` 同源构建实样持续活跃至 2026 年 11 月 16 日。
* **涉事软件与样本**：
  * **恶意家族**：`CraxsRAT`（衍生自 `SpyMax` / `SpyNote` 家族）
  * **伪装载体与包名特征**：假冒马来西亚及东南亚本地食品饮料、榴莲电商、配送物流、折扣优惠、反诈中心、交友软件与媒体播放器（如 `spymax`、`media player`、`AppName`、`null`）；报告披露 213 条样本包名呈现统一生成规律（以 `com.app.*`、`com.sca.*`、`com.she.*`、`com.shes.*`、`com.slhx.*`、`com.tnm.*`、`com.hbom.*`、`com.vhbom.*`、`com.kogm.*`、`com.ccmso.*`、`com.tcmso.*`、`com.cappcm.*`、`com.zokc.*`、`com.go.*`、`com.apcop.*` 等前缀叠加 `900k`/`1000k`/`2000k`/`3000k`/`5000k`/`9000k`/`10000k` 命名，具体包括 `com.app.offcialhgdurian500k`、`com.app.officialccdurian500k`、`com.song.durian700k`、`com.app.offcialburiancc`、`com.app.mtdelivverz900`、`com.app.hilldeliveryd900`、`com.apcop.hhiveliveryd900`、`com.tim.tdiscounts10000k`、`com.tim.newuser10000k`、`com.smwl.auxiliary64bit`、`com.vdd.weddebum900k`、`com.app.hzdeal499k`、`com.app.lonbumax900k`、`com.app.mgigogo900`、`com.app.dkuriankingo900k`、`com.vtec.wddvtzevy` 等）；本地实样包名包括 `package.name.suffix`、`cmf0.c3b5bm90zq.patch`（Base64 解码为 `rat.synote`）与 `yps.eton.application`
  * **签名证书**：本地实样覆盖长达 6 年复用的土耳其占位证书（`sahte@gmail.com, CN=Benim ismim, OU=Benim Firmam, O=Benim Firmam, L=Antan, ST=SANANE, C=rb`）、伊拉克构建证书（`arshad.alkaabi96@gmail.com, CN=arshad ali, OU=sector2, O=non, L=diwanea, ST=non, C=iq`）及泄露的 AOSP 测试签名（`android@android.com, CN=Android, O=Android, L=Mountain View`）
  * **C2 服务器**：马来西亚行动披露 C2 地址 `103.74.105[.]194:7002`（对应样本 `com.app.hilldeliveryd900`、`c421cc6149fbda52db8bc69bcf913cc2a7a842a1143abc477dd894975939b567`）与 `103.74.105[.]194:7003`（对应样本 `com.shes.maox3000k`、`97cf6752734816208ff03eea523825bcfc7270d52d8c5f0f02951236885e0403`）
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`（无障碍服务）、`BIND_DEVICE_ADMIN`（设备管理员防卸载与锁屏/擦除数据）、`SYSTEM_ALERT_WINDOW`（悬浮窗遮罩）、`READ_SMS` / `RECEIVE_SMS` / `SEND_SMS`、`READ_CONTACTS`、`READ_CALL_LOG`、`CAMERA`、`RECORD_AUDIO`、忽略电池优化与自启动、动态 DEX 加载与 `su` 提权
  * **关联本地实样 SHA-256 与样本总库路径**：
    1. `60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd`（`package.name.suffix` / `spymax`，2026-11-16 捕获）| `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_60003a3160ae_60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_60003a3160ae4fe9.apk`
    2. `0b16d4a647349dc1b67186b73b1f0f5937ccfc4c120f47ad37ec2ec80ca787d7`（`cmf0.c3b5bm90zq.patch` / `media player`）| `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_0b16d4a647349dc1.apk`
    3. `7c87a510ff43866ba135c3ab6623b1fab5d6924d6238daafc68276eda8c55bf6`（`yps.eton.application` / `AppName`）| `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_7c87a510ff43866b.apk`
    4. `ed96bc775074cb74426d061a9ec4cb5d0078c1077d229c702fa5da9a1f4febae`（`yps.eton.application` / `null`）| `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_ed96bc775074cb74.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿电商/食品品牌钓鱼站与社交广告诱骗下载侧载 APK

* **行为序列与强迫交互**：
  1. 在 2024 年 5 月马来西亚银行欺诈实案中，受害者通过社交广告或推广链接访问了一个高度仿冒当地知名合法食品品牌的钓鱼网站，在网站下单或准备付款流程中被要求下载安装专属 Android 客户端 APK。
  2. 同一运动在马来西亚扩展至零售服务、基础设施、食品饮料（如大量仿冒榴莲商家 `durian`）、配送物流（`delivery`）及优惠折扣（`tdiscounts`）等面向消费者的本地品牌；在其他地区变体中亦常伪装成新加坡购物优惠、反诈中心或交友应用，诱导受害者从第三方站点侧载安装。
* **真实诱骗原话 / 界面文案**：

> **【原文披露诱骗借口】**
> * `"The threat actors would then request the user to download fake Android apps in the pretense of making a payment or making an order."`（“随后，威胁行为者会以完成付款或下单为借口，要求用户下载虚假的 Android 应用程序。”）

#### 阶段 2：多语言分步指引与透明零文案直跳诱导开启无障碍服务

* **行为序列与强迫交互**：
  1. 虚假应用安装并启动后，先通过系统运行时权限批复页或高仿引导界面集中索取短信、通话记录、通讯录、文件与媒体、相机、麦克风、位置及电话权限（本地实样 `60003a31`、`7c87a510` 与 `ed96bc77` 实测均在冷启动阶段展示全选开启的权限复核清单）。
  2. 随后恶意应用通过多语言定制对话框与分步图文指引（或如 `0b16d4a6` / `ed96bc77` 等透明空入口配置位掩码直跳模式），诱导甚至循环强制将受害者跳转至 Android 系统 `Accessibility`（无障碍）设置列表，促使受害者手动开启对应服务的完全控制权。
  3. 为降低系统列表排查可疑度，部分变体在无障碍服务列表中刻意省略 `android:description`，甚至直接将桌面应用名与无障碍服务名双双硬编码为泛化的 `Service`、`AppName` 或字面量 `null`（如 `ed96bc77`）。
* **真实诱骗原话 / 界面文案**：

> **【本地实样 `60003a31` 与 `ed96bc77` 权限批量授权界面实录】**
> * `"Choose what to allow spymax to access: SMS / Call logs / Contacts / Files and media / Camera / Microphone / Location / Phone"`（“选择允许 spymax 访问的内容：短信 / 通话记录 / 联系人 / 文件和媒体 / 相机 / 麦克风 / 位置 / 电话”）
> * `"Choose what to allow null to access: Camera / Files and media / Call logs / SMS / Contacts / Microphone / Phone / Location"`（“选择允许 null 访问的内容：相机 / 文件和媒体 / 通话记录 / 短信 / 联系人 / 麦克风 / 电话 / 位置”）

![阶段 2 实景（本机实拍）：SpyMax 实样 60003a31（spymax）启动后弹出全选开关的敏感权限授权清单](../../../../assets/samples/android/60003a3160ae_emu_step1.png)

![阶段 2 实景（本机实拍）：SpyMax 实样 ed96bc77 将应用名硬编码为字面量 null 申请全量敏感权限](../../../../assets/samples/android/ed96bc775074_utg_storyboard.png)

![阶段 2 实景（本机实拍）：SpyMax 实样 7c87a510 在权限复核后展示兼容警告并引导进入应用信息与设置流转](../../../../assets/samples/android/7c87a510ff43_utg_storyboard.png)

#### 阶段 3：激活设备管理器（`BIND_DEVICE_ADMIN`）、适配厂商保活与防卸载锁定

* **行为序列与强迫交互**：
  1. 在获得无障碍控制能力前后，木马依据内置配置位串或位掩码（如 `@string/gp="10010"`）触发系统 `Activate device admin app?` 设备管理器激活页，申请清除全部设备数据、修改锁屏密码、设置密码规则、监控解锁尝试、锁定屏幕与禁用相机等高危管理员权限，并常将 `EXTRA_ADD_EXPLANATION` 留空以减少风险提示信息量。
  2. 针对主流手机厂商系统，木马自动放行后台自启动与忽略电池优化限制，并禁用自身桌面图标以隐藏入口，同时利用透明悬浮窗或全屏黑屏遮罩掩盖后台静默安装内嵌二阶段载荷 APK 或权限自授操作。
* **真实诱骗原话 / 界面文案**：

> **【本地实样 `0b16d4a6`（`media player`）设备管理器激活页面实录】**
> * `"Activate device admin app? Activating this admin app will allow the app media player to perform the following operations: Erase all data / Change the screen lock / Set password rules / Monitor screen unlock attempts / Lock the screen / Set screen lock password expiration / Set storage encryption / Disable cameras"`（“激活设备管理应用吗？激活此管理应用将允许 media player 执行以下操作：清除所有数据 / 更改屏幕锁定 / 设置密码规则 / 监控屏幕解锁尝试 / 锁定屏幕 / 设置锁屏密码过期时间 / 设置存储加密 / 禁用相机”）

![阶段 3 实景（本机实拍）：SpyMax 实样 0b16d4a6（media player）弹出设备管理器高危授权页并诱导点击激活](../../../../assets/samples/android/0b16d4a64734_utg_storyboard.png)

#### 阶段 4：窃取锁屏手势与银行凭据，20 分钟内远程亮屏解锁完成资金盗刷

* **行为序列与强迫交互**：
  1. 获权后，CraxsRAT 通过无障碍服务与间谍模块持续执行键盘记录、屏幕内容捕获、摄像头与通话录音，获取受害者锁屏解锁手势/PIN 码及手机银行登录凭据。
  2. 在 Group-IB 披露的 2024 年 5 月马来西亚银行实案中，受害者下载虚假应用仅约 **5 分钟** 后登录凭据即遭窃取；安装后 **20 分钟内**，位于吉隆坡等地的欺诈者即通过远控通道远程点亮并解锁受害者手机，利用 `VirtualDisplay`、`MediaProjection` 与手势模拟直接操控受害者手机银行应用完成未授权资金转出。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体交互话术（木马在后台静默窃取凭据并远程操控银行应用转账）。

---


![阶段 2 实景（本机实拍）：CraxsRAT 实样 18f4cc720254 仿冒 Google Play 弹窗诱导开启悬浮窗授权](../../../../assets/samples/android/18f4cc720254_emu_step1.png)

![阶段 2 实景（本机实拍）：SpyMax 实样 ee7cc851be4c 深色仿更新引导页 New update available](../../../../assets/samples/android/ee7cc851be4c_emu_step1.png)

![阶段 2 实景（本机实拍）：SpyMax 实样 8b48c12522aa 一次性索取 8 类运行时隐私权限并静默驻留后台](../../../../assets/samples/android/8b48c12522aa_utg_storyboard.png)

### 真实样本静态逆向与代码对抗特征

* **本地实测 `SpyMax` 家族 4 份实样静态与动态对抗细节**：
  1. **跨越 6 年硬编码证书与默认包名复用（`60003a3160ae4fe9...`）**：2026-11-16 捕获的 `ready.apk`（35,324 字节，1 DEX 共 43,876 字节，TargetSDK 22）沿用默认占位包名 `package.name.suffix` 与显示名 `spymax`，签名证书与 2020 年同类构建完全一致（`sahte@gmail.com / CN=Benim ismim / ST=SANANE / C=rb`），Manifest 声明 28–29 项权限并包含 `DexClassLoader` 动态加载原语与无 XML 描述的无障碍服务。
  2. **配置位掩码驱动透明启动与内嵌释出（`0b16d4a647349dc1...`）**：包名 `cmf0.c3b5bm90zq.patch`（`cmf0.c3b5bm90zq` 为 Base64 编码的 `rat.synote`），体积 790,838 字节（1 DEX 601,196 字节），使用 AOSP 测试证书；全部类名压缩为 `C1`–`C15`、`a/b/c`，入口使用 `Theme.Translucent.NoTitleBar` + `excludeFromRecents` 隐藏桌面交互，通过 `@string/gp="10010"` 位掩码控制冷启动直跳无障碍、设备管理员请求及隐藏图标，获权后自动安装内嵌二阶段 APK。
  3. **并发提权与占位符字符串还原（`7c87a510ff43866b...`）**：包名 `yps.eton.application`（显示名 `AppName`，伊拉克证书 `arshad.alkaabi96@gmail.com`），1 DEX 共 2,807,128 字节，Manifest 含无障碍、设备管理、悬浮窗与 `MediaProjection`；入口 Activity 启动后立即销毁，由后台线程按配置位串并发触发无障碍跳转、`EXTRA_ADD_EXPLANATION=BuildConfig.FLAVOR`（空串）设备管理器及 `su` Root 提权，无障碍服务在系统列表仅显示泛化 `Service`，关键字符串在运行期经 `String.replace` 将 `"spyandroid"` 占位符还原。
  4. **字面量 `null` 命名混淆与空布局入口（`ed96bc775074cb74...`）**：包名同为 `yps.eton.application`（827,174 字节，单 `classes.dex` 未加壳，伊拉克证书），将 `app_name` 与无障碍 `service_name` 均硬编码为字面量 `"null"` 且不声明 `android:description`，启动器 `M` 采用 `Theme.Translucent.NoTitleBar` 与空 `<x/>` 布局直跳无障碍设置页并监听 `password` 等敏感界面文本。
* **马来西亚 CraxsRAT 行动代表性 IOC 包名与 C2 锚点（Group-IB 原文共披露 213 条样本记录）**：
  * **C2 关联样本**：`com.app.hilldeliveryd900`（SHA-256 `c421cc6149fbda52db8bc69bcf913cc2a7a842a1143abc477dd894975939b567`，C2 `103.74.105[.]194:7002`）、`com.shes.maox3000k`（SHA-256 `97cf6752734816208ff03eea523825bcfc7270d52d8c5f0f02951236885e0403`，C2 `103.74.105[.]194:7003`）。
  * **同系列典型假冒包名簇**：`com.vdd.weddebum900k`（`775f7b2ce1861a3ef59f002ccaff76f5e864e2a7125d935281847e5fbf6b5c0b`）、`com.app.vmccc200ks`（`cf4e485ae895d0d65d2d4f051fb8cd577c7be162e53e178e1413e5682fd31a5f`）、`com.app.hzdeal499k`（`9f69baf63c0e3a062d5e2fef4c6c4e1f0c7aa4a86f71075803964b6c545a49cc`）、`com.app.mtdelivverz900`（`d528558a4eee6bcda9f7aadf12112e4fac1f5504e2368b4d347720f634f1d174`）、`com.app.lonbumax900k`（`01aaa4c4e837e2dfd217e8b76e36adf36df9fa574ba6b842e9e437f1c78510c4`）、`com.zokc.sonkz2000k`（`b4269746bc4047ac5649b77dcb1a391b3e6669bbe25118806dae92f07a375900`）、`com.app.offcialhgdurian500k`（`1ca6eaa3a42856e3a566d35186f3c58a1cc7c663fd7483d8bf26016212de0ccb`）、`com.song.durian700k`（`a9323329be67b70cf8a6deef034266f2ddb636554ec7ab15c95f5cfcbfc0fc54`）、`com.smwl.auxiliary64bit`（`7009772a25f53c1c7380d7ee55485985295b9b97efcd99692695238f3238d17f`）、`com.tim.tdiscounts10000k`（`3afa63f405cfed157a9855bc89538e7defc04bb9312a9830f4cf06ee6db4bbbf`）、`com.tim.newuser10000k`（`c0844ca8059ca3d8e5a749ae2913a06839ef6caf88348238640182e15b5ff5e8`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Craxs Rat, the master tool behind fake app scams and banking fraud | Group-IB Blog](https://www.group-ib.com/blog/craxs-rat-malware)
  * [CraxsRAT: Android Remote Access malware strikes in Malaysia | Group-IB Blog](https://www.group-ib.com/blog/craxs-rat-malaysia)
* **真实下载样本**：
  * `SpyMax_60003a3160ae`（`package.name.suffix` / `spymax`）| SHA-256：`60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_60003a3160ae_60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_60003a3160ae4fe9.apk`
  * `SpyMax_0b16d4a64734`（`cmf0.c3b5bm90zq.patch` / `media player`）| SHA-256：`0b16d4a647349dc1b67186b73b1f0f5937ccfc4c120f47ad37ec2ec80ca787d7` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_0b16d4a647349dc1.apk`
  * `SpyMax_7c87a510ff43`（`yps.eton.application` / `AppName`）| SHA-256：`7c87a510ff43866ba135c3ab6623b1fab5d6924d6238daafc68276eda8c55bf6` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_7c87a510ff43866b.apk`
  * `SpyMax_ed96bc775074`（`yps.eton.application` / `null`）| SHA-256：`ed96bc775074cb74426d061a9ec4cb5d0078c1077d229c702fa5da9a1f4febae` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_ed96bc775074cb74.apk`
* MalwareBazaar 捕获 `SpyNote` 实样：SHA-256 `fb66eb769214cbfa179ad5ef967666df63c78c69464d99a125d911e11d13cfe3`，归档路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote-WeChatMasq_fb66eb769214_fb66eb769214cbfa179ad5ef967666df63c78c69464d99a125d911e11d13cfe3.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote-WeChatMasq_fb66eb769214cbfa.apk`
* MalwareBazaar 捕获 `CraxsRAT`（`ready.apk` / `red.mountains.partner`）实样：SHA-256 `18f4cc720254371ff8096ef0d32939a362148359421cd2c1ba8bd0414c532140`，归档路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/CraxsRAT_18f4cc720254_18f4cc720254371ff8096ef0d32939a362148359421cd2c1ba8bd0414c532140.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/CraxsRAT_18f4cc720254371f.apk`
* 本地归档 `SpyMax`（`corona live 1.1`）实样：SHA-256 `8b48c12522aad0a2125e71a08403e1c6590295de30a12b97e9c2404caba03d69`，归档路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_8b48c12522aad0a2.apk`
* 本地归档 `SpyMax`（`fotos`）实样：SHA-256 `ee7cc851be4cad81c90ea41ee57aab88f9aa07ab2ec36c1c5c22ce771b9e6aae`，归档路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_ee7cc851be4c_ee7cc851be4cad81c90ea41ee57aab88f9aa07ab2ec36c1c5c22ce771b9e6aae.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_ee7cc851be4cad81.apk`
