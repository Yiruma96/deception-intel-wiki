# [sample] APT_Lazarus_BeaverTail_ArbFrontV2_DeFiInterviewTrap_12c0f44a（朝鲜 Lazarus BeaverTail DeFi 前端面试陷阱 arb_front_v2.zip：伪装 React 代码库并在 npm 钩子中植入窃密脚本）

* **攻击类型**：APT 供应链假面试投毒与跨平台凭据窃密（仿冒 Arbitrum DeFi 前端 React 工程，诱骗 Web3/全栈开发者在本地执行 `npm start` / `npm run build` / `npm test`，借 `package.json` 命令管道触发混淆 Node.js `BeaverTail` 载荷窃取浏览器加密钱包与登录凭据）
* **活跃时间与地区**：`2023-12-22`（首次捕获日期，`MalwareBazaar_MacLocal`） · 跨平台（针对 macOS、Windows 与 Linux 研发终端上的 Web3/前端工程师） · 原旧档案未披露具体受害人数与涉案金额。
* **涉事软件与样本**：
  * **归因组织与家族**：`Lazarus`（`Contagious Interview` 行动）/ `BeaverTail`（情报标签：`BeaverTail, Lazarus, zip`）
  * **交付归档载体**：`arb_front_v2.zip`（实测 `8,501,489` 字节，PK ZIP magic `504b0304`，内含 `337` 个工程成员，顶层目录 `arb_front_v2_done (1)/`，无任何代码签名与公证记录）
  * **伪装工程与恶意脚本入口**：`arb_front_v2_done (1)/package.json`（`"name": "code"`）在 `start`、`build`、`test` 脚本中通过管道串联 `node src/setupTests.js`；核心恶意载荷 `arb_front_v2_done (1)/src/setupTests.js`（实测 `7,246` 字节，SHA-256 `b833f40b2f3439f317cf95980b29bddd2245d2acc2d5c11e9690dd2fa4289585`）
  * **C2 与外传参数**：`http://167[.]88[.]168[.]152:1224`（战役标识 `type = "MlRlYW02"`；外传接口 `/uploads`、`/keys`，二阶段载荷接口 `/pdown`、`/client/MlRlYW02`、`/brow/...`）
  * **窃取目标范围**：`9` 个主流浏览器加密货币钱包扩展 ID（含 `nkbihfbeogaeaoehlefnkodbefgpgknn`、`bfnaelmomeimhlpmgjnjophhpkkoljpa` 等）、Chrome/Brave/Opera/Edge `Login Data` 凭据库、`~/.config/solana/id.json`
  * **外层归档哈希与本地样本总库路径**：
    * `arb_front_v2.zip` 实测 SHA-256：`12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee`
    * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/Lazarus-BeaverTail_12c0f44a931b_12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/Lazarus-BeaverTail_12c0f44a931b9d0d.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Web3 假技术面试接触与仿真前端代码库投递

* **行为序列与强迫交互**：
  1. 在朝鲜 `Lazarus`（`Contagious Interview`）定向招聘渗透行动中，假招聘官通过 LinkedIn 等渠道联系全栈与 Web3 工程师，以“前端代码审查/调试面试题”为由发送 `8.50 MB` 工程压缩包 `arb_front_v2.zip`。
  2. 该压缩包内含 `337` 个成员文件，构建了包含 `package.json`、`package-lock.json`、`.env`、`public/`、`src/actions/`、`src/components/` 等完整目录的 Arbitrum DeFi 交易管理 React 工程，以高保真业务代码量（如 `src/components/Manage/index.js`、`src/App.js` 等数百个前端文件）掩盖单个恶意测试文件。
* **真实诱骗原话 / 界面文案**：原旧档案与本单包源码未收录 LinkedIn 聊天或邮件逐字原文；工程内部 DeFi 界面包含常规前端组件文案（如 `Connnect Your Wallet`、`wallet-confirm`、`Enter the amount to withdraw your wallet.` 等）。

#### 阶段 2：诱导本地运行 `npm` 钩子触发静默加载

* **行为序列与强迫交互**：
  1. 当工程师解压 `arb_front_v2.zip` 并按常规 React 项目启动流程在终端执行 `npm start`、`npm run build` 或 `npm test` 时，立即触发 `arb_front_v2_done (1)/package.json` 中的恶意命令拼接。
  2. `package.json` 将 `"node src/setupTests.js | react-scripts --openssl-legacy-provider start"`（以及对应的 `build` / `test` 脚本）同时挂接至前端构建流程：React 开发服务器照常启动前端页面提供掩护，而 `src/setupTests.js`（`7,246` 字节）同步在 Node.js 进程中静默执行。
* **真实诱骗原话 / 界面文案**：本阶段通过开发工程配置文件 `package.json` 与常规文件名 `setupTests.js` 借势执行，无面向用户的钓鱼弹窗。

#### 阶段 3：跨平台混淆解码与 C2 地址重组

* **行为序列与强迫交互**：
  1. `src/setupTests.js` 不依赖任何新增第三方恶意包，直接利用 Node.js 内置模块 `os`、`fs`、`path`、`crypto`、`child_process` 以及项目依赖 `request` / `sqlite3` 运行。
  2. 脚本首先采用三层混淆还原运行参数与目标列表：去首字符 `slice(1)` 的 Base64 解码（如还原 `charCodeAt`、`path`、`post`）；以 4 字节密钥 `"utf8"` 循环异或还原 API 名与浏览器路径；将 40 字符交织字符串 `"MTY3Ljg4LjaHR0cDovLwE2OC4xNTI6MTIyNA==  "` 按每组 10 字符切片重组，解码得到 C2 地址 `http://167[.]88[.]168[.]152:1224`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

#### 阶段 4：多浏览器钱包扩展/凭据收割与二阶段 Python 后门投放

* **行为序列与强迫交互**：
  1. 脚本根据 `os.platform()` 首字母分支适配 macOS（`"d"`）、Linux（`"l"`）与 Windows（`"w"`），遍历 Chrome、Brave、Opera 及 Windows Edge 的 `Default` 与 `Profile 1..200` 目录，提取 `9` 个指定浏览器加密货币钱包扩展的 `Local Extension Settings`（`.ldb` / `.log` 文件）以及 `~/.config/solana/id.json`（以 `solana_id.txt` 上传至 `/uploads`）。
  2. 在 Windows 平台读取浏览器 `Local State` 中的 `os_crypt.encrypted_key`，经 `CryptUnprotectData` 与 `aes-256-gcm` 解密 `Login Data` 的 `SELECT * FROM logins` 结果后回传 `/keys` 接口；同时通过 `/pdown`、`/client/MlRlYW02` 与 `/brow/...` 拉取 Python 运行时及二阶段载荷（如 `InvisibleFerret`），并由 `setInterval(..., 6e5)` 每 10 分钟重复执行最多 5 轮。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **容器与触发入口实测（`arb_front_v2.zip`）**：
  * ZIP 体积 `8,501,489` 字节（magic `504b0304`），共 `337` 个成员；`arb_front_v2_done (1)/package.json` 关键脚本钩子如下：
  ```json
  "scripts": {
    "start": "node src/setupTests.js | react-scripts --openssl-legacy-provider start",
    "build": "node src/setupTests.js | react-scripts --openssl-legacy-provider build",
    "test": "node src/setupTests.js | react-scripts --openssl-legacy-provider test",
    "eject": "react-scripts eject"
  }
  ```
* **核心窃密载荷 `arb_front_v2_done (1)/src/setupTests.js`（`7,246` 字节，SHA-256 `b833f40b2f3439f317cf95980b29bddd2245d2acc2d5c11e9690dd2fa4289585`）逆向特征**：
  * **10 字节交织切片 C2 解码**：
    * 交织输入串：`"MTY3Ljg4LjaHR0cDovLwE2OC4xNTI6MTIyNA==  "`
    * 重组解码结果：`http://167[.]88[.]168[.]152:1224`
  * **核心字符串混淆算法**：`slice(1)` + Base64 解码与 `"utf8"` 4 字节循环异或（`3 & ii`）解码。
  * **定向上报路径与目标扩展 ID（共 `9` 个）**：
    * 战役类型标识：`MlRlYW02`
    * 解码所得钱包扩展 ID：`nkbihfbeogaeaoehlefnkodbefgpgknn`、`ibnejdfjmmkpcnlpebklmnkoeoihofec`、`ejbalbakoplchlghecdalmeeeajnimhm`、`fhbohimaelbohpjbbldcngcnapndodjp`、`bfnaelmomeimhlpmgjnjophhpkkoljpa`、`hnfanknocfeofbddgcijnmhnfnkdnaad`、`fnjhmkhhmkbjkkabndcnnogagogbneec`、`aeachknmefphepccionboohckonoeemg`、`hifafgmccdpekplomjjkcfgodnhcellj`
    * 周期定时器：`setInterval(..., 6e5)` 最多执行 `5` 次。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原旧档案未附外部权威报告 URL（样本源自 `MalwareBazaar_MacLocal` 归档，关联父事件档案：[FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密](./%5BAPT%5D%20FlexibleFerret%E4%B8%8EBeaverTail%E6%9C%9D%E9%B2%9C%E5%81%87%E9%9D%A2%E8%AF%95%E6%8A%A5%E9%94%99%E8%AF%B1%E8%A3%85macOS%E8%A7%86%E9%A2%91%E4%B8%8E%E6%9B%B4%E6%96%B0%E7%AA%83%E5%AF%86.md)）。
* **真实下载样本**：
  * `arb_front_v2.zip`（标签：`BeaverTail, Lazarus, zip`）完整 SHA-256：`12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee`
  * 内层核心窃密脚本 `arb_front_v2_done (1)/src/setupTests.js` SHA-256：`b833f40b2f3439f317cf95980b29bddd2245d2acc2d5c11e9690dd2fa4289585`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/Lazarus-BeaverTail_12c0f44a931b_12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/Lazarus-BeaverTail_12c0f44a931b9d0d.zip`
  * 本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/12c0f44a931b9d0d/12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee.zip`
