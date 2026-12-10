# [事件] Group-IB深度披露GoldFactory亚太欺诈矩阵（2025-12）：篡改银行App、Gigaflower新变种与跨端收割链

* **攻击类型**：手机银行木马矩阵与高危权限诱导（语音诱骗 Vishing / 短信钓鱼 Smishing + 仿冒政务与 Google Play 页面诱导侧载 + 一阶段远控木马投放 + 二阶段重打包篡改银行 App 运行时 Hook 绕过完整性校验 + `AccessibilityService` 无障碍接管与 WebRTC 实时屏幕流控制）
* **活跃时间与地区**：2024 年 2 月首次揭露团伙活动；本轮篡改银行应用行动始于 2024 年 10 月（泰国首现），2024 年末至 2025 年初扩展至越南，2025 年中起在印度尼西亚出现感染激增，报告披露于 2025 年 12 月 3 日 · 亚太地区（主要针对印度尼西亚、越南、泰国） · 已发现 **27 款**被注入恶意功能的正版银行应用、共计 **30 家**受影响金融机构（多数位于印尼）；识别超过 **300 个**篡改银行应用独立样本（在印尼造成约 **2,200 例**感染）以及超过 **3,000 个**相关恶意样本（共导致亚太地区超过 **11,000 例**真实设备感染）
* **涉事软件与样本**：
  * **威胁团伙**：GoldFactory
  * **仿冒政务与公共服务品牌**：越南国家电力公司（EVN）、越南省级卫生厅（Department of Health）、越南国家公共服务门户（National Public Service Portal）、越南公安部（Ministry of Public Security）；印度尼西亚人口与民事登记局（Disdukcapil）及其数字身份证应用 `IKD Kependudukan`（“Identitas Kependudukan Digital” / Digital KTP）
  * **一阶段投放器与远控木马**：`Gigabud`、`Remo`、`MMRat`、新变种 `Gigaflower`（含约 48 条 C2 指令的预发布测试版）
  * **二阶段篡改银行应用家族**：`FriHook`（注入 Frida gadget `libfy.so`）、`SkyHook`（注入 DobbyHook `libdobbyhook.so`）、`PineHook`（基于 Pine ART 方法 Hook 框架）
  * **重叠代码与 IPC 组件**：`com.cx.utils.FloatWindowUtils`（Gigabud 与 Remo 共享悬浮窗工具包）、Gigabud AIDL 服务 `com.fg.test.B`
  * **网络基础设施与 C2**：开放目录与钓鱼/分发域名 `ykkadm[.]icu`、`ynsftkg[.]top`、`dgpyynxzb[.]com`、`b-ty[.]com`、`www.vvpolo[.]top`、`baknx[.]xyz`、`nxbcak[.]xyz`、`zoyee[.]cn`、`evnspccskh[.]com`；Amazon S3 存储桶与二次对象存储服务器；C2 IP `47.236.246[.]131`、`47.237.9[.]119`、`13.214.19[.]168`、`18.140.4[.]4`
  * **高危权限**：`AccessibilityService`（无障碍服务，用于击键记录、读取 UI 布局与模拟手势点击）、`READ_SMS`（读取并窃取短信）、悬浮窗权限、相机与存储权限、关闭电池优化（Battery Optimization 豁免）、屏幕录制 / WebRTC 实时投屏权限
  * **SHA-256 哈希**：
    * `d3752e85216f46b76aaf3bc3f219b6bf7745fe0195076e991cf29dcc65f09723`（Remo）
    * `4b6211de6a9b8b780537f4d0dcac7f5ba29af597b4b416d7ad40dbd5e6d3e360`（Gigabud）
    * `d75ca4b69e3ad9a6f2f4168f5713a049c310fee62ee0bba037ba4c24174d25c4`（Gigaflower）
    * `d47246c9bd4961f692cef6e3d8cdc5aa5f64e16946104cc9c194eb47077fd897`（PineHook）
    * `0de69fad50b9e0800ba0120fe2b2f7ebb414e1ae335149a77dae3544b0a46139`（SkyHook）
    * `68fb18d67bb2314ff70a0fb42e05c40463cceb9657c62682179e62809429ad99`（SkyHook）
    * `9ada0f54f0eaa0349c63759172848fcb1dd123d892ece8d74002f96d6f095a43`（SkyHook）
    * `4eb7a289af4ea7c65c4926e4b5e2c9ec3fb4d0b9cc425f704b7d1634c23a03a9`（SkyHook）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与跨端引流（电话语音诱骗、即时通讯建联与 iOS 转 Android 诱导）

* **行为序列与强迫交互**：
  1. 攻击者通过即时通讯应用初步建联后转为语音通话（VoIP/电话）进行一对一指令引导（Group-IB 遥测在部分受害设备恶意应用启动初期同步检测到活跃 VoIP 通话信号）。
  2. **跨端平台转移策略**：针对使用 iOS 设备的目标，GoldFactory 不再像早期行动那样部署定制 iOS 木马，而是直接指示受害者向家人或亲属借用一部 Android 手机来继续操作，以此规避 iOS 平台的严格安全审查。
  3. **案例 1（越南 EVN 电力员工冒充）**：诈骗分子致电受害者，谎称其电费逾期未缴，要求受害者在越南常用聊天应用 Zalo 上添加诈骗分子好友以接收手机应用下载指引，并威胁若不按指示安装应用并绑定账户，将立即切断其电力供应，利用紧迫感与断电恐惧迫使受害者服从。
  4. **案例 2（越南卫生厅食品经营者冒充）**：诈骗分子冒充省级卫生厅官员致电餐饮与食品企业主，要求添加 Zalo 好友，宣称卫生厅检查组即将上门开展食品安全与卫生合规监督检查；随后通过 Zalo 发送伪造的公文、成立城市食品经营场所检查监督小组的虚假通知与决定，并精细复制官方公文格式、印章与签名以增强可信度。
  5. **案例 3（印度尼西亚 Disdukcapil 数字身份证冒充）**：诈骗分子利用公众对印尼数字身份证（Digital KTP）推广的认知，致电受害者冒充人口与民事登记局（Disdukcapil）代表，声称所有公民必须立即将实体身份证升级为“Digital KTP”，并反复强调该升级具有强制性，敦促受害者立即完成手续以免遭受行政处罚。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 冒充越南 EVN 员工：电费已逾期，需在 Zalo 添加联系以获取应用下载指引；若未按指示安装应用并关联账户，电力服务将被立即暂停。
> * 冒充越南省级卫生厅官员：卫生厅检查组即将赴店开展食品安全与卫生合规检查，并通过 Zalo 发送伪造的“成立城市食品经营场所检查监督小组”官方公告与决定文件。
> * 冒充印尼人口与民事登记局（Disdukcapil）人员：所有公民必须立即将实体身份证升级为 `"Digital KTP"`，该升级为强制要求，须立即下载名为 `"IKD Kependudukan"` 的官方注册工具以免受到行政处罚。
> * 针对 iOS 受害者：指示其向家庭成员或亲属借用一台 Android 设备以继续完成后续流程。

#### 阶段 2：诱导进入与侧载（仿冒 Google Play 页面与外部 APK 托管分发）

* **行为序列与强迫交互**：
  1. 引导受害者访问高仿 Google Play 商店页面或仿冒政府机构官网（如假冒 EVN Google Play 页面、假冒卫生厅网站、假冒“Identitas Kependudukan Digital”页面）。
  2. 在印尼 Digital KTP 骗局中，当受害者尝试通过官方 Google Play 商店安装或页面提示“不兼容”（`"incompatible"`）时，立即将其重定向至外部恶意网站直接侧载（sideload）恶意 APK。
  3. 上述恶意安装包实际托管于攻击者控制的开放目录域名（如 `ykkadm[.]icu`、`dgpyynxzb[.]com`）或 Amazon S3 存储桶与二次对象存储服务器中，分发的一阶段载荷为 `Gigabud`、`Remo`、`MMRat` 或 `Gigaflower`。
* **真实诱骗原话 / 界面文案**：

> **【假冒商店/政府网页提示（原文描述）】**
> * 当官方渠道安装受阻时页面提示应用 `"incompatible"`（不兼容），随即跳转至外部仿冒网站引导下载 `"IKD Kependudukan"` 等侧载 APK 安装包。

#### 阶段 3：端内强迫交互、高危权限授权与虚假验证界面收割

* **行为序列与强迫交互**：
  1. 一阶段木马 APK 下载并安装启动后，立即弹窗催促受害者开启设备上的全部必要权限，包括 `AccessibilityService`（无障碍服务）、`READ_SMS`、相机、存储权限及关闭电池优化。
  2. 远程操作员通过持续电话/VoIP 指导，配合端内高仿银行或政府风格的定制诱骗界面（`Activity Screens`），在取得相机、存储与无障碍权限后，以“验证”（`"verification"`）或“安全检查”（`"security checks"`）为借口，弹出虚假系统更新/安装窗、虚假应用登录密码窗、虚假 PIN 解锁窗、虚假指纹窗及虚假人脸识别窗，诱导受害者主动拍摄身份证件正反面照片、填写完整个人身份信息以及输入银行登录密码与锁屏 PIN。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术与虚假界面借口】**
> * 伪造政府与银行验证界面以 `"verification"`（验证）与 `"security checks"`（安全检查）为名，要求受害者逐步拍摄身份证件照片、提交完整个人信息及输入一次性验证码（OTP）。
> * 端内预设欺骗性弹窗类型（源自 Gigaflower 指令表）：虚假应用登录密码窗口（Fake application login password window）、虚假 PIN 解锁窗口（Fake pin unlock window）、虚假系统安装/更新窗口（Fake system install/update window）、虚假指纹验证窗口（Fake fingerprint window）、虚假人脸识别窗口（Fake facial recognition window）。

#### 阶段 4：二阶段投放篡改银行 App（FriHook / SkyHook / PineHook）与反检测绕过

* **行为序列与强迫交互**：
  1. 在一阶段远控木马（`Gigabud`、`Remo`、`MMRat` 或 `Gigaflower`）落地并取得高危权限后，操作员通过同一套 S3 存储桶或开放目录基础设施向受害设备下发二阶段载荷——被直接注入恶意 Hook 模块的篡改版正版银行应用（`SkyHook`、`FriHook` 或 `PineHook`），并利用已获得的无障碍权限协助执行自动点击同意/安装流程。
  2. 篡改版银行应用在保留正版银行完整界面与业务功能的同时，恶意组件先于原版应用逻辑启动并执行多重反检测绕过：隐藏已启用无障碍服务的应用列表、阻止录屏/投屏检测（prevent screencast detection）、伪造 APK 发布证书签名、隐藏非官方安装来源（hide installation source），并实现自定义完整性令牌提供器以欺骗银行风控校验。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：跨进程协同、证件 OCR/QR 自动解析与 WebRTC 实时盗刷收割

* **行为序列与强迫交互**：
  1. `Gigabud` 通过 Android Binder/AIDL 跨进程服务与篡改银行应用或配套模块协同（支持自动点击同意、悬浮窗、通知确认及回传设备 Token、C2 地址、加密密钥、受害者用户名与银行卡号）。
  2. 新变种 `Gigaflower` 进一步内置基于 WebRTC 的低延迟实时投屏与远程操控链路，结合无障碍击键记录、`READ_SMS` 短信验证码拦截以及自动获取银行账户余额能力，在用户无感知状态下执行资产转移。
  3. 针对越南受害者，`Gigaflower` 还新增了内置文本识别（OCR）与越南身份证二维码（QR Code）扫描模块，直接从受害者上传的证件照片中自动提取身份证号、全名、出生日期、性别与住址，服务于后续开户洗钱或身份冒用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **`FriHook`（基于 Frida Gadget 的 ELF 依赖注入与完整性绕过）**：
   * 攻击者将 Frida Gadget（`libfy.so`）通过 ELF 依赖注入添加为原版银行应用原生库 `libdexprotector.so` 的依赖项，使 `libdexprotector.so` 加载时自动载入恶意动态库。
   * 恶意 Frida 脚本拦截 `getPackageInfo()` 函数，将重打包后用于签名的 Debug 证书信息篡改为原版合法发行证书签名，从而绕过基于签名的完整性校验。
   * 通过 Hook 底层函数 `fgets_unlocked` 篡改进程内存映射视图，剔除特定库条目并上报虚假内存权限，防止隐藏库在内存中被安全工具检出；同时提取校验 nonce 并回传攻击者服务器换取伪造完整性令牌。
2. **`SkyHook`（基于 DobbyHook 的原生文件重定向与控制流平坦化）**：
   * 修改 `AndroidManifest.xml` 注入自定义 `AppComponentFactory`，或修改/继承 `Application` 类，在原版应用任意组件创建之前抢先初始化恶意逻辑。
   * 存在携带额外恶意原生库 `libdobbyhook.so` 与不携带该库两种变体；携带变体将原始正版银行 APK 嵌入篡改包的 `/assets/hook/base.apk`（导致 APK 体积翻倍），运行时释放至 `/data/data/%APP_PACKAGE%/hook/base.apk`。
   * `libdobbyhook.so` 读取 `config.txt` 确定目标库名后，Hook `openat`、`newfstatat`、`readlink` 等文件操作函数并触发信号处理器返回原始 `base.apk` 路径以绕过文件校验；大量调用方法采用控制流平坦化（Control Flow Flattening）混淆，字符串则使用独立密钥逐一 XOR 加密。
3. **`PineHook`（基于 Pine ART 方法 Hook 与文件句柄替换）**：
   * 为规避银行安全机制对 Frida/Dobby 的查杀，改用 ART 运行时 Java 方法 Hook 框架 Pine；启动后加载原生库拦截目标包对 `openat64`、`openat`、`open64`、`open` 及 `ZipFile_open` 的调用，一旦检测到路径以 `/base.apk` 结尾即将其替换为 `/lib/arm64/libart64.so`，同时在 Java 层动态替换应用签名。
4. **`Gigabud` 跨进程 AIDL 通信接口（`com.fg.test.B`）**：
   * `Gigabud` 暴露 AIDL 服务 `com.fg.test.B`，在 `onTransact()` 中按以下事务码响应绑定应用：
     * 事务码 `1`：下发 `auto_click_agree`、`auto_click_float`、`auto_click_use`、`auto_notification` 指令驱动自动点击手势序列；
     * 事务码 `2`：返回 C2 分配的设备唯一 `token`；
     * 事务码 `3`：返回 C2 服务器地址；
     * 事务码 `4`：返回通信加密密钥；
     * 事务码 `5`：返回受害者用户名；
     * 事务码 `6`：返回受害者银行卡号。
5. **`Gigaflower`（Gigabud 下一代重构预发布版）C2 指令与 API 端点特征**：
   * 含约 48 条 C2 指令，核心包括：`1` 获取无障碍状态、`4` 获取 UI 布局数据、`6` 读取剪贴板粘贴文本、`7–9` 唤醒/解锁/锁屏、`10/12/14/15/16/18/19` 弹出各类伪造登录/PIN/系统安装更新/指纹/人脸弹窗、`20` 截屏、`28` 请求 `READ_SMS` 并窃取短信、`40–43/56–57/62–63` 滑动与点击、`50–54` 启停及信令交换 WebRTC 流、`60/69` 启停屏幕助手上传 UI 布局、`70–71` 开关遮罩层（Mask，测试中）、`86` 发送短信（测试中）、`87` 关闭电池优化、`110` 启动指定应用。
   * 核心 HTTP API 端点：`/fronted/createApps`（上传已安装应用列表）、`/fronted/createContacts`（上传通讯录）、`/fronted/createKeyboardInput`（上传输入文本）、`/fronted/createScreenPassword`（上传锁屏密码）、`/fronted/createScreenText`（上传全屏文本）、`/fronted/login`（上传伪造登录页提交的用户名、密码与 Device ID）、`/fronted/register`（上传设备信息）、`/fronted/updateUserInfo`（上传伪造页面采集的更多个人信息）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hook for Gold: Inside GoldFactory's Campaign That Turns Apps Into Goldmines - Group-IB](https://www.group-ib.com/blog/turning-apps-into-gold)
