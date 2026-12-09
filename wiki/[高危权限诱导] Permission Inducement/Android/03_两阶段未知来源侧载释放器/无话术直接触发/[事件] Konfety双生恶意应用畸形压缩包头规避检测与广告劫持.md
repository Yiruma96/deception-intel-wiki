# [事件] Konfety双生恶意应用畸形压缩包头规避检测与广告劫持

* **攻击类型**：高危权限诱导（双生应用包名冒用 / 畸形 ZIP 封装对抗 / 恶意广告跳转与浏览器通知劫持）
* **活跃时间与地区**：2024 年 7 月（HUMAN 首次披露）– 2025 年 7 月（Zimperium 披露回归变体） · 全球（2025 年变体针对欧盟地区移动设备实施地理围栏，非欧盟流量重定向至 `google.com`）
  * **规模指标**：2024 年峰值在 Google Play 关联超 **250 款**同名诱饵应用（每款平均约 10,000 次下载），单日伪造程序化广告竞价请求峰值达 **100 亿次（10 billion/day）**。
* **涉事软件与样本**：
  * **恶意家族与手法**：`Konfety`（“Evil Twin 双生应用”模式，即官方商店合法/诱饵版与第三方渠道同包名恶意版并存）。
  * **滥用组件与正则表达式特征**：俄罗斯广告网络 `CaramelAds` SDK（被滥用于静默拉取广告、侧载附加 APK 及伪造设备类型）；内置正则匹配特征 `@injseq`。
  * **投放与 C2 通道**：恶意广告与第三方下载站点；C2 重定向端点 `hxxp://push.razkondronging.com/register?uid=XXXXXX`。
  * **样本哈希与 IOC 仓库**：`4d81aeb12c20131f7581ed9c00f1fdd8edb4e82ffe762959e0e32832ddf9ab7c`（SHA-256，见 Zimperium 实证图）；完整 IOC 清单归档于 `https://github.com/Zimperium/IOC/tree/master/2025-07-Konfety`。
  * **高危行为与权限机制**：畸形 ZIP 封装绕过解析、桌面图标与名称隐藏、加密资产动态加载隐藏 DEX、网络事件广播监听、系统浏览器拉起与通知授权劫持。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：双生应用包名伪装与恶意广告引流（接触与引流）

* **行为序列与强迫交互**：
  1. **构建“双生应用（Evil Twin）”身份映射**：早期行动中攻击者在 Google Play 上架超 250 款无害模板应用作为“诱饵双生体（Decoy Twin）”；2025 年回归变体则直接盗用 Google Play 上与自身无关联的合法应用包名（Package Name）。
  2. **第三方渠道恶意广告投放**：通过恶意广告（Malvertising）与非官方下载站诱导用户侧载与商店合法应用完全同包名的恶意“邪恶双生体（Evil Twin）”APK，使后续恶意广告流量在竞价生态中被误认为源自高信誉商店应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（以恶意广告重定向及第三方下载站侧载引导为主）。

#### 阶段 2：畸形 ZIP 压缩头对抗分析与侧载落地（诱导进入与安装）

* **行为序列与强迫交互**：
  1. **ZIP 中央目录位篡改对抗查杀**：攻击者故意修改 APK 底层 ZIP 中央目录（Central Directory）结构——一方面启用通用位标志（General Purpose Flags）的 bit 00，误导解压与静态分析工具将其判定为加密压缩包并弹出密码输入拦截框；另一方面在 `AndroidManifest.xml` 条目声明系统不支持的 `BZIP（0x000C）` 压缩方法（实际并未采用该算法压缩），导致 APKTool、JADX 等逆向工具解析崩溃或仅完成部分解压。
  2. **Android 安装器容错放行**：Android 系统安装器遇到 `BZIP` 等不支持压缩标识时会自动静默回退按“仅存储（Stored）”模式解析，从而使畸形恶意 APK 在受害者手机端顺利完成安装。
* **真实诱骗原话 / 界面文案**：原文未披露安装器层独立施害方文案（表现为静态工具触发密码拦截弹窗而系统安装流程正常推进）。

![阶段 2 实景（报告原图）：ZIP 中央目录头结构示意（被篡改通用位标志与压缩方法以对抗静态解析）](../../../../assets/report_screenshots/p1_perm/zimperium-com-01153ce82a_bd48a281.png)

![阶段 2 实景（报告原图）：样本 4d81aeb12c20131f7581ed9c00f1fdd8edb4e82ffe762959e0e32832ddf9ab7c 启用 bit 00 加密标志导致解压工具弹出密码输入拦截](../../../../assets/report_screenshots/p1_perm/zimperium-com-01153ce82a_dc8184b1.png)

#### 阶段 3：伪造用户协议诱导与隐藏图标驻留（端内强迫交互与隐匿）

* **行为序列与强迫交互**：
  1. **首启弹窗诱使点击同意**：用户首次启动应用时，界面弹出伪造的《用户协议（User Agreement）》对话框诱导点击确认。
  2. **图标抹除与动态载荷解密**：一旦用户同意协议，恶意应用立即隐藏自身桌面启动图标并抹除应用名称；随后从加密资产文件中动态解密并加载隐藏的二次 DEX，释放此前仅在 `AndroidManifest.xml` 中声明但主代码中缺失的 Activity、Service 与 BroadcastReceiver 组件。
  3. **地理围栏与浏览器通知劫持**：检测设备是否为欧盟（EU）移动端 User-Agent——若是则自动拉起系统浏览器访问 `hxxp://push.razkondronging.com/register?uid=XXXXXX` 并经多层站点跳转（非欧盟请求则直接跳转 `google.com`），在落地页诱导用户点击允许浏览器推送通知，或进一步侧载非官方商店恶意软件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意应用首次启动时向用户弹出伪造的《用户协议（"User Agreement"）》窗口；用户点击确认后，应用随即隐藏图标，并在跳转到最终欺诈落地页后诱导受害者同意浏览器通知授权提示（从而持续弹窗推送垃圾与欺诈信息）或安装商店外附加应用。

#### 阶段 4：广告欺诈、通知轰炸与二次载荷投递（窃密与收割）

* **行为序列与强迫交互**：
  1. **滥用 `CaramelAds` SDK 实施程序化广告欺诈**：隐藏 DEX 中包含滥用 `CaramelAds` SDK 的专用服务，以受害者设备及伪造的高信誉“诱饵应用”包名身份向广告交易平台发起海量虚假横幅与插屏广告竞价请求。
  2. **持久垃圾通知推送与二次侧载**：借助受害者授权的浏览器通知权限持续轰炸式推送欺诈链接与可疑应用下载引导，并结合内置应用列表探测与网络广播监听机制维持长期驻留与 C2 通信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗话术。

---

### 真实样本静态逆向与代码对抗特征

* **ZIP 格式层结构对抗**：利用标准解析器与 Android `PackageParser` 之间的容错差异，通过设置 Central Directory 通用位标志 bit 00（伪加密标记）与非法压缩方式标识 `0x000C`（BZIP）阻断静态提取与反编译工具，同时确保真机正常安装（核心涉及防御规避与持久化维度）。
* **清单声明与主 DEX 逻辑解耦**：`AndroidManifest.xml` 预先声明多组组件与服务，但实现逻辑完全封装在加密资产内的二次 DEX 中，运行时解密注入内存；代码内部同时嵌入 `@injseq` 正则检索特征及 `CaramelAds` 滥用服务接口。
* **端侧防御启示**：端侧安装校验与安全扫描应严格执行 ZIP 合规性校验，拦截存在伪加密标志或未声明/非法压缩算法的异常 APK，并校验侧载应用包名与官方签名证书的一致性以阻断“双生应用”冒用。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [HUMAN Security: Konfety Evil Twin Evasion Operation](https://www.humansecurity.com/newsroom/human-discovers-konfety-ad-fraud-operation-wielding-novel-evil-twin-evasion-method)
  * [Zimperium: Konfety Returns With New Evasion Techniques](https://zimperium.com/blog/konfety-returns-classic-mobile-threat-with-new-evasion-techniques)
