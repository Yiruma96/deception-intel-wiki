# [sample] APT_Lazarus_BeaverTail_ICO_MaliciousCRXExtension_1c905fa3（朝鲜 Lazarus BeaverTail 实样 Shared with you ICO.zip.crx：双后缀伪装 Sui NFT/ICO 前端项目暗植 src/config.js 窃密加载器）

* **攻击类型**：APT 供应链假协作投毒与跨平台凭据窃密（以 `.zip.crx` 双后缀伪装共享 Sui NFT/ICO 项目压缩包 `COSMOCADIA`，实为标准 React CRA 前端工程，在 `package.json` 的 `start` / `build` 命令中串联执行混淆 Node.js 窃密脚本 `src/config.js`）
* **活跃时间与地区**：`2023-12-22`（首次捕获日期，`MalwareBazaar_MacLocal`） · 跨平台（针对 macOS、Windows 与 Linux 上的 Web3/区块链开发者） · 原旧档案未披露具体受害人数与涉案金额。
* **涉事软件与样本**：
  * **归因组织与家族**：`Lazarus`（`Contagious Interview` 行动）/ `BeaverTail`（情报标签：`BeaverTail, Lazarus, zip`；关联父事件 `[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md`）
  * **交付归档与伪装实体**：`Shared with you ICO.zip.crx`（实测 `479,409` 字节，实为 PK ZIP magic `504b0304`，并非 Chrome `.crx` 扩展包——无 `Cr24` 头亦无浏览器扩展 manifest；解包共 `32` 个成员，顶层为名为 `pnpm-cra` 的 React TypeScript 前端工程，其 `public/index.html` 标题为 `COSMOCADIA`、描述为 `NFT Platform on Sui`，并含 `@suiet/wallet-kit` 与 `@mysten/sui.js` 依赖）
  * **恶意注入入口与同源载荷**：`package.json` 的 `scripts.start` 与 `scripts.build` 均前置 `node src/config.js | react-scripts ...`；内嵌核心载荷 `src/config.js`（`6,504` 字节，SHA-256 `40645f9052e03fed3a33a7e0f58bc2c263eeae02cbc855b9308511f5dc134797`，与单独收录样本 `config.js` 完全同字节同哈希）
  * **C2 与外传接口**：`http://144[.]172[.]74[.]48:1224`（战役标识 `type = "cmNoNA4"`；路由 `/uploads`、`/keys`、`/pdown`、`/node/`、`/client/cmNoNA4`）
  * **窃取目标范围**：`8` 个浏览器加密货币钱包扩展 ID 的 `Local Extension Settings`、Chrome/Brave/Opera/Edge `Login Data`、`~/.config/solana/id.json`
  * **实样哈希与本地样本总库路径**：
    * 外层归档 `Shared with you ICO.zip.crx` SHA-256：`1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25`（归档元数据标注 `archive_sha256`：`fdb1dc4a336bef559ea431bacdf1a7a42faf31bbf6d7cca9a2eb16fe88e27359`）
    * 内层窃密载荷 `src/config.js` SHA-256：`40645f9052e03fed3a33a7e0f58bc2c263eeae02cbc855b9308511f5dc134797`
    * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/Lazarus-BeaverTail_1c905fa3a108_1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/Lazarus-BeaverTail_1c905fa3a108f4c9.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/BeaverTail_(Lazarus)_40645f9052e0_40645f9052e03fed3a33a7e0f58bc2c263eeae02cbc855b9308511f5dc134797.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/BeaverTail_(Lazarus)_40645f9052e03fed.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：双后缀伪装共享项目包诱骗 Web3 开发者接收

* **行为序列与强迫交互**：
  1. 在朝鲜 `Lazarus`（`Contagious Interview`）假面试与 Web3 项目合作话术下，攻击者向开发者发送名为 `Shared with you ICO.zip.crx` 的文件（`479,409` 字节）。
  2. 经磁盘实样字节核验，该文件并非早期部分情报误判的 Chrome 浏览器 `.crx` 扩展，而是一个采用 `.zip.crx` 命名但文件头为标准 PK ZIP（`504b0304`）的压缩工程包；内部完整打包了基于 `@suiet/wallet-kit` 与 `@mysten/sui.js` 的 Sui 链 NFT/IDO 前端工程 `COSMOCADIA`，且 `public/index.html` 本身干净无恶意脚本或假登录弹窗，专用于营造真实 Web3 协作项目外观。
* **真实诱骗原话 / 界面文案**：原旧档案未收录聊天或邮件诱骗对话；工程交付文件名直接伪装为共享项目包 `Shared with you ICO.zip.crx`，前端页面标题与描述如下：

> **【伪装项目前端标识（`public/index.html` 实测提取）】**
> * `"COSMOCADIA"`
> * `"NFT Platform on Sui"`

#### 阶段 2：诱导本地运行 `npm start` / `npm run build` 触发隐藏命令链

* **行为序列与强迫交互**：
  1. 开发者在去除尾部 `.crx` 或直接解压出项目源码后，进入工程根目录运行 `npm start` 或 `npm run build` 预览或构建页面。
  2. `package.json` 的 `scripts` 中预先埋设了命令管道 `"node src/config.js | react-scripts start"`（及 `"node src/config.js | react-scripts build"`）：在拉起常规 React 前端构建进程的同时，先在本地 Node.js 运行时中静默启动 `src/config.js`（`6,504` 字节）。
* **真实诱骗原话 / 界面文案**：本阶段利用 `package.json` 构建脚本钩子静默执行，无用户交互弹窗。

#### 阶段 3：`src/config.js` 混淆解码并按 OS 采集钱包与凭据

* **行为序列与强迫交互**：
  1. `src/config.js`（SHA-256 `40645f9052e03fed3a33a7e0f58bc2c263eeae02cbc855b9308511f5dc134797`）通过 `slice(1)` Base64、4 字节 `"utf8"` 循环异或及 10 字节交织切片重组解码得到 C2 `http://144[.]172[.]74[.]48:1224`。
  2. 脚本根据 `os.platform()` 自适应遍历 macOS、Linux 与 Windows 上的 Chrome、Brave、Opera 及 Edge 用户配置目录（`Default` 与 `Profile 1..200`），收集 `8` 个加密货币钱包扩展的 `.ldb`/`.log` 数据库与 `~/.config/solana/id.json`，在 Windows 上解密 `Login Data` 密码库，分别经 `/uploads` 与 `/keys` 接口外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

#### 阶段 4：拉取二阶段 Python 载荷与周期持久化轮询

* **行为序列与强迫交互**：
  1. 窃密上报的同时，载荷根据操作系统从 `http://144[.]172[.]74[.]48:1224/client/cmNoNA4` 或 `/pdown` 拉取二阶段脚本（落地 `~/.npl`）及便携式 Python 环境（Windows 下 `\.pyp\python.exe`）执行后续后门模块。
  2. 通过 `setInterval(..., 6e5)` 每 10 分钟重跑一次，最多循环 5 次。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **格式纠偏与工程结构实测**：
  * 外层包 `Shared with you ICO.zip.crx` 体积 `479,409` 字节，实测魔数为 `504b0304`（PK ZIP），共 `32` 个成员，含 `package.json`、`tsconfig.json`、`public/`、`src/` 等标准 React CRA 工程结构，不含 CRX3 `Cr24` 头及浏览器扩展清单（`public/manifest.json` 为 PWA 清单）。
* **`package.json` 命令注入钩子（实样直接提取）**：
  ```json
  "scripts": {
    "build": "node src/config.js | react-scripts build",
    "start": "node src/config.js | react-scripts start",
    "test": "react-scripts test",
    "eject": "react-scripts eject"
  }
  ```
* **前端掩护与单点投毒隔离**：
  * `src/App.tsx` 与 `public/index.html`（`1,696` 字节）仅呈现正常的 `@suiet/wallet-kit` 主网钱包接入与 `COSMOCADIA`（`NFT Platform on Sui`）模板，无任何钓鱼表单或可疑外链；全部恶意代码被隔离在 `src/config.js`（`6,504` 字节，SHA-256 `40645f9052e03fed3a33a7e0f58bc2c263eeae02cbc855b9308511f5dc134797`）中，与单文件实样 `40645f90` 完全一致，通过 `node src/config.js` 实现“代码审查仅看页面即放行、一旦运行即中招”的供应链投毒效果。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原旧档案未附外部权威报告 URL（样本源自 `MalwareBazaar_MacLocal` 归档，关联父事件档案：[FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密](./%5BAPT%5D%20FlexibleFerret%E4%B8%8EBeaverTail%E6%9C%9D%E9%B2%9C%E5%81%87%E9%9D%A2%E8%AF%95%E6%8A%A5%E9%94%99%E8%AF%B1%E8%A3%85macOS%E8%A7%86%E9%A2%91%E4%B8%8E%E6%9B%B4%E6%96%B0%E7%AA%83%E5%AF%86.md)）。
* **真实下载样本**：
  * 外层项目归档 `Shared with you ICO.zip.crx`（标签：`BeaverTail, Lazarus, zip`）SHA-256：`1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25`（`archive_sha256`：`fdb1dc4a336bef559ea431bacdf1a7a42faf31bbf6d7cca9a2eb16fe88e27359`）
  * 内层核心窃密文件 `src/config.js` SHA-256：`40645f9052e03fed3a33a7e0f58bc2c263eeae02cbc855b9308511f5dc134797`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/Lazarus-BeaverTail_1c905fa3a108_1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/Lazarus-BeaverTail_1c905fa3a108f4c9.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/BeaverTail_(Lazarus)_40645f9052e0_40645f9052e03fed3a33a7e0f58bc2c263eeae02cbc855b9308511f5dc134797.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/BeaverTail_(Lazarus)_40645f9052e03fed.js`
  * 本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/1c905fa3a108f4c9/1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip`（内含解包 `40645f90_config.js` 与 `f437e275_index.html`）
