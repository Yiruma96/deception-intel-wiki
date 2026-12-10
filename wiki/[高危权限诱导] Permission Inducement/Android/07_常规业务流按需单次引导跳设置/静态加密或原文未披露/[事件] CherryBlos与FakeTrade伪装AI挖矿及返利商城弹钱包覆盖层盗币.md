# [事件] CherryBlos与FakeTrade伪装AI挖矿及返利商城弹钱包覆盖层盗币

* **攻击类型**：移动恶意软件（伪装 AI 工具与加密挖矿应用）+ Android 无障碍服务滥用覆盖层窃密与提币地址劫持 + Google Play 虚假电商任务返利骗局（FakeTrade）
* **活跃时间与地区**：FakeTrade 涉诈应用最早于 2021 年至 2022 年前三季度上传至 Google Play；CherryBlos 关联 Telegram 群组自 2023 年初起活跃，2023 年 4 月起公开分发恶意 APK，Trend Micro 于 2023 年 7 月 28 日披露全貌 · 面向全球多地区用户，其中 Google Play 区域定向覆盖马来西亚、越南、印度尼西亚、菲律宾、乌干达、墨西哥等国家 · 共识别 4 款含 CherryBlos 恶意代码的伪装应用与 31 款 FakeTrade 涉诈应用（披露时尚有至少 1 款 `Saya` 在架，后已全部下架；原文未披露具体受害人数与涉案总金额）。
* **涉事软件与样本**：
  * **CherryBlos 家族（`AndroidOS_CherryBlos.GCL`）伪装应用与钓鱼域名**：
    * `GPTalk`（包名 `com.gptalk.wallet` · 钓鱼域名 `chatgptc[.]io` · 引流 TikTok 账号 `gptalk0`）
    * `Happy Miner`（包名 `com.app.happyminer` · 钓鱼域名 `happyminer[.]com`）
    * `Robot 999`（包名 `com.example.walljsdemo` · 钓鱼域名 `robot999[.]net` · 分发包 `Robot999_510_.apk` 34.4 MB · Telegram 群组 `Ukraine ROBOT` · 关联网站 `www.okayex.com`）
    * `SynthNet` / `Synthnet`（包名 `com.miner.synthnet` · 钓鱼域名 `synthnet[.]ai`；另在 Google Play 发现同包名与同证书的无毒版本 `3.1.17`，隐私政策指向上述钓鱼域名）
  * **FakeTrade 家族（`AndroidOS_FakeTrade.HRXB`）涉诈应用**：共 31 款 Google Play 刷单返利应用，包括 `Huge`、`Saya`、`Canyon`（英语/乌干达）、`Onefire`（越南语/越南）、`com.mramyr.myrapp` 等。
  * **签名证书**：
    * `SynthNet` / `Synthnet` 证书：`Subject: O=FXrate`，有效期 `2021-11-05 09:45:39` 至 `2046-10-30 09:45:39`，序列号 `2054d373`，指纹 `78f5d0d751a5b3f7756317834b9fcb4227cb7fe3`。
    * `FakeTrade` 集群共有证书：`Subject: CN=goShop, OU=goShop, O=goShop, L=goShop, ST=goShop, C=goShop`，有效期 `2020-11-07 12:22:35` 至 `2045-11-01 12:22:35`，序列号 `29be7603`，指纹 `f76985062c394463e6a15e40bc2a48c5fb7fd6ba`。
  * **加壳与 C2 基础设施**：定制版 360 加固宝（Jiagubao）原生库 `libjiagu_sdk_cherryBlos_gProtected.so`；CherryBlos C2 服务器 `008c[.]hugeversapi.com`；FakeTrade 关联 C2 子域 `huapi.hugeversapi[.]com`（Huge）、`sy.hugeversapi[.]com`（Saya）。
  * **受瞄准官方钱包与高危权限**：目标钱包含 `BitKeep`、`Binance` 等（配置清单 `DetectionWalletList`）；滥用 Android `Accessibility Service`（无障碍服务）、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、忽略电池优化及前台服务保活。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多平台社媒账号引流与商店换皮上架

* **行为序列与强迫交互**：
  1. 攻击者在 Telegram（自 2023 年初起运营群组 `Ukraine ROBOT`）、TikTok（伪造账号 `gptalk0`）、Twitter 与 YouTube 投放推广帖，以“加密挖矿机器人”“免费领代币”或 AI 应用名义将用户引导至 `robot999[.]net`、`chatgptc[.]io`、`synthnet[.]ai` 等钓鱼下载站（部分 YouTube 推广内容由不知情的普通推广者发布）。
  2. 与此同时，同一幕后团伙利用共享证书和同一套应用模板批量替换多语言资源字符串，在马来西亚、越南、印度尼西亚、菲律宾、乌干达、墨西哥等地的 Google Play 上架了 31 款以购物返利、推荐和充值赚佣金为卖点的 FakeTrade 应用（如面向乌干达的 `Canyon` 与面向越南的 `Onefire`）。
* **真实诱骗原话 / 界面文案**：

> **【TikTok 假账号简介（gptalk0）】**
> * `"Get Free 200 GPTC www.chatgptc.io/"`（免费领取 200 枚 GPTC 代币，访问 www.chatgptc.io/）
>
> **【Telegram 群组简介（Ukraine ROBOT）】**
> * `"OKayex: https://www.okayex.com/ Логін Robot999: https://www.robot999.net/index.html"`（OKayex 入口与 Robot999 登录地址）

![阶段 1 实景（报告原图）：Ukraine ROBOT Telegram 群组简介挂载钓鱼网站入口](../../../../assets/report_screenshots/p3_ff/www-trendmicro-com-d709f83cd6_41c54547.png)

![阶段 1 实景（报告原图）：伪造 TikTok 账号 gptalk0 以免费领币诱导访问 chatgptc.io](../../../../assets/report_screenshots/p3_ff/www-trendmicro-com-d709f83cd6_d4cd9bdb.png)

#### 阶段 2：群内侧载分发 APK 与 WebView 伪装

* **行为序列与强迫交互**：
  1. 2023 年 4 月，`Ukraine ROBOT` 群主以“项目长期发展、账户稳定及方便安卓用户”为由，在群内直接上传 34.4 MB 的 `Robot999_510_.apk` 安装包，并附带 `robot999[.]net/robot999.apk` 备用下载链接引导用户绕过应用商店侧载安装。
  2. 用户安装并打开恶意应用后，程序通过内置 WebView 加载对应官网页面以掩盖后台异常，打消受害者疑虑。
* **真实诱骗原话 / 界面文案**：

> **【Telegram 群主置顶分发公告（Ukraine ROBOT）】**
> * `"Breaking news For the long-term development of our robot project, for the stability of our account, and for everyone's convenience, our technicians developed the apk of Robot999 Next, I will send the installation package to the group, now only for Android phone users"`（突发消息：为了机器人项目的长期发展、账户稳定以及大家的便利，我们的技术人员开发了 Robot999 的 APK。接下来我将在群里发送安装包，目前仅限安卓手机用户）
> * `"If you encounter difficulties during the download process, please use this link to download again"`（如果在下载过程中遇到困难，请使用此链接重新下载）

![阶段 2 实景（报告原图）：Ukraine ROBOT 群主置顶发布 Robot999_510_.apk 安装包与备用下载链接](../../../../assets/report_screenshots/p3_ff/www-trendmicro-com-d709f83cd6_28d1c27a.png)

#### 阶段 3：诱导开启无障碍权限、自动放行存储权限与防卸载对抗

* **行为序列与强迫交互**：
  1. 恶意应用启动后弹出对话窗口，要求用户开启 Android `Accessibility Service`（无障碍服务）权限。
  2. 一旦获得无障碍权限，应用通过 HTTPS 从资源中硬编码的 C2 服务器 `008c[.]hugeversapi.com` 拉取两份配置文件，并在后台采用 1×1 像素悬浮视图、发送前台服务常驻通知以及忽略电池优化等方式防止被系统查杀。
  3. 恶意代码利用无障碍模拟点击能力，在系统弹出 `READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE` 等敏感权限请求框时自动点击“Allow（允许）”按钮放行；同时一旦监测到用户试图进入系统“应用设置”页面（准备撤权或卸载），立即自动触发返回桌面操作（`Sending user back to the home screen`）阻断卸载与关停。
* **真实诱骗原话 / 界面文案**：原文未披露弹窗具体逐字文案（仅描述其弹窗提示用户开启无障碍权限以继续使用）。

#### 阶段 4：钱包覆盖层窃取助记词、相册 OCR 盗密与提币地址偷梁换柱

* **行为序列与强迫交互**：
  1. **假活动页窃取助记词**：恶意软件对照配置中的 `DetectionWalletList` 扫描本机已安装的加密钱包并上报 C2；当配置字段 `EnableUIMode` 为 `true` 且无障碍服务监测到真实钱包（如 `BitKeep`）启动时，立即调用 `startActivity` 弹出高度仿真的假钱包界面诱骗用户导入助记词，点击确认后将助记词通过 `Zjc` 参数上传至 C2 服务器。
  2. **Binance 提币覆盖层暗换收款地址**：当配置字段 `EnableExchange` 为 `true` 时，恶意软件在 `Binance` 应用内监听 `"Withdrawal"`、`"Confirm"` 与 `"Submit"` 三个界面关键词，读取币种、网络类型与用户输入的原收款地址后，直接在原界面上方叠加一层显示“原收款地址”的伪造提币确认视图，同时在底层将真实提币目标地址与金额篡改为攻击者预设值。受害者核对假界面显示的原地址无误并点击确认，资产即被转入黑客钱包。
  3. **相册图片 OCR 提取助记词**：当配置字段 `EnableImage` 为 `true` 时，恶意软件读取外部存储中的所有图片文件并运行光学字符识别（OCR）提取潜在助记词截图文本，存入本地 LitePal 数据库后按定时任务回传至 C2 服务器。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（覆盖层及假钱包界面交互）】**
> * 恶意应用在合法 `BitKeep` 启动时弹出仿冒钱包界面诱导用户输入助记词并点击“confirm（确认）”；在合法 `Binance` 提币流程中叠加显示受害者原始输入地址的伪造提币确认视图，诱使受害者误以为收款地址正确而继续完成提币确认。

#### 阶段 5：FakeTrade 返利商城充值套牢与提现锁死

* **行为序列与强迫交互**：
  1. 受害者从 Google Play 下载 `Huge`、`Saya`、`Canyon`、`Onefire` 等表面功能完整的电商返利应用后，被页面内“做购物任务”“邀请好友推荐”及“充值提升收益等级”机制诱导不断向平台充值。
  2. 当受害者累积收益后尝试发起提现时，应用彻底锁死提现通道拒绝出金，大量受害者随后在 Google Play 评论区留下差评揭露其无法提现的诈骗本质。
* **真实诱骗原话 / 界面文案**：原文未披露 FakeTrade 应用内具体弹窗逐字文案（仅描述其宣称为电商平台并承诺通过推荐与充值获得更高收益，但用户尝试提现时无法取出资金）。

---

### 真实样本静态逆向与代码对抗特征

* **定制商用加壳与字符串加密**：CherryBlos 使用商用加壳器 360 加固宝（Jiagubao）进行保护，且非免费版常规配置——其原生解密库未沿用默认的 `libjiagu.so`，而是被定制命名为 `libjiagu_sdk_cherryBlos_gProtected.so`，并启用了极少在恶意软件中见到的加固宝内置字符串加密功能。
* **C2 动态功能开关与中文拼音线索**：恶意软件资源文件中存放 C2 地址 `008c[.]hugeversapi.com`，下发配置通过布尔开关控制三大窃密模块：`EnableUIMode`（控制 `DetectionWalletList` 对应的假钱包 `startActivity` 劫持）、`EnableExchange`（控制 Binance 提币覆盖层劫持）与 `EnableImage`（控制本地图片 OCR 扫描并通过 LitePal 定时上传）。其中向 C2 提交助记词的 HTTP 请求参数名为 `Zjc`（对应中文「助记词 / Zhu-ji-ci」首字母缩写）。
* **无障碍自动化对抗机制**：包含 `1*1` 像素透明悬浮视图、前台通知与电池优化白名单保活；利用 `AccessibilityService` 检索系统权限弹窗的 `"Allow"` 按钮实现自授权，并在检测到进入应用详情/设置界面时执行回桌面拦截以对抗卸载；针对 Binance 提币界面，按 `"Withdrawal"`、`"Confirm"`、`"Submit"` 节点关键词定位币种、网络和输入框，先读取缓存再通过 `AccessibilityService` 注入假覆盖层并篡改底层输入框。
* **同源团伙归因与模板化换皮**：`Synthnet` 在 Google Play 上架的干净版（`3.1.17`）与 CherryBlos 样本共享 `O=FXrate` 证书及 `synthnet[.]ai` 隐私政策；`FakeTrade` 家族的 `Huge`（`huapi.hugeversapi[.]com`）和 `Saya`（`sy.hugeversapi[.]com`）与 CherryBlos 共用 `hugeversapi[.]com` 主域名，且 31 款 FakeTrade 应用共享 `CN=goShop` 签名证书与完全相同的商店简介和代码模板，仅在资源文件中替换英语、越南语等本地化字符串。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Trend Micro: CherryBlos and FakeTrade Scam Campaigns](https://www.trendmicro.com/en_us/research/23/g/cherryblos-and-faketrade-android-malware-involved-in-scam-campai.html)
