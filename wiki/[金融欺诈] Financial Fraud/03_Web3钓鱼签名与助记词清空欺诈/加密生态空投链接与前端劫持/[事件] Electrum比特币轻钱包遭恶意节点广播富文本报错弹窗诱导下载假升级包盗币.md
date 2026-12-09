# [事件] Electrum比特币轻钱包遭恶意节点广播富文本报错弹窗诱导下载假升级包盗币

* **攻击类型**：金融欺诈 · 加密轻钱包客户端内弹窗钓鱼（Electrum SPV 网络女巫攻击 + 恶意节点返还 HTML/富文本报错信息诱导侧载木马钱包）与僵尸网络 DDoS 协同逼迫连接攻击
* **活跃时间与地区**：2018 年 12 月下旬起大规模爆发（12 月 21 日至 27 日假冒 GitHub 仓库活跃、12 月 26 日 Electrum 官方发布预警）并持续至 2019 年 4 月及以后（2019 年 2 月官方利用同漏洞推送正版升级提示，3 月 15 日官方利用旧版 DoS 漏洞迫使 `< 3.3` 客户端升级，4 月 10 日攻击者发动僵尸网络大规模 DDoS 反制） · 全球桌面比特币轻钱包用户（覆盖 Windows 与 macOS 平台；Variant 1 外泄服务器指向俄罗斯莫斯科 Reg.ru 托管 IP `31.31.196.86`） · 报告估计累计盗取逾 **771 BTC**（按报告期汇率约合 **400 万美元**，其中 Variant 1 盗取 **218.1527981 BTC** ≈ 110.1 万美元，Variant 2 盗取 **637.7264 BTC** ≈ 295.1 万美元）；DDoS 僵尸网络规模从 2019 年 4 月 10 日逾 25,000 个攻击 IP 在一周内激增近三倍至 **72,977 台感染主机**
* **涉事软件与样本**：
  * **受利用客户端与家族检测名**：Electrum 比特币轻钱包（`< 3.3.3` 版本存在未过滤 Qt HTML/富文本报错缺陷）；Malwarebytes 检出恶意钱包家族名 `Electrum.Stealer`（Windows）与 `OSX.ElectrumStealer`（macOS）
  * **恶意 GitHub 假冒发布页（Variant 1）**：`hxxps://github.com/electrum-project/electrum/releases/tag/3.4.1`、`hxxps://github.com/electrum-wallet/electrum/releases`
  * **仿冒镜像下载域名（Variant 2，报告全量披露 45 项记录 / 44 个去重域名）**：`btc-electrum[.]com`、`btcelectrum[.]org`、`downloadelectrum[.]com`、`downloadelectrum[.]org`、`eiectrum[.]net`、`electrum[.]bz`、`electrumapp[.]org`、`electrumapps[.]com`、`electrumbase[.]com`、`electrumbase[.]net`、`electrumbase[.]org`、`electrumbitcoin[.]org`、`electrumbtc[.]org`、`electrumbuild[.]com`、`electrumcircle[.]com`、`electrumclient[.]org`、`electrumcore[.]com`、`electrumcore[.]net`、`electrumdownload[.]com`、`electrumdownload[.]org`、`electrume[.]com`、`electrume[.]org`、`electrumfix[.]com`、`electrumget[.]com`、`electrumhub[.]com`、`electrumnet[.]com`、`electrumofficial[.]com`、`electrumopen[.]org`、`electrumpgrade[.]com`、`electrumsafe[.]org`、`electrumsite[.]com`、`electrumsource[.]org`、`electrumstart[.]org`、`electrumtxn[.]com`、`electrumupdate[.]com`、`electrumupgrade[.]com`、`electrumupgrade[.]org`、`electrumware[.]com`、`electrumware[.]org`、`electrumweb[.]net`、`getelectrum[.]com`、`getelectrum[.]live`、`getelectrum[.]org`、`goelectrum[.]com`、`myelectrum[.]org`
  * **欺诈性 Windows 代码签名证书**：`PRO SOFTS`（序列号 `15 8F D7 D2 FB 6E 69 E7 75 AB EE 6E`）、`EIZ Ltd`（序列号 `06 6A F7 6B 79 4F 63 79 3C C0 CA 33 78 6F 07 47`，曾复用签名另一款无关恶意软件）
  * **C2 与托管 IP**：`31.31.196.86`（Variant 1 数据外泄域名解析地址，属俄罗斯莫斯科 Reg.ru）；`178.159.37[.]113`、`194.63.143[.]226`、`217.147.169[.]179`、`188.214.135[.]174`（恶意钱包托管与配置服务器）
  * **恶意组件、关联加载器与 SHA-256 哈希**：
    * 内部恶意脚本模块：`initmodules.py`（Variant 1 密钥/助记词窃密模块）、`paytoedit.pyc`（Variant 2 交易地址劫持模块）
    * 恶意 Electrum 钱包二进制 SHA-256（22 个）：`137e8925667ff75b1c516a97b5d2d3dd205f9302cdeb190fc68855aee2942c22`、`1900f4d0a13486f90ff5f82e02d210b8a9db27bca24b88f5de849ef124212f09`、`1ef6c9d9d3519769749498631532063967fc7d5e8f0fc75e8a3ff66f57dfab22`、`2747c4e43d2652f3ad039e0dc1bf28f5b136a9ac76a4f57320b08b5905e7c4cd`、`2cd180e61e36de1be904a02591485ef3321b539cdccca1fd7f1f001770652b14`、`307d97a38c6bf21903057eec48c4d3957e10c0097fe05d5a203101d22cd79cc3`、`3610c86975ed943b5065bdc65bfcb4035e58a863cd3192865401bc6a70b023ba`、`367b620a0a332f693a68230bf21f7036983b7b9e0dee946af5338ed168c16318`、`36c3140d73fbfb5710438d7c218013bf6fb8736a98dfe002b0d711fbb39aad41`、`41ff4f112d0a8c4bb20a49f7beb5f36c28455a9cebafa8db75277f54f597d6d4`、`57f6ef3ea9e497592bdbe9dda201105e0faea8f6668b5701b6b91fbc9e94cd43`、`634287c65f018e71ed7bebfb5b21e33bcedf08139e3d924178b4cdfaa12d8b34`、`74c2dcf751796cd209755b4e828b6686b2fb38587163b1cbff1295da2d3f0a8c`、`87aa1fdf00db2ed94464c2687a0e1011a80af576267c0f88d1216c0cb4d2e310`、`9a5b1ffbeb562d772dfa2d49e59e0f72557f6111a5e24d6498f88b77a5d8f10a`、`a080444918844e27ff2079b71f20ebd2d1f1836907c854671daa3548dc809e7c`、`b20778f69cc959a16c612e75d21a3668aab11f47f2659c3175da5bd80665e225`、`c48b7ba2531e4954881388aceb00a2ec36488f1cf70eeb873a97b7cfa32362cb`、`c5afedd8a03d2f49e25fb2c568ede20b0e43a4eeebebd202c98324ead9b82732`、`df154484a90321407c0e8115df7bf6f598adb6a50255cc58b723db7cc5d3729f`、`e8ef9cbeec7cdc7f58e28274c417457c5c8dcf47f4e8409cb2befe9450d3868b`、`f736c8fa4a21755020ecfce60a53d0a1cfdaa7061fd7be6efd49d74af9b13e02`
    * DDoS 僵尸网络关联样本：`RIG EK payload`（`9296b210b782faecca8394b2bd7bf720ffa5c122b83c4ed462ba25d3e1b8ce9a`）、`transactionservices.exe`（>40MB Python 编译体，`c3a7cf30428689a44328090b994ce593bbf2a68141fcbefb899dee4fec336198`）及持久化子进程 `transactionserviceshelper.exe`、Smoke Loader
  * **攻击者比特币收款地址**：
    * Variant 1（5 个地址，总计 218.1527981 BTC）：`14MVEf1X4Qmrpxx6oASqzYzJQZUwwG7Fb5`（202.91141530 BTC）、`bc1q9h36cyfnqcxjeuw629kwmnp5a7k5pky8l2kzww`（0.01927492 BTC）、`3CrC4UitJqNqdkXY5XbJfCaGnbxHkKNqzL`（15.22210788 BTC）、`1rTt8GePHv8LceXnujWqerUd81U29m857` / `31rTt8GePHv8LceXnujWqerUd81U29m857`（0 BTC）、`1FmxAHft8trWjhRNvDsbjD8JNoSzDX8pfD`（0 BTC）
    * Variant 2（7 个地址，总计 637.7264 BTC）：`bc1qhsrl6ywvwx44zycz2tylpexza4xvtqkv6d903q`（187.8298 BTC）、`bc1q92md7868uun8vplp9te0vaecmxyc5rrphdyvxg`（55.9948 BTC）、`bc1q7hsnpd794pap2hd3htn8hszdfk5hzgsj5md9lz`（36.7358 BTC）、`bc1ql0p2lrnnxkxnw52phyq8tjr7elsqtnncad6mfv`（75.2927 BTC）、`bc1qyjkcthq9whn3e8h9dd26gjr9kd8pxmqdgvajwv`（21.8628 BTC）、`bc1qvr93mxj5ep58wlchdducthe89hcmk3a4uqpw3c`（27.3636 BTC）、`bc1qcla39fm0q8ka8th8ttpq0yxla30r430m4hgu3x`（232.6469 BTC）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：公共节点女巫攻击占位，劫持轻钱包默认链路

* **行为序列与强迫交互**：
  1. Electrum 作为采用简化支付验证（SPV）的轻钱包，采用客户端/服务器架构且默认允许任意人架设公共节点（ElectrumX 服务器）；受害者钱包启动后会自动连接公共节点池以验证交易有效性。
  2. 2018 年 12 月下旬起，攻击者向 Electrum 公共节点网络发起女巫攻击（Sybil attack），集中上线远超诚实节点数量的恶意服务器，大幅提高普通桌面客户端随机连入恶意节点的概率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面对用户的文字文案（节点连接在桌面客户端后台自动完成）。

#### 阶段 2：拦截交易广播并注入原生富文本假升级报错弹窗

* **行为序列与强迫交互**：
  1. 当连入恶意节点的受害者在正版 Electrum 客户端（`< 3.3.3` 版本）内发起比特币转账广播时，恶意服务端故意阻断该笔交易并返回一条精心构造的错误信息。
  2. 由于 Electrum 3.3.3 之前版本直接采用 Qt 默认行为将服务器返回的任意报错文本按 HTML/富文本格式渲染进客户端原生报错模态框，攻击者借此在**正版 Electrum 客户端界面内部**直接生成含可点击超链接的“强制更新 / 升级提示弹窗”。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Malwarebytes 与 Electrum 开发者披露，受害者连接恶意服务器并尝试发送交易时，恶意服务器会阻断交易并返回一段 HTML/富文本报错信息，在正版 Electrum 客户端原生弹窗中欺骗用户称需安装所谓“钱包更新”（`"the server you are connected to can try to trick you by telling you to install malware (disguised as an update)"` / `"a fake update popup inside the legitimate app"`），并附带跳转下载恶意版本 Electrum 钱包的链接。

#### 阶段 3：诱导跳转仿冒 GitHub 或镜像官网下载木马安装包

* **行为序列与强迫交互**：
  1. 受害者在正版钱包弹窗内误信“官方升级提示”并点击富文本超链接，被导向两类不同团伙控制的仿冒分发站点：
     - **Variant 1 路径（2018 年 12 月 21 日–27 日活跃）**：跳转至高仿 GitHub 发布页 `hxxps://github.com/electrum-project/electrum/releases/tag/3.4.1` 或 `hxxps://github.com/electrum-wallet/electrum/releases`，下载带数字签名（如 `EIZ Ltd`、`PRO SOFTS`）的 Windows 或 macOS 恶意 Electrum 安装包。
     - **Variant 2 路径**：跳转至与官方站点高度镜像、域名拼写极其相似的 40 余个钓鱼域名（如 `electrumupdate[.]com`、`electrumupgrade[.]com`、`getelectrum[.]org`、`eiectrum[.]net` 等），下载被篡改源码的假新版客户端。
* **真实诱骗原话 / 界面文案**：原文未披露仿冒 GitHub 页与镜像下载站网页上的逐字文案，仅披露 Variant 2 钓鱼页的 HTML 内容几乎完全镜像复刻正版 Electrum 官网下载页（`"The HTML content is essentially a mirror image."`）。

#### 阶段 4：端内禁用安全确认与 RBF 撤销，窃密及劫持余额盗币

* **行为序列与强迫交互**：
  1. 受害者运行假冒新版钱包并输入钱包密码或加载原钱包种子/私钥后，不同变体立即执行自动化盗币：
     - **Variant 1**：通过藏匿于非标准文件 `initmodules.py` 中的混淆代码，在运行时动态拼接位于俄罗斯莫斯科 `31.31.196.86` 的外泄域名上传窃取的钱包密钥与助记词；同时依据受害者钱包地址格式（P2PKH、P2SH、Bech32）将全部余额自动转入预置的 5 个攻击者地址（主要流入 `14MVEf1X4Qmrpxx6oASqzYzJQZUwwG7Fb5`，单地址收款 202.91141530 BTC），累计盗得 218.1527981 BTC（约 110.1 万美元）。
     - **Variant 2**：在客户端层彻底禁用自动更新、移除了 `"Yes I am sure"` 等关键二次安全确认提示，并特意移除比特币 Replace-by-Fee（RBF）高手续费双花撤回功能（防止受害者在交易确认前发起 RBF 抢救被盗资金）；同时通过篡改 `paytoedit.pyc` 将受害者付款目标强制重定向至硬编码的 7 个攻击者 Bech32 地址，累计盗得 637.7264 BTC（约 295.1 万美元）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增诱导话术，且明确指出 Variant 2 在端内主动移除了 `"Yes I am sure"` 等交互确认弹窗以静默加速盗币完成。

#### 阶段 5：化整为零洗钱与僵尸网络 DDoS 反制打压诚实节点

* **行为序列与强迫交互**：
  1. **链上洗钱（Smurfing 与混币/交易所变现）**：Variant 1 将 48.36 BTC 拆分为大量 3.5 BTC 与 1.9 BTC（约 7,000 美元，刻意压低至 10,000 美元现金交易报告 CTR 阈值以下）输出，最终汇入指向 Bitfinex 热钱包的地址 `329nUnJxz5zgr4vnNPu8JNwpa3qEJfucQX`；Variant 2 则于 2019 年 4 月 14 日单次套现 114.61050153 BTC，通过 `OP_RETURN` 多签交易与 445 个输入归集将 100.02103004 BTC 转移至 Binance 热钱包 `1NDyJtNTjmwk5xPNhjgAMu4HDHigtobu1s`，并将 25.8 BTC 转往关联“翻倍比特币”骗局（Continvest `3FF1uZ5oEaSZYKCvGbywu39djsknrGeu96`、Bitcoin Doubler `3AxHFZ2ivJUBgveyNj1PQak6FsKBcLJ42N`）的混币洗钱通道 `3MRqgoPe6vBNVEn9Fo85qK7zvaLb9e9T2x`。
  2. **僵尸网络 DDoS 反制打击（2019 年 3 月–4 月）**：面对 Electrum 团队于 2019 年 2 月利用同漏洞推真更新公告及 3 月 15 日对 `< 3.3` 客户端实施断连逼升的举措，攻击者通过 Smoke Loader 与恶意广告跳转 RIG Exploit Kit 投递伪装为矿机的 DDoS 加载器，在受害机器落地超过 40MB 的 `transactionservices.exe` 与持久化进程 `transactionserviceshelper.exe`。
  3. 截至 2019 年 4 月中旬，高达 72,977 台被控肉鸡持续对全球诚实 ElectrumX 服务器的 50001/50002 端口发起 SYN 洪泛与畸形重传攻击，人为瘫痪合法节点，迫使未升级的旧版钱包重新回连攻击者架设的恶意节点循环收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段端侧钱包 UI 诱骗话术（仅提到链上洗钱关联网址宣传“double your Bitcoin”翻倍诱饵）。

---

### 真实样本静态逆向与代码对抗特征

* **Qt 富文本报错渲染缺陷（CVE/协议层交互隐患）**：
  * Electrum `< 3.3.3` 在广播交易失败后接收远端 ElectrumX 节点返回的错误字符串，直接交由 Qt 控件按 HTML/富文本解析展示，使纯文本网络报错具备渲染外部超链接与排版欺骗的能力。
* **Variant 1（`initmodules.py` 混淆外泄与伪造签名）**：
  * 在安装包内新增 Electrum 原生代码库并不存在的 `initmodules.py` 模块，通过运行时动态拼接外泄域名隐藏 C2 痕迹（解析至 `31.31.196.86`），同步窃取助记词/私钥并按地址类型（P2PKH / P2SH / Bech32）分流余额；Windows 安装包使用 `PRO SOFTS` 与 `EIZ Ltd` 等盗用或欺诈代码签名证书过检。
* **Variant 2（`paytoedit.pyc` 篡改与防撤回对抗）**：
  * 篡改 `paytoedit.pyc` 强制重写收款地址为硬编码 Bech32 钱包；在端内彻底关闭自动更新、删除 `"Yes I am sure"` 二次确认弹窗，并移除比特币 `Replace-by-Fee (RBF)` 功能，切断受害者在交易上链前通过高矿工费双花截回资产的最后技术救济通道。
* **DDoS 僵尸载荷对抗特征**：
  * RIG Exploit Kit 投递看似挖矿木马的加载器，读取硬编码钱包地址列表定位 Electrum 节点后，拉取 >40MB Python 编译体 `transactionservices.exe`（`c3a7cf30428689a44328090b994ce593bbf2a68141fcbefb899dee4fec336198`）并注册 `transactionserviceshelper.exe` 持久化，对诚实节点 `50001`/`50002` 端口持续实施洪泛打击。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malwarebytes: Electrum Bitcoin Wallets Under Siege via Fake Update Popups](https://www.malwarebytes.com/blog/news/2019/04/electrum-bitcoin-wallets-under-siege)
