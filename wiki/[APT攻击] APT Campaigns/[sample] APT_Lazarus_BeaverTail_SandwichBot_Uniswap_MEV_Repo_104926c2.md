# [sample] APT_Lazarus_BeaverTail_SandwichBot_Uniswap_MEV_Repo_104926c2（朝鲜 Lazarus BeaverTail sandwich_bot：伪装高收益 MEV 夹子机器人诱填钱包私钥并暗植 configurationR.js 跨平台窃密）

* **攻击类型**：APT 假套利源码供应链投毒与钱包私钥网页钓鱼（以“高收益 Uniswap/BSC MEV 夹子机器人”Node.js 工程诱导运行，前端 `localhost:5000` 网页表单直接诱填明文钱包私钥，同时后端 `bot.js` 加载 `configurationR.js` 实施跨平台浏览器钱包与凭据窃密）
* **活跃时间与地区**：`2023-12-22`（首次捕获日期，`local_malwarebazaar_mac`） · 跨平台（针对 macOS、Windows 与 Linux 上的 Web3/DeFi 开发者及加密套利用户） · 原旧档案未披露具体受害人数与涉案金额。
* **涉事软件与样本**：
  * **归因组织与家族**：`BeaverTail (Lazarus)`（挂载父事件 `[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md`）
  * **交付归档与工程结构**：`sandwich_bot (1).zip`（实测 `81,178` 字节，PK ZIP 内含 `14` 个成员：`package.json`、`bot.js`、`configurationR.js`、`index.html`、`configurationM.json`、`configurationP.json`、`configurationU.json`、`uniswapV2.json`、`uniswapV3.json`、`uniswapV3V2.json`、`WETH.json`、`public/bot.js`、`public/favicon.ico`、`public/logo.png`）
  * **明面业务掩护与私钥收集表单**：`bot.js`（`22,883` 字节，监听本地 `PORT = 5000`，使用 `ethers`、`express`、`express-ws`、`bnc-sdk` / Blocknative 实时监控以太坊/BSC 内存池）；`index.html`（`7,209` 字节，SHA-256 `b3000f3f8f631e7a1d635e95290373d1d29e202ca7594d5b85a27f7d07b114ad`，标题 `"Sandwich Bot"`，含 `Your Wallet Address:` 与 `Your Wallet Private Key:` 输入框）
  * **核心隐蔽窃密模块**：`configurationR.js`（实测 `7,246` 字节，SHA-256 `9867f99a66e64f6bce0cfca18b124194a683b8e4cb0ced44f7cb09386e1b528d`，由 `bot.js` 第 12 行 `require("./configurationR")` 自动加载）
  * **解码 C2 与接口**：`http://167[.]88[.]168[.]152:1224`（战役标识 `type = "OHRlYU08"`；接口 `/uploads`、`/keys`、`/pdown`、`/node/`、`/client/OHRlYU08`、`/brow/...`）
  * **前端引用外部服务与链上合约**：`https://cdn.jsdelivr.net/npm/vue@2/dist/vue.js`、`https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/css/bootstrap.min.css`、`https://mainnet.infura.io/v3/9aa3d95b3bc440fa88ea12eaa4456161`、`https://bsc-dataseed1.ninicoin.io`；`bot.js` 内置 Uniswap V2 Router `0x7a250d5630B4cF539739dF2C5dAcb4c659F2488D`、PancakeSwap Router `0x10ed43c718714eb63d5aa57b78b54704e256024e`、WETH `0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2`、WBNB `0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c`
  * **实样哈希与本地样本总库路径**：
    * `sandwich_bot (1).zip` SHA-256：`104926c2c937b4597ea3493bccb7683ae812ef3c62c93a8fb008cfd64e05df59`（归档元数据标注 `archive_sha256`：`cefe3ecdaa56dcb38f86389413cbc788541d02687f917ebced8421110c725e73`）
    * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/BeaverTail_(Lazarus)_104926c2c937_104926c2c937b4597ea3493bccb7683ae812ef3c62c93a8fb008cfd64e05df59.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/BeaverTail_(Lazarus)_104926c2c937b459.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高收益 MEV 夹子机器人代码库或面试题投递

* **行为序列与强迫交互**：
  1. 攻击者以“Uniswap / BSC 高收益 MEV 夹子（Sandwich）机器人源码”或 Web3 技术测试项目为诱饵，向目标开发者投递 `sandwich_bot (1).zip`（`81,178` 字节，内含 `14` 个文件）。
  2. 项目内包含完整的 `ethers`、`express-ws`、`bnc-sdk`（Blocknative 内存池监听）业务代码与真实 DEX 路由 ABI 文件（`uniswapV2.json`、`uniswapV3.json`、`WETH.json` 等），具有极强的业务真实感，极易通过开发者初步代码扫视。
* **真实诱骗原话 / 界面文案**：原旧档案未收录聊天或邮件诱骗对话文本。

#### 阶段 2：执行 `npm start` 自动拉起本地面板并加载 `configurationR.js`

* **行为序列与强迫交互**：
  1. 受害者在终端运行 `npm install && npm start`，触发 `package.json` 中的 `"start": "start http://localhost:5000 | node bot.js"`。
  2. `bot.js` 在监听本地 `5000` 端口并打印 `Start Sandwich bot on 5000` 之前，已在第 12 行执行 `const configuration = require("./configurationR");`，直接激活 `7,246` 字节的 `configurationR.js` 窃密模块，同时自动打开浏览器访问 `http://localhost:5000` 展示 `Sandwich Bot` 控制台。
* **真实诱骗原话 / 界面文案**：本阶段通过 `package.json` 启动命令与常规命名的 `configurationR.js` 配置文件掩护执行。

#### 阶段 3：本地 Web 面板诱导输入目标钱包地址与明文私钥

* **行为序列与强迫交互**：
  1. 浏览器打开的 `index.html`（`7,209` 字节）渲染基于 Bootstrap 与 Vue 2 的交易机器人控制面板，提供公链选择（`Ethereum` / `Binance Smart Chain`）、目标代币地址、投入数量、钱包地址及钱包私钥输入框。
  2. 若用户未填写全部字段即点击 `Start Bot`，页面弹窗提示 `"Please fill form!"`；一旦填妥提交，WebSocket 将钱包地址与私钥发送至 `bot.js` 实例化 `ethers.Wallet`，并结合 Infura / BSC 节点与 Etherscan/BscScan 交易链接展示营造正常套利运行假象。
* **真实诱骗原话 / 界面文案**：

> **【本地控制台 `index.html` 诱填界面文案（实样直接提取）】**
> * 网页标题：`"Sandwich Bot"`
> * 表单标签：`"Select blockchain"`（选项：`"Please select one"` / `"Ethereum"` / `"Binance Smart Chain"`）、`"Target Token Address:"`、`"Your Wallet Address:"`、`"Your Wallet Private Key:"`、`"Amount:"`、`"Start Bot"`
> * 校验弹窗：`"Please fill form!"`

#### 阶段 4：`configurationR.js` 后台跨平台收割浏览器钱包、系统凭据与二阶段投放

* **行为序列与强迫交互**：
  1. 在受害者于前台操作 `Sandwich Bot` 面板的同时，`configurationR.js` 在后台利用 `slice(1)` Base64、4 字节 `"utf8"` 异或与 10 字节交织切片（`"MTQ0..."` 变体 `"MTY3Ljg4LjaHR0cDovLwE2OC4xNTI6MTIyNA==  "`）解码得到 C2 `http://167[.]88[.]168[.]152:1224`。
  2. 模块依据 `os.platform()` 首字母分支适配 macOS（`"d"`）、Linux（`"l"`）与 Windows（`"w"`），扫描 Chrome、Brave、Opera 与 Edge `Default` 及 `Profile 1..200` 下的 `9` 个加密钱包扩展目录与 `~/.config/solana/id.json` 上传至 `/uploads`；在 Windows 端解密 `Login Data` 密码库上传至 `/keys`。
  3. 随后向 `/pdown`、`/client/OHRlYU08` 与 `/brow/...` 拉取便携式 Python 运行时及二阶段载荷，并通过 `setInterval(..., 6e5)` 每 10 分钟重复执行最多 5 次。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **工程入口与监听实测（`package.json` 与 `bot.js`）**：
  * `package.json` 启动脚本：`"start": "start http://localhost:5000 | node bot.js"`
  * `bot.js`（`22,883` 字节）第 12 行无条件加载窃密模块，末尾监听本地 `5000` 端口：
  ```javascript
  const configuration = require("./configurationR");
  ...
  const PORT = 5000;
  httpServer.listen(PORT, console.log(chalk.yellow(`Start Sandwich bot on ${PORT}`)));
  ```
* **核心窃密载荷 `configurationR.js`（`7,246` 字节，SHA-256 `9867f99a66e64f6bce0cfca18b124194a683b8e4cb0ced44f7cb09386e1b528d`）逆向特征**：
  * 交织 C2 原串：`"MTY3Ljg4LjaHR0cDovLwE2OC4xNTI6MTIyNA==  "` -> 解码为 `http://167[.]88[.]168[.]152:1224`
  * 战役标识：`type = "OHRlYU08"`
  * 目标扩展 ID（`9` 个）：`nkbihfbeogaeaoehlefnkodbefgpgknn`、`ibnejdfjmmkpcnlpebklmnkoeoihofec`、`ejbalbakoplchlghecdalmeeeajnimhm`、`fhbohimaelbohpjbbldcngcnapndodjp`、`bfnaelmomeimhlpmgjnjophhpkkoljpa`、`hnfanknocfeofbddgcijnmhnfnkdnaad`、`fnjhmkhhmkbjkkabndcnnogagogbneec`、`aeachknmefphepccionboohckonoeemg`、`hifafgmccdpekplomjjkcfgodnhcellj`
  * 周期重跑：`setInterval(..., 6e5)` 最多执行 `5` 次。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原旧档案未附外部权威报告 URL（样本源自 `local_malwarebazaar_mac` 归档，关联父事件档案：[FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密](./%5BAPT%5D%20FlexibleFerret%E4%B8%8EBeaverTail%E6%9C%9D%E9%B2%9C%E5%81%87%E9%9D%A2%E8%AF%95%E6%8A%A5%E9%94%99%E8%AF%B1%E8%A3%85macOS%E8%A7%86%E9%A2%91%E4%B8%8E%E6%9B%B4%E6%96%B0%E7%AA%83%E5%AF%86.md)）。
* **真实下载样本**：
  * `sandwich_bot (1).zip` 完整 SHA-256：`104926c2c937b4597ea3493bccb7683ae812ef3c62c93a8fb008cfd64e05df59`（`archive_sha256`：`cefe3ecdaa56dcb38f86389413cbc788541d02687f917ebced8421110c725e73`）
  * 内层核心组件哈希：`configurationR.js`（`9867f99a66e64f6bce0cfca18b124194a683b8e4cb0ced44f7cb09386e1b528d`）、`index.html`（`b3000f3f8f631e7a1d635e95290373d1d29e202ca7594d5b85a27f7d07b114ad`）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/BeaverTail_(Lazarus)_104926c2c937_104926c2c937b4597ea3493bccb7683ae812ef3c62c93a8fb008cfd64e05df59.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/BeaverTail_(Lazarus)_104926c2c937b459.zip`
  * 本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/104926c2c937b459/sandwich_bot_1_.zip`
