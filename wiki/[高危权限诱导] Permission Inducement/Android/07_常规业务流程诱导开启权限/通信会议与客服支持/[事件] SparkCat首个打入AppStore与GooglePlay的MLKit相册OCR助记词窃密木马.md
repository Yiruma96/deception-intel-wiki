# [事件] SparkCat首个打入AppStore与GooglePlay的MLKit相册OCR助记词窃密木马

* **攻击类型**：高危权限诱导 · 跨平台相册 OCR 加密货币窃密木马（官方应用商店供应链/诱饵分发）
* **活跃时间与地区**：自 2024 年 3 月起活跃（最早已知 iOS 恶意框架构建于 2024 年 3 月 15 日），2024 年底发现、2025 年 2 月 4 日公开披露（苹果于 2025 年 2 月 6 日下架相关应用，谷歌于 2025 年 2 月 7 日下架） · 主要面向阿联酋、欧洲及亚洲多国用户（部分外卖应用支持阿联酋、哈萨克斯坦、中国、印尼、津巴布韦等国手机号注册；OCR 覆盖中/日/韩/英/捷/法/意/波/葡 9 种语言） · Google Play 涉事应用累计下载超 **242,000 次**（外卖应用 ComeCome 单款超 10,000 次），且为全球首次潜入 Apple App Store 官方商店的 OCR 助记词窃密木马
* **涉事软件与样本**：恶意家族 `SparkCat`（检出名 `HEUR:Trojan.AndroidOS.SparkCat.*`、`HEUR:Trojan.IphoneOS.SparkCat.*`）；Android 恶意统计 SDK 包名 `com.spark.stat`（组件 `Spark`，内含伪装混淆器的 Rust 原生库 `libmodsvmp.so` 及 OCR 封装载荷 MD5 `c84784a5a0ee6fedc2abe1545f933655`）；iOS 恶意框架名 `GZIP` / `googleappsdk` / `stat`（框架 Bundle ID `bigCat.GZIPApp`，内含 Rust 通信模块 `im_net_sys`，开发者目录残留 `/Users/qiongwu/` 与 `/Users/quiwengjing/`）；Google Play 涉事 Android 包名（10 款）：`com.bintiger.mall.android`（ComeCome，v2.0.0 MD5 `f99252b23f42b9b054b7233930532fcd`）、`com.crownplay.vanity.address`、`com.atvnewsonline.app`、`com.websea.exchange`、`org.safew.messenger`、`org.safew.messenger.store`、`com.tonghui.paybank`、`com.bs.feifubao`、`com.sapp.chatai`、`com.sapp.starcoin`（报告共披露 17 个独立 Android 样本 MD5，含 `0ff6a5a204c60ae5e2c919ac39898d4f`、`21bf5e05e53c0904b577b9d00588e0e7` 等）；App Store 涉事 iOS Bundle ID（11 款）：`com.lc.btdj`（ComeCome iOS）、`com.atvnewsonline.app`、`com.wukongwaimai.client`、`com.feidu.pay`、`com.wetink.chat`、`com.websea.exchange`、`xyz.starohm.chat`、`com.crownplay.luckyaddress1`、`com.safew.messenger`、`com.thpay.bank`、`io.aicean.chat`（报告另披露 11 个 iOS 框架 MD5，如 `35fce37ae2b84a69ceb7bbd51163ca8a`、`cd6b80de848893722fa11133cbacd052` 等）；配置仓库：`hxxps://gitlab[.]com/group6815923/ai/-/raw/main/rel.json`、`hxxps://gitlab[.]com/group6815923/kz/-/raw/main/rel.json`；C2 域名：`api.firebaseo[.]com`、`api.aliyung[.]com`（含 Rust TCP 端口 `18883`）、`api.aliyung[.]org`、`uploads.99ai[.]world`、`socket.99ai[.]world`、`api.googleapps[.]top`；图片存储桶：`hxxps://dmbucket102.s3.ap-northeast-1.amazonaws[.]com`；核心高危权限为手机相册/图库读取权限（iOS 另内置未触发上传的位置采集类 `MMLocationMgr`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：寄生正常应用与 AI 诱饵突破双平台官方商店审核

* **行为序列与强迫交互**：
  1. 攻击者将恶意 OCR 窃密模块伪装成常规数据统计 SDK（Android 端 `com.spark.stat`）或压缩/系统框架（iOS 端 `GZIP`/`googleappsdk`/`stat`），分别嵌入看似正常的外卖配送（如 ComeCome、悟空外卖）、支付、交易所应用，或直接构建多款带 AI 功能的即时通讯诱饵应用（存在供应链投毒或开发者主动集成两种可能）。
  2. 涉事应用借无明显异常外观绕过官方审核，同步上架 Google Play 与 Apple App Store，并辅以非官方渠道分发，其中 Google Play 累计安装量超 242,000 次。
* **真实诱骗原话 / 界面文案**：原文未披露应用商店详情页的具体逐字文案。

#### 阶段 2：隐蔽拉取配置并借“在线客服传图”上下文诱授相册权限

* **行为序列与强迫交互**：
  1. 应用启动初始化时，恶意模块从内置 GitLab 仓库下载加密 JSON 配置，按开关在 HTTPS 与自定义 Rust TCP 控制端之间切换，并向 C2 上报设备类型与硬件信息以获取远控策略（`uploadSwitch`、`pw`、`rs` 等字段）。
  2. 为降低用户戒心，模块不盲目弹窗，而是绑定特定交互场景：在 ComeCome 等应用中，Android 端通过活动生命周期回调、iOS 端通过劫持客服界面控制器的 `viewDidLoad`/`viewWillAppear` 方法，精准等待用户点击进入集成第三方 Easemob HelpDesk SDK 的“联系客服聊天”界面时才申请读取相册权限；在部分其他应用中则在启动核心功能时触发。
  3. 若 C2 返回的控制标志 `pw` 设为 `1`，一旦用户拒绝相册权限，模块将反复重新发起授权请求直至受害者同意。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（客服场景相册授权伪装）】**
> * 恶意模块将相册访问请求绑定至“联系客服支持”等合理业务上下文中，使受害者误认为授予图库读取权限是为向客服发送问题截图或保障应用核心功能正常使用所必需（原文未以纯文本逐字转引弹窗文字）。

#### 阶段 3：端侧 Google ML Kit 离线 OCR 扫描与多模关键词过滤

* **行为序列与强迫交互**：
  1. 获授图库访问权限后，Android 端从资产目录解密 OCR 封装载荷并在独立线程运行，与 iOS 端一致调用 Google ML Kit 文字识别接口，依据设备系统语言自动加载拉丁文、中文、日文或韩文识别模型，对相册中未处理过的图片进行后台全盘文字提取。
  2. 模块向 C2 拉取 OCR 识别过滤参数与多语种关键词表，并支持三种处理器协同筛选：基于关键词表的 `KeywordsProcessor`、基于内置加密词典的 `DictProcessor` 以及按识别词数与词长区间过滤的 `WordNumProcessor`（以降低单一模型误识漏检风险），精准锁定包含加密货币钱包恢复助记词、密码或私密聊天记录的截图。
* **真实诱骗原话 / 界面文案**：

> **【C2 下发多语种相册 OCR 定向窃密关键词】**
> * `"助记词"`、`"助記詞"`、`"ニーモニック"`（日语：助记词）、`"기억코드"`（韩语：助记码）、`"Mnemonic"`（助记词）、`"Mnemotecnia"`（西语：助记词）、`"Mnémonique"`（法语：助记词）、`"Mnemonico"`（意语：助记词）、`"Mnemotechnika"`（波/捷语：助记词）、`"Mnemônico"`（葡语：助记词）、`"클립보드로복사"`（韩语：复制到剪贴板）、`"복구"`（韩语：恢复）、`"단어"`（韩语：单词）、`"문구"`（韩语：短语）、`"계정"`（韩语：账户）、`"Phrase"`（短语）

#### 阶段 4：哈希去重与 S3/加密通道回传盗空链上资产

* **行为序列与强迫交互**：
  1. 对命中的敏感相册截图，恶意模块按三步完成窃取：先将图片 MD5 哈希提交至 C2 去重接口验证是否已上传；确认未重复后，将原图上传至攻击者控制的 AWS S3 存储桶或 Rust 服务端文件接口；最后将云端图片链接、设备标识、机型及命中关键词回传 C2。
  2. 攻击者通过提取截图中的加密货币钱包恢复助记词直接接管受害者链上钱包并转空资金，同时窃取相册中其他密码与私密信息；该木马不在设备中建立跨卸载持久化，亦不向局域网横向扩散。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨平台模块化植入与混淆设计**：
  1. **Android 端**：覆写 `Application.onCreate` 入口静默初始化经过静态混淆的 Java SDK `Spark`（`com.spark.stat`），运行期采用 XOR 解密内置资产中的 ML Kit `TextRecognizer` 封装载荷，并加载伪装为常见安卓加固/混淆器的 Rust 原生库 `libmodsvmp.so` 承担隐蔽传输。
  2. **iOS 端**：采用经 `HikariLLVM` 混淆控制流与加密字符串的 Objective-C 动态框架（部分宿主根目录遗留自动化注入脚本 `modify_gzip.rb`），核心由 `MMMaker`（配置与设备采集）、`ApiMgr`（数据上报）、`PhotoMgr`（相册 OCR 扫描上传）、`MMCore`（会话与多宿主配置）与 `MMLocationMgr` 协同，并根据宿主 Bundle ID 列表动态切换控制器钩子与运行逻辑（框架内嵌 40 余个候选 Bundle ID，其中如 `im.token.app` 等 4 款应用在调查时本身不含恶意代码）。
* **反检测通信协议与归属线索**：通过 GitLab 托管加密配置动态切换 HTTPS 与基于 Rust 实现的自定义 TCP 协议（iOS 模块 `im_net_sys` 甚至保留了部分服务端加密代码），结合数据压缩与混合加密封装流量，且 C2 域名刻意仿冒阿里云、Firebase 与 Google 服务名称以融入正常流量；Android 词处理器源码注释、C2 异常报错响应及 iOS 保留的调试路径（`/Users/qiongwu/`、`/Users/quiwengjing/`）均显示模块开发者精通中文，但尚不足以归因至已知网络犯罪组织。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kaspersky Securelist: SparkCat Crypto Stealer in Google Play and App Store (2025-02)](https://securelist.com/sparkcat-stealer-in-app-store-and-google-play/115385)
  * [卡巴斯基中国：在 App Store 和 Google Play 发现首个 OCR 助记词窃密木马 SparkCat (2025-02)](https://www.kaspersky.com.cn/about/press-releases/appstore)
