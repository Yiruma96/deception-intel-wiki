# [事件] Inferno、AngelX、EIP-7702 盲签 Drainer 与官方商店 26 款假钱包（SparkKitty）

* **攻击类型**：密码框诱导 / 加密钱包签名与助记词诱骗（Web3 Wallet Drainer 盲签、`EIP-7702` 批量委托授权、官方应用商店壳应用引流侧载及本地相册 OCR 助记词窃密）
* **活跃时间与地区**：2024 年 2 月–2026 年 · 全球（覆盖 EVM/Solana/TON/TRON 链上生态及 Apple App Store / Google Play；其中官方商店假钱包与 SparkKitty 主要面向中国大陆及东南亚 iOS/Android 用户，但无技术地域限制） · 2024 年 EVM 签名钓鱼累计损失 **4.94 亿美元**（**33.2 万**名受害者，单笔最大失窃 **5,548 万美元**），2025 年累计损失 **8,385 万美元**（**106,106** 名受害者，单笔最大失窃 **650 万美元**，≥100 万美元大案 **11 起**合计 **2,298 万美元**，两年合计超 **5.77 亿美元**）；**26 款**高仿钱包上架 Apple App Store；Google Play 单款涉毒加密聊天应用（SOEX）安装量超 **10,000 次**；CJK-VM 俄语黑产集群涉 **18 个** Drainer 域名（隶属 **1,585 个**恶意域名语料库）
* **涉事软件与样本**：
  * **Drainer 家族与引擎**：`Inferno Drainer`、`Angel Drainer` / `AngelX`、`Pink Drainer`、CJK-VM 18 换皮 Drainer 引擎（`CJK-function VM` + `interact-button` 双引擎）、第三方 Solana Rug Pull 服务 `EasyRug`（`easyrug[.]lol`、`mushswap[.]org`，服务 IP `144.31.40[.]248`）
  * **EIP-7702 委托与合约/路由滥用**：以太坊 Pectra 升级 `EIP-7702` 批量授权委托（2025 年 8 月两起大案合计被盗 **254 万美元**；滥用合法 `MetaMask: EIP-7702 Delegator` 合约 `0x63c0c19a282a1B52b07dD5a65b58948A07DAE32B`）、EIP-2612 `Permit` / `Uniswap Permit2`、合法 `SushiSwap Router`（`0xd9e1ce17f2641f24ae83637ab66a2cca9c378b9f`）、WETH（`0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2`）、USDC（`0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48`）、Arbitrum 代币合约（`0x912ce59144191c1204e64559fe8253a0e49e6548`）、攻击者授权支出地址 `0x1618f13dac2f11a7fb8eec7e53f75671d116e93d`
  * **钓鱼域名与投毒工具诱饵**：`analyzr[.]live`（Analyzr）、`povtrader[.]world`、DevWatch、LaunchTool、`sptf-prom[.]com`、`sptf-promo[.]com`、`interest-lienfi[.]com`、`memedex[.]life`、`memedex[.]today`、`news-ondofinance[.]com`、`listedokx[.]net`、`testtestb[.]live`、`backtesttestb[.]live`、`backtesttesta[.]live`
  * **商店假钱包与恶意木马家族**：`SparkCat` / `SparkKitty`（Kaspersky 检出：`HEUR:Trojan-Spy.AndroidOS.SparkKitty.*`、`HEUR:Trojan-Spy.IphoneOS.SparkKitty.*`）；26 款高仿 `MetaMask`、`Ledger`、`Trust Wallet`、`Coinbase`、`TokenPocket`、`imToken`、`Bitpie` 的 App Store 假钱包/壳应用；iOS/Android 涉毒应用 `TikTok` 修改版（`com.ss-tpc.rd.rdcUniApp`）、`币coin`、`SOEX`
  * **iOS 恶意框架/企业签名与高危权限**：伪装 `AFNetworking.framework` / `Alamofire.framework`、LLVM 混淆 `libcrypto.dylib` 变体（`wc.dylib`、`libswiftDarwin.dylib`）；企业级描述文件（`TeamIdentifier`: `EHQ3N2D5WH`、`TeamName`: `SINOPEC SABIC Tianjin Petrochemical Co.Ltd.`、`UUID`: `55b65f87-9102-4cb9-934a-342dd2be8e25`、`ProvisionsAllDevices: true`）；Android LSPosed/Xposed 钩子与 Google ML Kit OCR 库；高危权限含 iOS 相册访问（`PHPhotoLibrary`）、企业级证书安装与描述文件信任、Android 外部存储读取权限（`/sdcard/aray/cache/devices/.DEVICES`）
  * **C2 与云配置存储**：`23.249.28[.]88:7777`、`120.79.8[.]107`、`23.249.28[.]200`、`47.119.171[.]161`、`api.fxsdk.com`、`84.17.37.155:8081`、`i.bicoin[.]com[.]cn`、`moabc[.]vip/?dev=az`、`h1997.tiktokapp.club`、`accgngrid[.]com`、`byteepic[.]vip`；阿里云 OSS / AWS S3 / Gitee / UFileOS 加密配置节点（如 `data-sdk2.oss-accelerate.aliyuncs[.]com/file/SGTMnH951121`、`photo-php-all.s3[.]ap-southeast-1.amazonaws[.]com/app/domain.json`、`gitee[.]com/bbffipa/data-group/raw/master/02WBUfZTUvxrTMGjh7Uh` 等）
  * **样本哈希（MD5，来自 Securelist IOC）**：
    * **Android 涉毒样本**：`b4489cb4fac743246f29abf7f605dd15`、`e8b60bf5af2d5cc5c501b87d04b8a6c2`、`aa5ce6fed4f9d888cbf8d6d8d0cda07f`、`3734e845657c37ee849618e2b4476bf4`、`fa0e99bac48bc60aa0ae82bc0fd1698d`、`e9f7d9bc988e7569f999f0028b359720`、`2dc565c067e60a1a9656b9a5765db11d`、`66434dd4402dfe7dda81f834c4b70a82`、`d851b19b5b587f202795e10b72ced6e1`、`ce49a90c0a098e8737e266471d323626`、`cc919d4bbd3fb2098d1aeb516f356cca`、`530a5aa62fdcca7a8b4f60048450da70`、`0993bae47c6fb3e885f34cb9316717a3`、`5e15b25f07020a5314f0068b474fff3d`、`1346f987f6aa1db5e6deb59af8e5744a`
    * **iOS 涉毒样本**：`21ef7a14fee3f64576f5780a637c57d1`、`6d39cd8421591fbb0cc2a0bce4d0357d`、`c6a7568134622007de026d22257502d5`、`307a64e335065c00c19e94c1f0a896f2`、`fe0868c4f40cbb42eb58af121570e64d`、`f9ab4769b63a571107f2709b5b14e2bc`、`2b43b8c757c872a19a30dcdcff45e4d8`、`0aa1f8f36980f3dfe8884f1c6f5d6ddc`、`a4cca2431aa35bb68581a4e848804598`、`e5186be781f870377b6542b3cecfb622`、`2d2b25279ef9365420acec120b98b3b4`、`149785056bf16a9c6964c0ea4217b42b`、`931399987a261df91b21856940479634`
    * **iOS 混淆动态库（如 `wc.dylib`）**：`c5be3ae482d25c6537e08c888a742832`（另有 `0b7891114d3b322ee863e4eef94d8523`、`0d09c4f956bb734586cee85887ed5407`、`2accfc13aaf4fa389149c0a03ce0ee4b` 等 13 枚关联库哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（社媒/空投/开发者工具伪装与官方商店壳应用潜伏）

* **行为序列与强迫交互**：
  1. **Web3 Drainer 钓鱼与开发者工具引流线**：攻击者在 X（Twitter）、Reddit 批量投放虚假空投广告，劫持项目方官方 X/Discord 账号，或发送仿冒 WalletConnect 品牌的钓鱼邮件与私信，以限时领取空投、补偿或独家福利制造错失恐惧（FOMO）；在俄语 CJK-VM 集群的 **18 个** Drainer 域名中，有 **6 个**专门伪装成针对“买入前审计合约”人群的安全分析或无代码发币工具（如 `analyzr[.]live`、DevWatch、LaunchTool），以及伪装成特定 Solana 社区代币投票验证页（`listedokx[.]net/vote/` 下针对 14 个代币 Mint 生成独立 OKX 品牌投票页），还有配合外包客服泄露 KYC 发送的假风控工单邮件。
  2. **官方应用商店假钱包与 SparkKitty 潜伏线**：由于部分主流加密钱包官方 iOS 版未在中国区 App Store 上架，攻击者通过关键词与高仿图标（MetaMask、Ledger、Trust Wallet、Coinbase、TokenPocket、imToken、Bitpie）在 App Store 上架 **26 款**带有游戏、计算器、待办清单等“无害占位功能（stub functionality）”的钓鱼壳应用；同时通过 YouTube 庞氏/加密骗局广告、仿冒应用下载页及 Google Play / App Store 含恶意 SDK 的应用（如 `SOEX`、`币coin`、`TikTok` 修改版）触达用户。
* **真实诱骗原话 / 界面文案**：

> **【Web3 空投与合约安全检测工具诱饵文案】**
> * `"Decode Every Token."`（解码每一个代币。——`analyzr[.]live` 界面标语）
> * `"Read every EVM token before you ape."`（在冲入前读懂每一个 EVM 代币。——`DevWatch` 界面标语）
> * `"Join Biggest BNB Chain Airdrop"`（加入最大规模 BNB Chain 空投。——Blockaid 沙盒实测假 BNB 空投站标语）
>
> **【原文转述话术】**
> * 仿冒 WalletConnect 品牌的钓鱼邮件邀请收件人加入并领取独家空投奖励；假代币投票页以 OKX 品牌与参与奖励为由，诱导持有特定 Solana 代币（如 `pump` 结尾的社区代币）的用户连接钱包完成“投票或身份验证”。

---

#### 阶段 2：诱导进入与下载 / 侧载（全页面强制连接与企业级描述文件诱导安装）

* **行为序列与强迫交互**：
  1. **全页面绑定强制唤起钱包连接**：受害者进入高仿 Chainlink 或 BNB Chain 空投钓鱼页后，无论点击页面上的 `"Check Eligibility"`、`"Learn More"` 还是任何一篇假博客文章链接，前端脚本都会立即强制弹出 `"Connect Wallet"` 对话框，迫使受害人在紧迫感下连接钱包；在 `listedokx[.]net` 与 `news-ondofinance[.]com` 等样本中，注入器等待宿主页面渲染完成后，绑定固定类名 `interact-button` 并将钱包交互逻辑藏在独立 `iframe` 内。
  2. **App Store 壳应用跳页与 iOS 企业证书侧载**：受害者从 App Store 下载并打开 26 款伪装壳应用（或访问受控下载页）后，应用立即跳转至高仿 App Store 界面的外部网页，诱导用户“再次下载”所谓的加密钱包管理应用，并弹出系统提示引导用户一步步安装并信任攻击者付费注册的 Apple **企业级配置描述文件（Enterprise Provisioning Profile）**，从而绕过 App Store 审核在设备侧载真正木马化的钱包 App（`SparkKitty` 同源 iOS 投毒链路）；Android 端则引导从下载页安装外部 APK。
* **真实诱骗原话 / 界面文案**：

> **【假空投站强迫连接按钮与界面提示】**
> * `"Check Eligibility"`（检查资格）
> * `"Learn More"`（了解更多）
> * `"Connect Wallet"`（连接钱包——点击页面任意按钮均强制弹窗）
>
> **【原文转述话术】**
> * 高仿 App Store 的外部网页邀请用户再次下载目标加密钱包 App（如 Ledger Wallet），并引导用户在 iOS 系统设置中手动添加并信任企业开发者配置描述文件以允许运行商店外安装的应用。

---

#### 阶段 3：端内强迫交互与权限授权 / 助记词凭据输入

* **行为序列与强迫交互**：
  1. **链上资产静默扫描与盲签轰炸（Web3 Drainer 线）**：受害者连接钱包后，前端立即通过加密信道将钱包地址与资产信息回传 C2（并支持按 `minValue` 过滤低余额钱包），C2 下发目标攻击指令后，前端调用 JSON-RPC 的 `wallet_switchEthereumChain` 强迫钱包切换至高价值资产所在链（如将宣称 BNB Chain 空投的会话强切至 Arbitrum One `0xa4b1`），并发送 `eth_call` 读取代币 `nonces(address)` 与 `name()`；随后连续发起免 Gas 的 `eth_signTypedData_v4`（**EIP-2612 `Permit` / `Uniswap Permit2`** 无限额授权签名）、`setApprovalForAll`、**`EIP-7702` 账户委托批量签名**（利用 Pectra 升级账户抽象能力将多步盗币操作打包进单次签名，或诱导签署授权委托给合法 `MetaMask: EIP-7702 Delegator` 合约以规避黑名单），以及 Solana 链上单次确认多笔交易的 `signAllTransactions`；`AngelX` 等控制面板还提供 **“两步抽空（two-step draining）”、“助记词窃取流（seed-phrase-theft flow）”** 与禁止右键/开发者工具的隐蔽选项，买家亦可在 `loader.js` 中开启 `hideChanges` 与 `spoofPrompt` 干扰钱包自身的交易模拟风险提示；若用户拒绝某次签名，前端立即轮换下一种签名或代币模板反复弹窗施压。
  2. **热/冷钱包助记词直骗与相册 OCR 静默扫图（假钱包与 SparkKitty 线）**：侧载安装的木马化钱包按所冒充品牌定制界面：针对**热钱包**，拦截“创建/恢复钱包”界面直接窃取受害者输入的 12/24 词助记词；针对**冷钱包**（如 **Ledger Wallet** 硬件钱包配套前端 App，正常情况下助记词仅保存在离线硬件设备内、手机 App 绝不索要），木马 App 却专门伪造核验/恢复表单诱骗用户在手机端输入硬件钱包助记词。与此同时，含 `SparkKitty` 载荷的 iOS/Android 应用每次启动或打开特定页面即请求读取手机相册（`PHPhotoLibrary`）或外部存储权限，一旦获批便在后台监听相册变动，全量上传图片或借助本地 **Google ML Kit** OCR 模型筛选含多行英文单词的截图（专攻助记词截图）。
* **真实诱骗原话 / 界面文案**：

> **【Drainer 控制面板与交易模拟欺骗机制描述】**
> * `AngelX` 后台支持配置伪造 WalletConnect 详情（如冒充 Lido）、启用助记词窃取流程与两步抽空；`listedokx[.]net` 暴露的 `loader.js` 配置开关包含 `hideChanges`（隐藏预估资产变化并触发模拟错误）与 `spoofPrompt`（伪造交易展示内容）。
>
> **【原文转述话术】**
> * 木马化的 Ledger Wallet 假配套 App 违背硬件冷钱包原则，在手机端主动弹出助记词输入页面诱导受害者填入硬件钱包恢复短语；`SparkKitty` 涉毒应用在每次启动或进入客服聊天界面时反复弹出系统相册权限请求以获取图库读取权。

---

#### 阶段 4：窃密、盗刷与收割

* **行为序列与强迫交互**：
  1. **借道合法 DEX 路由与跨链分账洗劫**：一旦受害者签署 `Permit`/`Permit2`/`EIP-7702` 批量授权或交出助记词，Drainer 立即调用代币合约 `permit` + `transferFrom` 转走 ERC-20 代币与 NFT（如 2025 年 9 月单笔通过 `Permit` 盗走 **650 万美元** `stETH` 与 `aEthWBTC`）；在窃取原生代币（ETH）时，攻击者不再直接转账至黑产钱包，而是伪装调用合法 **SushiSwap Router**（`0xd9e1ce17f2641f24ae83637ab66a2cca9c378b9f`）的 `swapETHForExactTokens` 接口（如发送 `9.32 ETH` 却几乎不向受害者返回任何资产），以此绕过安全厂商对知名合约的白名单放行策略；部分 `CJK-VM` 套件（如 `testtestb[.]live`）不在前端硬编码收款地址，而是在受害者签名瞬间从 `backtesttestb[.]live`、`backtesttesta[.]live` 动态拉取“按受害者分配”的收款地址，并自动执行平台与买家的分账（如 `EasyRug` 抽成比例为 **25%**，2026 年 2 月降至 **15%**，支持 `"Autosplit + Autopayout"`）。
  2. **相册图库静默外传与跨平台洗空**：`SparkKitty` iOS 端通过 `[AFImageDownloader receiptID:andPicID:]` 向 C2 `/api/putImages` 发起 `PUT multipart/form-data` 请求上传相册图片及设备指纹（`appname`、`buid`、`userId`、`uuid`），Android 端在完成 Google ML Kit OCR（检测含至少 3 行且每行包含不少于 3 个字母单词的 `Text.TextBlock` 图片）或校验 `.DEVICES` 标志后，经 `/api/putDataInfo` 上传截图；黑产后台识别助记词后瞬间恢复钱包并转空链上资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **Web3 Drainer JSON-RPC 链上嗅探与 DEX 路由伪装序列（Blockaid 沙盒实测样本）**：
   * **强制跨链切换**：`wallet_switchEthereumChain` 将连接态强切至 Arbitrum One（`"chainId": "0xa4b1"`）。
   * **EIP-2612 Permit 参数采集**：连续发起两次 `eth_call` 查询目标代币合约 `0x912ce59144191c1204e64559fe8253a0e49e6548` 的 `nonces(address)`（选择器 `0x7ecebe00`）与 `name()`（选择器 `0x06fdde03`）。
   * **无限额离线授权请求**：构造 `eth_signTypedData_v4`（`primaryType: "Permit"`），将 `spender` 设为攻击者地址 `0x1618f13dac2f11a7fb8eec7e53f75671d116e93d`、`value` 设为超大整数 `1158472395435294898592384258348512586931256000000000000000000`。
   * **合法 DEX 中间件混淆**：通过 `eth_sendTransaction` 调用合法 SushiSwap V2 Router（`0xd9e1ce17f2641f24ae83637ab66a2cca9c378b9f`）方法 `swapETHForExactTokens`（选择器 `0xfb3bdb41`，交易路径 WETH `0xC02aaA...` -> USDC `0xA0b869...`），把 9.32 ETH 盗刷伪装成常规代币兑换。
2. **CJK-VM 与分包配置暴露特征（Malanta.ai `listedokx[.]net` 开源目录取证）**：
   * **CJK Unicode 虚拟机混淆**：利用包含密集 CJK 字符区 Unicode 的动态 `Function()` 解释器在运行时解码并执行恶意流（见于 `sptf-prom[.]com`、`interest-lienfi[.]com`、`memedex[.]life` 等）；另一条线通过固定 DOM 类名 `className: "interact-button"` 在独立 `iframe` 中触发抽空。
   * **买家明文控制面板字段（`loader.js`）**：含 `hideChanges`（抑制变化估算并制造模拟报错）、`spoofPrompt`（伪造签名提示文本）、`minValue`（最小起盗钱包门槛）及 `targetWallet`（买家分账钱包），配合 `vote/` 目录下 14 个按社区代币命名的独立页面实现“引擎不变、诱饵随换”。
3. **SparkKitty iOS / Android 恶意载荷逆向特征（Securelist 分析）**：
   * **iOS 企业描述文件与自加载入口**：利用含 `<key>ProvisionsAllDevices</key><true/>` 的企业级 `.mobileprovision`（如 `EHQ3N2D5WH` / `com.ss-tpc.rd.rdcUniApp`）突破沙盒分发限制；恶意逻辑寄生于伪造 `AFNetworking.framework` / `Alamofire.framework` 中，新增 `AFImageDownloaderTool` 类并在 `+[AFImageDownloader load]` Objective-C 类加载钩子中无痕启动；部分变体采用 LLVM 控制流平坦化混淆并伪装为 `wc.dylib` 或 `libswiftDarwin.dylib`（导入 `PHPhotoLibrary`），或在 `币coin` 主包内直接通过 `[AppDelegate requestSuccess:]` 与 `KYDeviceActionManager` 触发。
   * **加密配置解密与心跳鉴权**：校验主包 `Info.plist` 中 `ccool == "77e1a4d360e17fdbc"` 后，读取框架 `Info.plist` 的 `ccc` 字段（或 `UserDefaults` 的 `com.tt.cf`），使用硬编码密钥（`p0^tWut=pswHL-x>>:m?^.^)W` 或 `J9^tMnt=ptfHL-x>>:m!^.^)A` 零填充至 32 字节）执行 **AES-256-ECB** 解密，从阿里云 OSS / AWS S3 / Gitee 拉取二次加密的 C2 列表；上传前须向 `/api/getImageStatus`、`/api/getStatus` 或 `/api/anheartbeat` 请求返回 `{"msg":"success","code":0,"status":"1"}` 开关授权。
   * **Android 混合实现与 OCR 筛选**：包含 Java 原生嵌入、Kotlin 编写的 **LSPosed / Xposed** 模块（在多个候选 C2 中顺序测速选择延迟最低节点），以及集成 **Google ML Kit**（`com.google.mlkit.vision.text.Text.TextBlock`）过滤出含 ≥3 行、含 ≥3 字母单词的助记词候选截图后再外传的变体。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Scam Sniffer: 2025 Crypto Phishing Report — Permit & EIP-7702 Batch Signatures (2026-01-03)](https://drops.scamsniffer.io/scam-sniffer-2025-crypto-phishing-losses-fall-83-to-84-million)
  * [SlowMist: 2025 Mid-Year Blockchain Security Report — EIP-7702 Exploit & Support Ticket Phishing (2025-06-30)](https://www.slowmist.com/report/SlowMist-first-half-of-the-2025-report(EN).pdf)
  * [Kaspersky: 26 Fake Crypto Wallet Apps Found on Apple's App Store (2026-04-20)](https://www.kaspersky.com/about/press-releases/kaspersky-finds-26-fake-crypto-wallet-apps-on-apples-app-store-that-can-drain-digital-assets)
  * [Securelist: SparkKitty Trojan Spy in App Store and Google Play (2025-06-23)](https://securelist.com/sparkkitty-ios-android-malware/116793)
  * [Blockaid: Unmasking Wallet Drainers — Step-by-Step Breakdown (2024-10-13)](https://blockaid.io/blog/unmasking-wallet-drainers-step-by-step-breakdown-of-a-crypto-heist)
  * [Blockaid: Threat Report — AngelX (2024-09-04)](https://blockaid.io/blog/threat-report-angelx)
  * [Malanta.ai: Eighteen Drainers. One Engine (CJK-VM) (2026-11-12)](https://www.malanta.ai/blog-posts/eighteen-drainers-one-engine-a-buyer-who-is-not-the-builder)
