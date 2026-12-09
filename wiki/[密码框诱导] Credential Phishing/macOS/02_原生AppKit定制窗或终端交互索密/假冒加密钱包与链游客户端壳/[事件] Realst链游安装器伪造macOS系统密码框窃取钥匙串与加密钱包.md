# [事件] Realst链游安装器伪造macOS系统密码框窃取钥匙串与加密钱包

* **攻击类型**：密码框诱导（仿冒 Web3 区块链游戏官网与有偿内测私信投递 `.pkg`/`.dmg` 安装器，通过 `osascript` `display dialog ... with hidden answer` 弹出假系统密码框或终端交互索密，直接喂给内置 `chainbreaker` 解密 macOS 钥匙串并窃取多款浏览器与桌面钱包）
* **活跃时间与地区**：2023 年 7 月集中爆发（与早期 `PearlLand` 窃密器存在关联；部分样本在 macOS 14 Sonoma 正式发布前即已针对性嵌入测试字样） · 全球 Web3 与 macOS 用户 · SentinelOne 共捕获并深入剖析 **59 个**基于 Rust 编写的 `Realst` Mach-O 恶意样本（细分为 A、B、C、D 四大族共 16 个子变体，其中约三分之一已针对 macOS 14 Sonoma 适配）；同期同批伪装链游还兼投 Windows 端 `RedLine Stealer`
* **涉事软件与样本**：
  * **恶意家族**：`Realst Infostealer`（Rust 编写的 macOS 窃密家族，分 Family A 26 例、Family B 10 例、Family C 7 例、Family D 16 例）
  * **伪装区块链游戏品牌**：`Brawl Earth`、`WildWorld`、`Dawnland`、`Destruction`、`Evolion`（如 `Evolion.pkg`）、`Pearl`、`Olymp of Reptiles`（`@olympofreptiles`）、`SaintLegend`
  * **签名与 Bundle 标识**：Apple Developer ID Team Identifier `C46287MB25`（已吊销）、Bundle Identifier `com.launcher.dev`；另存在无法被苹果远程吊销的 Ad-hoc 本地自签名样本（如 `4e5a59a515981fb97bdb272e3e4acb7118e4e6b2`）
  * **硬编码 C2 外传地址**：`http://167[.]172[.]103[.]83:8080/opened`、`http://77[.]91[.]84[.]110:5000/send_analytics`
  * **代表性 Mach-O 样本 SHA-1**（共 59 个）：
    * Family A：`087b3bf372928279d547fb6bb0ab656717fa8c4b`（合法签名后吊销样本）、`144665cb2e5d65c88579aa4391cebbc116842536`（A4 代表）、`44aa30ca902a22520b52789b81add44e15e74a50`、`713cdae1bc6c68c06d3b9cc18171b5de43957f98`、`859e5b3d534c8282d168ebe40c127576dc0b9c70`、`8d60062ad8a29b4e88c7b9ec3b649aa30476001f`、`963f55a93523c001fdec52ff33ff232e020135e5`、`89e1cfc0fa65e4369279b78a26837e6259d4800c`、`56a0b37302829d5fb116d8aa5700dcc3af00dc34`、`5da136f267dc70447d420b28dee729d32fdf437f`、`6cb07664ef882f7cb98f017b0fbdffe4946e9161`、`b10b37f3b1ce7aa6dacd4402fcfdb97ba92e1508`、`b898723602c96ecd04176bd13e6c21dbea82e6de`、`faf6b11a137bf7ae0ffcab411b02e0c0905260b6`、`091f960fe4317696fb30abc3b36d2c8a7eef4b65`、`0eeb66a08ca067f168779be8b22da25f90fe4f51`、`88880772b0f8723020e0feb2bb179dc71e482072`、`6ee0d99e3a56a72c60f3da790268286cd1e7a3ab`、`60a747b3e8a25b885ccd16945ba1a238a66e4439`、`8054b51a51c8c8f21fe4c51322ef36a9fa02b570`、`b8ac89eed011c0a4e5f4973acbee888323ec80f0`、`efccafe8cf2a7d63f82c69882195a565fbd60720`、`39060bb82061c5d426d4a7bad66e07888b05b354`、`b1aac3888403f4597d9cf14b505f572b2fe7d485`、`d890822af137df48a91f4ba47a27272dcacc9920`、`630b23a57d2d8e6d8e25c346173191af6273c3ab`
    * Family B：`4e5a59a515981fb97bdb272e3e4acb7118e4e6b2`（Ad-hoc 签名样本）、`2d89ffbadddd62483bc2be33e296ce4e6036c45b`（B1 代表）、`0a2a853251fe28333761cc6f9c4518807354dd27`、`13bdb3823b8555d846f17bdf381f9568b9a81d26`、`29a7eefff22156a72577ed920eaf9b903e9f164a`、`9719fd9415d438722f94877c55c9495708c64fee`、`c205d4ba044f2d69500f10a46c31aaf068e32c44`、`c716a02e3bc8603fcf0bb8d63fc4f7e3afab471d`、`dadfbd13b7bd0e9b6d87ebae30bc48c2eeae0eb3`、`09e8672af5e18ce99ad8ae608cdc0fa229f121f0`
    * Family C：`112b5637c8cbb7d2e216d89f969515809e1dc66d`（C1 代表）、`154909cdd261130b0ed6d603d4727cb9f15ddc36`、`247c50d19e7ad18f466558f9c1785ef29962ab7c`、`32f06e3e9d8899f5224f3d5538724d132bda0921`、`68dc1f80064f6c261e587cdbb2f01677c8f2e14a`、`8b4cdd02330cf25f4e1d338b91ffd1c1dd87021a`、`ce42d202446cc6b316f668a072c17df87dcd495c`
    * Family D：`d436de35164a045e3c0f7b51cf41fcefedf7e77d`（D1 代表）、`2f61ddd391d23a6665fa326629e004cb380c4f85`、`38ae4fa8f4fec9ab98c0003c455016464b62acce`、`65c175f5fad31ea1c938a96a9cdc9987413fd1f2`、`80483c5c95ed92da6f086e9497cd08cf7d3b7658`、`c4296e1a67545e50f44c3776adb674ea1d4d4c0e`、`f097123a1999a656a368114abbd848b68d523ee0`、`158cf7a0c89544ce1c3294453be2a8c8ced9c9b0`、`294392bcf166953c552443fe95ba1e8f15487f74`、`294bfc9b97092904bb5e216531b184e38fb2c11f`、`3685fdd3d14b500fd73f0a3d16dafcc028035204`、`4053e0ecf5f59b6f7afc06750551d77e131ebd2d`、`410e4e24f6f6c4f29c8a75723f84bf60ff96c2d5`、`ada7a47b7fecb142ff532c6e0f01a89bcb47afc9`、`bfac1b17ad79719c4602a2142435f02c529ec4ab`、`db9fe7ba9ff8771d28a2fa504d84059faab6be5b`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（全套链游官网矩阵 + 社媒私信“付费内测”邀约）

* **行为序列与强迫交互**：
  1. **批量搭建高仿 Web3 链游生态门户**：攻击团伙围绕 `Brawl Earth`、`WildWorld`、`Dawnland`、`Destruction`、`Evolion`、`Pearl`、`Olymp of Reptiles`、`SaintLegend` 等虚构区块链游戏，为每款游戏独立搭建精良官网，并配套运营关联 X（Twitter）账号与 Discord 社区服务器，营造“边玩边赚（Play-to-Earn）”正牌链游项目假象。
  2. **社媒一对一私信招募付费测试员**：威胁行为者（如自称 `@olympofreptiles` 社区经理“Dan”）主动在 X 与 Discord 私信加密圈及游戏社群潜在受害者，以“邀请参与游戏内测并发布合作推文/评测、承诺支付报酬”为诱饵建立信任并引导访问指定假官网下载客户端。
* **真实诱骗原话 / 界面文案**：

> **【X（Twitter）私信定向诱骗原文】**
> * `"Im Dan, community manager of @olympofreptiles. We're looking for game testers with a little collab post/thread. Would you be open to a collab? Will of course be paid for. 😄"`（我是 Dan，@olympofreptiles 的社区经理。我们正在招募游戏测试员，只需要附带一条简单的合作发帖/推文串。你有兴趣合作吗？当然是有偿的。😄）

![阶段 1 实景（报告原图）：攻击者在 X 平台以“@olympofreptiles 社区经理 Dan”身份私信诱骗受害者参与付费链游内测](../../../../assets/report_screenshots/p2_cred/www-sentinelone-com-d51d7aefdc_64fd7cc5.png)

#### 阶段 2：诱导下载与系统信任绕过（`.pkg`/`.dmg`/Electron 封装与签名伪装）

* **行为序列与强迫交互**：
  1. **引导下载无任何真实游戏内容的安装器**：受害者点击官网下载链接后获取 `.pkg` 安装包（如 `Evolion.pkg`）或 `.dmg` 磁盘镜像。包内完全不包含任何游戏本体，而是封装了 Rust 编译的 `realst` Mach-O 二进制文件及辅助脚本（`game.py`、`installer.py`、`uninstall.sh`）。部分版本采用 Electron 应用或原生 macOS App Bundle（`com.launcher.dev`）外壳降低戒心。
  2. **滥用开发者签名、Ad-hoc 签名与 VM 逃逸**：部分样本使用合法注册的 Apple Developer ID（Team ID `C46287MB25`）进行代码签名以避开 Gatekeeper 拦截，另有样本使用无法被苹果远程吊销的 Ad-hoc 签名并调用 `xattr` 剥离隔离属性；启动后先调用 `sysctl -n hw.model` 检查硬件型号，若返回虚拟机软件名称则规避分析环境。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体提示文案。

#### 阶段 3：端内强迫交互（`osascript` 掩码假密码框 / Terminal 终端索密）

* **行为序列与强迫交互**：
  1. **Family A / B / C 的高仿 AppleScript 掩码密码弹窗**：占总数 43/59 的 A、B、C 族样本通过 `osascript` 调用 `display dialog` 并附加 `with hidden answer` 选项弹出高仿系统密码请求窗口。用户输入字符在界面上被实时替换为圆点掩码（看似苹果原生安全密码框），实则仅对用户本人隐藏显示，AppleScript 对话框会在后台以**明文形式完整截获并记录**管理员开机密码。
  2. **Family D 的 Terminal 终端内索密**：占 16/59 的 D 族样本则不包含 `osascript` 弹窗，改在 Terminal 终端窗口中通过内置 `get_keys_with_access` 函数直接提示用户输入系统密码并立即传递给 `sym.realst::utils::get_kc_keys`；部分变体还会用捕获的密码通过 `sudo` 提权安装 Python `pycryptodome` 依赖库以支撑后续解密。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 安装器执行后弹出带圆点掩码输入栏（`with hidden answer`）的伪造 macOS 系统密码授权对话框（或 Terminal 终端密码提示），要求受害者输入管理员密码以完成“游戏安装 / 系统授权”。

#### 阶段 4：钥匙串解密、跨浏览器/钱包窃密与回传

* **行为序列与强迫交互**：
  1. **明文密码喂给 `chainbreaker` 导出钥匙串**：安装器将刚截获的用户明文密码直接传入内置开源钥匙串提取脚本 `installer.py`（实为 `chainbreaker` 副本）或 `dump-generic-passwords`，暴力解密并导出 `login.keychain-db` 中存储的全部互联网账户明文密码、密钥与证书。
  2. **全量收割多款浏览器、Telegram 与加密货币钱包**：`game.py` 作为跨平台 Firefox 窃密模块配合主程序协同盗取 Firefox（`FireFoxDecryptor`）、Chrome、Opera、Brave、Vivaldi 浏览器存储的密码、Cookie 与加密钱包扩展数据（Safari 未在分析样本中被针对），并专门搜刮 Telegram 本地会话数据；若具备屏幕录制权限，还会额外截取桌面屏幕截图保存为 `screenshot.jpeg`。
  3. **目录归集压缩并外传 C2**：所有窃得数据与截图统一暂存于 `~/data/`、`~/Downloads/brawl/data/` 等以母游戏命名的工作目录，打包为 `data.zip` 后通过 HTTP 明文外传至硬编码 C2（`http://167[.]172[.]103[.]83:8080/opened` 或 `http://77[.]91[.]84[.]110:5000/send_analytics`），导致受害者加密货币钱包被迅速盗空。

---

### 真实样本静态逆向与代码对抗特征

* **1. 59 个样本的四大变体家族字符串演进与混淆对抗（SentinelOne 逆向）**：
  * **Family A（26/59，10 个子变体）**：在 Mach-O 二进制中保留完整的 AppleScript 密码欺骗明文字符串与 VM 检测参数：
    ```text
    Example SHA1: 144665cb2e5d65c88579aa4391cebbc116842536
    0x752f16: osascript
    0x752f21: display dialog
    0x752fb7: with hidden answer
    0x7511dc: keychain-db
    0x751238: dump-generic-passwords
    0x1c75e13: FireFoxDecryptor
    0x19444a1: hw.model
    ```
  * **Family B（10/59，2 个子变体）**：为规避静态 YARA 规则检测，将 `osascript` 等密码欺骗字符串拆分为更小碎块拼接，但保留 `display dialog` 与解密器标识：
    ```text
    Example SHA1: 2d89ffbadddd62483bc2be33e296ce4e6036c45b
    0x6940a0: display dialog
    0x6b08f3: keychain-db
    0x6b094f: dump-generic-passwords
    0x6b52cb: hw.model
    0x9b8b69: FireFoxDecryptor
    ```
  * **Family C（7/59，2 个子变体）**：沿用 Family B 的字符串拆分策略，并在 Mach-O 内部直接嵌入对 `chainbreaker` 的显式引用：
    ```text
    SHA1: 112b5637c8cbb7d2e216d89f969515809e1dc66d
    0x3fbc10: keychain-db
    0x3fbc3c: chainbreaker
    0x3fbc51: dump-generic-passwords
    0x628e4f: FireFoxDecryptor
    0x402552: hw.model
    ```
  * **Family D（16/59，2 个子变体）**：彻底移除 `osascript` 欺骗弹窗静态字符串，改由 Rust 函数 `get_keys_with_access` 在 Terminal 捕获密码并移交 `sym.realst::utils::get_kc_keys` 倾倒钥匙串，约半数样本尝试通过 `sudo` 安装 `pycryptodome`。
* **2. `.pkg` 内部载荷结构与 `macOS 14 Sonoma` 前瞻适配**：
  * `Evolion.pkg` 内含 Rust Mach-O 主体以及 `game.py`（跨平台 Firefox 窃密）、`installer.py`（完整 `chainbreaker` 副本）、`uninstall.sh`（无恶意行为的空壳卸载脚本）。
  * 半数 Family A 样本与全部 Family B 样本中已包含针对尚未公开发布的 `macOS 14 Sonoma` 测试版字符串痕迹；MITRE TTP 涵盖 `whoami`、`sw_vers`、`xattr`、`execv`/`fork`、`sleep`/`waitpid` 与 `rmdir`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SentinelOne: Massive Rust Infostealer Realst Targeting macOS](https://www.sentinelone.com/blog/apple-crimeware-massive-rust-infostealer-campaign-aiming-for-macos-sonoma-ahead-of-public-release)
