# [事件] EventBot 伪装办公软件无障碍监听 200+ 家银行与锁屏 PIN 木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2020–2024（经典无障碍银行监听架构基线）· 欧洲（意、英、西、瑞、法、德）、美国及印度
* **涉事软件与样本**：`EventBot`（伪装 `Microsoft Word`、`Adobe Flash Player`，SHA-256 `1cfce7df49ce5dc37d655d80481a3a6637d2e7daff09ceede9d8165fae0fce5f`、`05782e267bd62de78a3db22b1a83ddd3c72cbef95f5a5bc9defdd42a4f5786ec`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过第三方应用下载站仿冒 `Microsoft Word`、`Adobe Flash Player` 等办公工具图标诱导侧载。 | **【办公工具伪装侧载】**<br>（一手报告未披露界面逐字诱骗原话） |
| **2. 诱导进入/下载** | 冷启动申请悬浮窗、忽略电池优化、开机自启、读取短信及核心 Android 无障碍服务权限。 | — |
| **3. 端内强迫交互** | 从 C2 动态拉取覆盖 **200+ 家**金融、汇款与加密应用清单（含 PayPal、Revolut、Barclays、HSBC、Coinbase），利用无障碍事件流实时记录击键、通知内容与锁屏/应用内 PIN。 | — |
| **4. 盗刷/收割** | 静默拦截收件箱短信验证码绕过 2FA，打包金融凭据回传 C2 接管账户。 | — |

### 汇聚信源与样本
* [Cybereason Nocturnus: EventBot Mobile Banking Trojan Analysis](https://www.cybereason.co.jp/blog/security_information_explanation/cyberattack/4652/)
* [CERT-In / Cyber Swachhta Kendra: Android EventBot Banking Trojan Alert](https://www.csk.gov.in/alerts/EventBot.html)

---

### 实测在野样本逆向剖析（直接挂载）

- [`[sample] EventBot_com.example.eventbot_05782e26.md`](./samples/%5Bsample%5D%20EventBot_com.example.eventbot_05782e26.md) — 全明文源码 + 真机 UTG 双证（20s 周期后台向桌面突弹本地 `1.jpg/2.jpg` 截图 WebView 不可取消浮层 + 全屏隐藏状态栏/导航栏 `System updating, please wait...` 遮罩 + 拦截卸载页自动按 Back）
- [[[sample] EventBot_FlashPlayerRC4_1f5e3e54]] — 真机 UTG 实测 EventBot 样本，桌面/无障碍/文案三重冒充已停服的 `Flash Player`，启动即 RC4 解密二阶段 DEX，借全屏本地 HTML 截图教学配合 `System updating, please wait...` 假进度动画诱开无障碍，获权后方才启动 200 余款金融应用与锁屏 PIN 监控核心。
