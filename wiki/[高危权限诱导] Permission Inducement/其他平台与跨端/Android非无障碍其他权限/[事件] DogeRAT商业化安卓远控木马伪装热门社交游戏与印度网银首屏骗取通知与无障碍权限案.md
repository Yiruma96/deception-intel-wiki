# [事件] DogeRAT商业化安卓远控木马伪装热门社交游戏与印度网银首屏骗取通知与无障碍权限案

* **攻击类型**：高危权限诱导 / 开源商业化 Android 远控木马（RAT）仿冒热门应用、内嵌目标机构 WebView 掩护及首屏密集权限索取
* **活跃时间与地区**：2023 年 5 月披露（CloudSEK TRIAD 团队在追踪 SMS 窃密活动时发现，报告发布于 2023-05-29） · 主要针对 **印度** 用户，同时面向 **全球** 多行业终端用户（重点聚焦 **银行金融** 与 **娱乐/社交/游戏** 领域） · 定量指标：CloudSEK 从初始包名 `"willi.fiend"` 出发，共追踪发现 **超过 1,000 个（over thousand）** 仿冒银行、游戏与娱乐应用的恶意 Android 安装包，报告 IoC 清单公开了 **50 个** 具体伪装样本名称及对应 SHA-1 哈希。
* **涉事软件与样本**：
  * **恶意家族与分销模式**：**DogeRAT**（基于 Java 编写的开源 Android Remote Access Trojan；作者在 GitHub 公开源码与视频搭建教程，并在两个 Telegram 频道兜售增强功能的商业付费高级版）。
  * **已披露恶意包名**：`"willi.fiend"`。
  * **仿冒应用名称清单（报告正文表与 IoC 表）**：`Opera Mini - fast web browser`、`Android VulnScan`、`YOUTUBE PREMIUM`、`Netflix Premium`、`ChatGPT`、`Lite 1 [facebook]`、`Instagram Pro`、`VIDEO PLAYER`、`chat arab prvate`、`ZETFLIX` / `Zetflix`、`SeoSprint`、`girls video call sex`、`VIP MOD BOX`、`AKUN FREE FIRE`、`Petcoa`、`Standoff 2`、`TELEGRAM PREMIUM`（以及对应印度银行及娱乐品牌定制仿冒版本）。
  * **C2 基础设施**：Node.js 服务端（作者教程演示只需免费开源 Node.js 托管平台即可部署）+ WebSocket + **Telegram Bot** 充当远程指令与控制（C2）面板。
  * **高危权限与远控能力**：首次启动即索取通话记录（call logs）、麦克风录音（audio recording）、读取短信（SMS messages）、访问媒体与照片（media, photos）等权限；可窃取联系人、消息与银行凭据，控制设备群发垃圾短信、发起未授权支付（unauthorized payments）、篡改文件、查看通话记录并调用前后置摄像头偷拍；商业高级版额外支持截屏、图库照片窃取、键盘记录（keylogger）、剪贴板窃密（clipboard stealing）、新版文件管理器及增强持久化/Bot 保活连接。
  * **代表性样本 SHA-1 哈希**（共 50 条完整哈希见下文静态特征节）：`d93eb09c7ff82b863cf46220c7e85d30d152d705`（Opera Mini - fast web browser）、`eb88cac2fce77d85b287f702b26dc8e4db53ee57`（Android VulnScan）、`cee05d1c702a7fd8616341a44b555ea677e08438`（YOUTUBE PREMIUM）、`0b5581de43ee6bc51c8bec1ec97265ccd8109658`（Netflix Premium）、`05fcd1837791c60e8bdeaf36294d32ea88e196c9`（ChatGPT）、`c8bfcd665d689ed94fa7ca0740ab5f13b9a624fb`（Lite 1 [facebook]）、`5f99a6beeb5b5eaa2739b52206e9f67f9bd7d125`（Instagram Pro）等。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社交媒体与即时通讯渠道定向分发仿冒安装包（接触与引流）

* **行为序列与强迫交互**：
  1. 攻击者依托 DogeRAT 作者在 GitHub 公开的教程与源码（或直接购买 Telegram 频道兜售的高级版），使用 Node.js 托管平台与 Telegram Bot 低成本搭建远控后端，并将木马打包伪装成超过 1,000 款热门社交、视频会员破解版（如 `YOUTUBE PREMIUM`、`Netflix Premium`、`TELEGRAM PREMIUM`、`Instagram Pro`）、热门游戏/AI 工具（`ChatGPT`、`AKUN FREE FIRE`、`Standoff 2`）以及印度网银/安全扫描应用（`Android VulnScan` 等）。
  2. 通过社交媒体与即时通讯软件（social media and messaging apps）向潜在受害者发送钓鱼链接或恶意 APK 附件，诱骗用户侧载安装。
* **真实诱骗原话 / 界面文案**：原文未披露社交引流消息的具体逐字文案（主要利用热门应用“Premium/Pro 免费解锁”及目标机构名称作为伪装诱饵）。

#### 阶段 2：首次启动连环弹窗诱导授予敏感系统权限（权限诱导）

* **行为序列与强迫交互**：
  1. 受害者安装并首次启动仿冒应用时，木马立即触发连环权限请求弹窗，索取包括通话记录（call logs）、音频录制（audio recording）、读取短信（SMS messages）、读取媒体与照片（media, photos）等在内的多项高危系统权限。
  2. 受害者因误以为正在初始化自己所需的会员工具、网银客户端或社交软件而逐一点击“允许”，将设备核心隐私数据与通信通道暴露给木马。
* **真实诱骗原话 / 界面文案**：原文未披露授权弹窗前的自定义诱导文字（报告指出木马在首次启动时即直接连续请求通话记录、录音、短信读取及媒体照片访问等多项权限）。

#### 阶段 3：应用内嵌 WebView 渲染目标机构真实网页掩护驻留（混淆视听）

* **行为序列与强迫交互**：
  1. 骗取权限后，木马并非只停留在空白页或报错退出，而是在应用内部持续通过 WebView 组件加载并展示目标合法机构（如对应银行、娱乐平台或官方网站）的真实 URL 页面，从而在前台制造“应用完全正常可用”的合法假象。
  2. 该 WebView 所展示的目标 URL 可由操纵 DogeRAT 的威胁行为者按当前攻击目标动态配置更换。
* **真实诱骗原话 / 界面文案**：原文未披露固定文本（前端界面直接嵌入加载目标机构真实网页 URL 作为视觉掩护）。

#### 阶段 4：Telegram Bot 远控指令窃密、偷拍与未授权支付（窃密与收割）

* **行为序列与强迫交互**：
  1. 后台 Java 客户端通过 WebSocket 与 Node.js 中继服务器保持连接，攻击者直接将 Telegram Bot 作为可视化 C2 控制面板向受感染手机下发指令。
  2. 木马实时窃取受害者通讯录、短信（含银行验证码等敏感信息）、通话记录与银行凭据；若运行高级版，还可进一步执行屏幕截图、图库图片窃取、键盘记录与剪贴板监控。
  3. 攻击者同时可远程操控受害者设备发起未授权支付（making unauthorized payments）、群发垃圾/钓鱼扩散短信、修改本地文件，并调用前后置摄像头进行偷拍。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的新增诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

1. **轻量化开源远控架构**：
   * 客户端为 **Java 编写的 Android RAT**，已知初始定位包名为 `"willi.fiend"`。
   * 服务端采用极简 **Node.js** 代码，通过 **WebSocket** 与受感染终端通信，并以 **Telegram Bot** 作为前端指令下发与数据回传面板；攻击者在 GitHub 提供完整搭建视频教程，仅需免费开源 Node.js 应用托管平台即可发起完整诈骗活动。
   * 商业化分级：作者在两个 Telegram 频道宣传 **DogeRAT Premium** 付费版本，在开源基础功能之上增加截屏、图库窃密、键盘记录（keylogger）、剪贴板窃取、新版文件管理器及增强持久化与 Bot 稳定连接。
2. **核心伪装机制（WebView 动态目标绑定）**：
   * 客户端内置可由操作者按目标动态修改的 URL 配置，启动并完成权限获取后在应用内嵌 `WebView` 中持续加载目标实体（如特定银行或流媒体/社交官网）的真实网页，以规避用户对“功能空壳”的怀疑。
3. **CloudSEK 披露的完整伪装样本名称与 SHA-1 哈希清单（IoCs）**：
   * 正文核心样本表：
     * `Opera Mini - fast web browser`：`d93eb09c7ff82b863cf46220c7e85d30d152d705`
     * `Android VulnScan`：`eb88cac2fce77d85b287f702b26dc8e4db53ee57`
     * `YOUTUBE PREMIUM`：`cee05d1c702a7fd8616341a44b555ea677e08438`
     * `Netflix Premium`：`0b5581de43ee6bc51c8bec1ec97265ccd8109658`
     * `ChatGPT`：`05fcd1837791c60e8bdeaf36294d32ea88e196c9`
     * `Lite 1 [facebook]`：`c8bfcd665d689ed94fa7ca0740ab5f13b9a624fb`
     * `Instagram Pro`：`5f99a6beeb5b5eaa2739b52206e9f67f9bd7d125`
   * 附录其余 IoC 样本（SHA-1）：
     * `YOUTUBE PREMIUM`：`7caa0b2489ecd7758911e1899fdfee114a29e905`、`c6d9b3bb2420c69f5bc4aee673753dae6e1e693e`、`a1691ae35fed37dbde16b478e5b28b408a848640`、`3421057008a57cdcdde4769a5629570184ce0f40`、`514cc20a65419f0ae1adbfcb97e579c9405ecf36`、`b225975439ef0ef0dfc15f6d49f5d9e0c5da3bd7`、`deacaf38d16691ec6f27810ce6a89ab072cd55d3`、`233bc1a0975472cc79080bf0536e711cc9cbaeb2`、`89cfdb2fb46203d2d8566c6fac3fb062553f2d48`、`faba0e797884b1b8e65e3a2336dec3d27d8e5f80`、`716f4b35cd43cfc69dee46d6c9d62579a62161f1`、`16b48e5d8e721eb36038670ad133962d21bb1c0c`、`8d091646dffce1fa20ace3abc4a64e0058109593`、`f4461c92466e5e96977a7ad5890f83fc5aa1ee00`、`26c02a0378ed1fede09912b4f63a045e1147bbab`、`e70a7778694e27d3bbb5de4051470421d6918f71`、`dfaa802d7c29b076ad225b81516e2d75a34f0ce8`、`0651dfc1bbb165543f8313eab80e3021cfbb9c11`、`5d3d54f0bf932c2972d61aa7c1693d413d56c107`、`5e4139f03a43a7174e72c149622261d91c6e09b0`、`6df9f1b3ccc957a5ee32846b30bede62747bd342`、`fb4e9e5df4aee341761d91a7979f155101628528`、`db8e25a0acb56b51bc4a0f38dfb05d5f1032027a`、`562166f3c51e3e80e41b10f55f31a472dd1dbcd2`、`31116da80f119d82124fd6b380e590d83a586fc2`、`8b2435863c027df038c21d49aca8033994dd2dc7`、`f97e226f0fbd6ae22a1d6aa4a4a1319f166e8372`、`059c094410275afca1cc5a2699c36f7b41f35480`、`87ccf4554a34d29f56a5a8f00aa97b1818f09942`、`ad6cd355e133d786c2e7d885370d208ef3d6d839`、`b7f07acc602b1d136cab47303f2589f1d2093ff1`、`4f0a2647b0f8feeef37e1779e6d38bcfa83685aa`
     * `VIDEO PLAYER`：`51161c9f4a3ae9746550854f9467997dae6485e4`、`b017c9b82a9ba30c0e3c5dff1e5eb5fd1ed5d3b4`、`4af13c30115c5b68427f7cb334e6bd73138abe3e`、`b865436af198fc8480d85264a105152b2b6e3b02`
     * `chat arab prvate`：`7a85de6eacf06945a11b4e4cc44374d313a149ec`
     * `ZETFLIX` / `Zetflix`：`bb47baf96eddc4cb912a763f13e1cc1d91457abb`、`31c24678746e77fd89be9b21b31378b28eec4c03`
     * `SeoSprint`：`a027ee6ac9b11664f4666cdd2651f753d70aa2bd`、`e4510748d0fb1280f77a4e8e9743dc6de13a8c22`
     * `girls video call sex`：`3ae19f6485fdc992746d6d8e086346e4ddfbea8b`
     * `VIP MOD BOX`：`c23d084d4c67729413212847224ca70d9fcf3656`
     * `AKUN FREE FIRE`：`f1b5c963e381471f99533b07f9645197060343f8`、`fa9cb759ee400362194804976f7fd05466d249d2`
     * `Petcoa`：`08236c8f70a29c9edb05563756c357af619964ac`、`e6b5678ce11bcf81e661838ec50aef76788e0d31`
     * `Standoff 2`：`f5b40debe607fb2978cbbba63dc432aa74a18941`
     * `TELEGRAM PREMIUM`：`7585fb1485c6bdd201aabead64250a6de9b8969d`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DogeRAT: The Android Malware Campaign Targeting Users Across Multiple Industries - CloudSEK](https://www.cloudsek.com/blog/dogerat-the-android-malware-campaign-targeting-users-across-multiple-industries)
