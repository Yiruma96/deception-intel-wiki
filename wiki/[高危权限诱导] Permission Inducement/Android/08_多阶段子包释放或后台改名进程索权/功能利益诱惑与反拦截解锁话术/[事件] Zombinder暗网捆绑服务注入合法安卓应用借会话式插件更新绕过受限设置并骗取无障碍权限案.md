# [事件] Zombinder暗网捆绑服务注入合法安卓应用借会话式插件更新绕过受限设置并骗取无障碍权限案

* **攻击类型**：高危权限诱导 · 暗网恶意应用捆绑服务（正常功能宿主 App 夹带释放器 + 不可取消「插件更新」弹窗诱导 + 无障碍银行木马与跨平台桌面窃密并发投递）
* **活跃时间与地区**：Zombinder 捆绑服务于 2022 年 3 月在暗网推出，ThreatFabric 于 2022 年 12 月 8 日披露跨平台实战活动 · 波及欧洲（西班牙、葡萄牙等）、北美（加拿大等）、澳洲及全球多国银行与加密资产用户；整体活动受害者达数千人（仅关联的 Windows 端 Erbium 窃密木马即确认窃取超 1,300 名受害者数据）
* **涉事软件与样本**：暗网捆绑释放器 `Zombinder`；Android 端投递银行木马家族包括 `Ermac`（变种 `Ermac.C`，原作者代号 `DukeEugene`）、`Sova` 及 `Xenomorph`（作者 `HadokenSecurity`）；Windows 端同源落地页投递 `Erbium` 窃密木马、`Laplas` 剪贴板劫持木马与 `Aurora`（Golang 窃密木马）；代表捆绑宿主与子载荷样本包括：
  * Zombinder 捆绑宿主：`WiFi Auto Authenticator`（`com.woosh.wifiautoauth`，SHA-256：`e633cb7abcf94bc9cb1db637d262739b8458ba9b183ea2166c2537aeb57aa1f7`）、`Football live stream`（`com.aufait.footballlivestream`，SHA-256：`dc3e51cffb3b05eec4b9249fb5e52b5530faf8db9b8c15474561ebc59ec172e4`）、`OG`（`com.much.dizzy`，SHA-256：`f43813c43174826f26490230ee43e354c7be2f85dd7d096064a017c3ce6cfa41`）
  * 释放的 Ermac 载荷：`Wi Fi Authorization`（`com.welomuxitononu.voretije`，SHA-256：`97cbc137f8c045cd6a6b7d828b5b97b50279c2901cc67eec121d2c6df2f576be`）、`Live Football Stream 1.9`（`com.busafobawori.zuvo`，SHA-256：`9ed8f39b22b997cb0d2ee8e55336972e1a9feeb222da3c4c23ed6566f29d5a92`）、`OGInsta+ Mod`（`com.fuyocelasisi.woyopu`，SHA-256：`fd477e257d2d68dd43d1490555ac800ab61febf51d07f18d0ed4568f116952b2`）
  * 释放的 Xenomorph 载荷：`VidMate`（`com.focus.equip`，SHA-256：`8a7309366917e05c348caf79d4f29f60878958baff794f07c12f08dadcb186fa`）
  * 同源 Windows 载荷：Erbium（`2ec98ae281b15d4140c4eacf48d485065a354627e2982597f309505c7fc7b90f`）、Laplas（`4be73a47825a39e0b571baae7dfbb5ee36609d26bc2ec8f6e45e84003bd80fcd`）、Aurora（`fad2f46d3adc1cb7432e5a2dad1ec307bb9f09398341486e7cee9a75a825692e`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒官网与恶意广告双平台引流下载

* **行为序列与强迫交互**：
  1. 攻击者搭建单页仿冒站点，以 Wi-Fi 认证工具（`WI-FI AUTORISATION`）为诱饵，并在页面同时放置 Android 与 Windows 双端下载按钮，扩大跨平台收割面；后续活动进一步借助恶意广告将受害者导向高仿 `VidMate` 官网，或伪装为浏览器更新、修改版 Instagram、足球直播等常见工具。
  2. 移动端受害者点击下载后获得经 Zombinder 捆绑的合法应用安装包（包名与原版一致且完整保留原应用可用功能）；桌面端受害者点击 Windows 下载按钮则会获取带密码压缩包形式的 Erbium、随动下载的 Laplas 或超大体积填充的 Aurora 载荷。
* **真实诱骗原话 / 界面文案**：

> **【双平台钓鱼下载落地页文案】**
> * `"WI-FI AUTORISATION"`（“WI-FI 认证”）
> * `"To continue, install the official application."`（“要继续，请安装官方应用。”）
> * `"Download for Android"` / `"Download for Windows"`（“下载 Android 版” / “下载 Windows 版”）

![阶段 1 实景（报告原图）：仿冒 Wi-Fi 认证服务的单页钓鱼落地页，同时提供 Android 与 Windows 恶意下载入口](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-663ff12a95_8cdadbcf.png)

#### 阶段 2：正常使用期间弹出不可取消「插件安装」引导拆盾

* **行为序列与强迫交互**：
  1. 受害者安装并运行捆绑后的宿主应用（如 `Football live stream` 或 `VidMate`），应用界面与核心功能均正常运作，显著降低警惕性。
  2. 运行过程中，植入的 Zombinder 释放组件弹出标题为 `Terms Of Use` 且禁止取消的系统风格对话框，声称应用需要安装必需「插件/更新」，并按步骤指示用户进入设置开启「允许安装未知应用」开关后点击安装。
  3. 受害者按指引操作后，宿主应用从内置资源释放并调用系统包安装流程完成恶意银行木马子包（如 `Live Football Stream 1.9`）的安装与启动。
* **真实诱骗原话 / 界面文案**：

> **【不可取消插件安装强迫引导弹窗】**
> * `"Terms Of Use"`（“使用条款”）
> * `"This app requires the plugin app to be installed. Please, confirm the installation by the following steps: press Settings -> enable the toggle button -> press Install"`（“此应用需要安装插件应用。请按以下步骤确认安装：点击设置 -> 开启切换按钮 -> 点击安装”）

![阶段 2 实景（报告原图）：Zombinder 捆绑 Football live stream 的四步释放与提权过程，包含“Terms Of Use”不可取消插件安装弹窗、子包安装完成提示及无障碍服务引导页](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-663ff12a95_04ba7eac.png)

#### 阶段 3：子包诱导开启无障碍服务接管终端交互

* **行为序列与强迫交互**：
  1. 银行木马子包（Ermac 或 Xenomorph）启动后立即展示图文指向型系统设置引导界面，以手势图标直指「已下载的服务」中的伪装服务条目（如 `Live Football Stream 1.9`），并配合 `Open Settings` 快捷按钮诱导受害者手动开启 Android 无障碍服务权限。
  2. 与此同时，原合法宿主应用仍保持可用状态，掩盖后台恶意载荷的驻留与权限接管事实。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务引导页按钮与指引】**
> * `"Live Football Stream 1.9"` / `"Open Settings"`（“Live Football Stream 1.9” / “打开设置”）

#### 阶段 4：金融凭据窃取、加密资产盗转与跨端收割

* **行为序列与强迫交互**：
  1. **Android 侧**：获权后的 `Ermac.C` 面向全球数百款银行、支付、邮箱及加密货币钱包应用发起覆盖层钓鱼与键盘记录，窃取个人身份信息、Gmail 邮件、双因素验证码（2FA）及加密钱包助记词；`Xenomorph` 变种则针对西班牙、葡萄牙与加拿大银行客户，结合键盘记录、无障碍自动操作引擎与 SOCKS 代理实施账户接管。
  2. **Windows 侧**：同源活动投放的 `Erbium` 窃取浏览器密码、银行卡、Cookie 及冷钱包扩展数据；随后下载 `Laplas` 监控剪贴板并生成首尾字符高度相似的攻击者钱包地址替换用户复制的转账地址；`Aurora` 则在后台完成同类凭据与资产收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的具体覆盖层话术。

---

### 真实样本静态逆向与代码对抗特征

* **宿主无损捆绑与二阶段释放机制**：Zombinder 并非直接伪造空壳应用，而是将加密混淆的恶意载荷及轻量释放器组件注入正版 APK 源码并保留原应用业务功能；运行时借助不可取消对话框、本地资源解包与系统包安装流程拉起独立恶意子包，有效规避静态查杀与受限安装审查。
* **地下生态专业化分工（外包服务化）**：报告揭示移动端混淆/捆绑服务（Zombinder）、多家族银行木马（Ermac/Sova/Xenomorph）与桌面端窃密/剪贴板劫持生态（Erbium/Laplas/Aurora）共享分发落地页，体现初始访问、免杀规避与多平台凭据采集的模块化协同。
* **桌面端静态免杀对抗**：Windows 端采用将解压密码写入压缩包文件名的方式绕过网关静态扫描，Aurora 样本更在二进制末尾填充超 300 MB 零字节以规避杀毒引擎体积阈值检测。
* **防御启示**：移动端防御需重点拦截「非商店来源应用运行期弹窗索取未知应用安装权限并释放隐藏子包」的链路，并对由第三方侧载子包申请无障碍服务实施高危阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Zombinder: new obfuscation service used by Ermac, now distributed next to desktop stealers - Threat Fabric](https://www.threatfabric.com/blogs/zombinder-ermac-and-desktop-stealers)
