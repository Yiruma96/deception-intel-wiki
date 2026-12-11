# [事件] 360 Netlab金融安全监测月报（2026-03）：PixRevolution实时替换PIX账户与Vibe Coding开发者投毒链

* **攻击类型**：高危权限诱导 / Android 银行木马无障碍实时覆盖劫持支付（PixRevolution）与面向研发工作站的 AI 辅助编程（Vibe Coding）供应链投毒及 macOS 假密码弹窗提权窃密
* **活跃时间与地区**：2026 年 3 月（PixRevolution 由 Zimperium 于 2026 年 3 月 13 日披露；Vibe Coding 供应链投毒由腾讯安全威胁情报与腾讯安全科恩实验室于 2026 年 3 月 25 日披露；360 威胁情报中心 / 360 Netlab 于《金融行业网络安全监测月报(202603)》编号 `360-TIC-202603-FIN01` 综合研判发布） · 巴西（PIX 即时支付体系移动端用户）及全球金融科技与区块链开发者工作站 · 原文披露定量指标：月报定性为“高风险（多源情报验证）”，枚举 PixRevolution **4 项** MITRE ATT&CK 映射手法、Vibe Coding 供应链投毒 **5 项** MITRE ATT&CK 映射手法及 **4 组** C2 网络指标（同期月报另收录 Seedworm/MuddyWater 伊朗 APT 行动及 OpenClaw 智能体平台风险）；原文未披露具体受害人数或涉案金额。
* **涉事软件与样本**：
  * **案例 A（移动端 PixRevolution）**：恶意家族 `PixRevolution`（初始 Dropper 组件 + 静默安装 RAT 载荷）；伪装载体为仿冒 Google Play 商店页面；高危权限 `AccessibilityService`（Android 无障碍服务）与全局屏幕覆盖层；针对巴西 PIX 即时支付交易流程；涉及 MITRE ATT&CK `T1476`（恶意软件下载）、`T1407`（无障碍服务滥用）、`T1447`（Android 覆盖攻击）、`T1426`（进程注入）；
  * **案例 B（研发端 Vibe Coding 供应链投毒）**：被窃取 GitHub/NPM Token 后遭 `force-push` 注入恶意载荷的 GitHub Python 仓库（污染 `app.py` / `setup.py` 文件末尾）；利用载体 `pip install git+URL` / `git pull`、AI 编程助手推荐/自动化依赖拉取流程；恶意加载机制 `Base64 + zlib + XOR` 三层混淆 + `exec(compile)` 内存执行 + Solana 区块链硬编码钱包查询加密 C2 URL + 静默下载安装 Node.js 中转节点 + 伪造 macOS 系统密码弹窗骗取 `root` 权限；定向替换正版钱包 `Ledger Live`、`Trezor Suite` 为带后门仿冒版本；窃取资产与凭据涵盖 GitHub/NPM Token、SSH/AWS 凭证、浏览器数据及加密钱包数据；
  * **C2 网络 IOC（Vibe Coding 投毒链）**：IP `217.69.0.159`、`45.76.44.240`、`217.69.11.99`；IP:Port `217.69.11.99:10000`；原文未公布 PixRevolution 样本哈希或包名。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒商店与 AI 编程生态信任链投毒引流

* **行为序列与强迫交互**：
  1. **案例 A（PixRevolution · 2026-03-13）**：攻击者架设高仿 Google Play 应用商店页面分发恶意 APK，诱导巴西移动支付用户下载安装初始 Dropper 投递组件。
  2. **案例 B（Vibe Coding 投毒 · 2026-03-25）**：攻击者先利用窃取的 GitHub 或 NPM Token，对受害者的公开或托管 Python 代码仓库执行 `force-push`，在 `app.py` 或 `setup.py` 代码文件末尾隐蔽注入经 `Base64 + zlib + XOR` 三层混淆的恶意代码；随后借助开发者对 AI 辅助编程工具（Vibe Coding）及开源仓库的信任链，等待开发者本人或 AI 编程助手自动执行代码拉取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段仿冒商店页面或污染仓库 README 的具体逐字文本。

#### 阶段 2：端侧静默落地与恶意执行上下文接管

* **行为序列与强迫交互**：
  1. **案例 A（PixRevolution · 2026-03-13）**：初始 Dropper 在移动端运行后静默安装二阶段 RAT 载荷，随后向用户请求开启 Android 无障碍服务（`AccessibilityService`）权限；一旦用户授权，木马立即与 C2 服务器建立远控连接。
  2. **案例 B（Vibe Coding 投毒 · 2026-03-25）**：开发者或 AI 助手通过 `pip install git+URL` 或 `git pull` 拉取并运行被污染的 Python 项目后，藏匿于 `app.py` / `setup.py` 末尾的恶意代码随即触发 `exec(compile)` 在内存中执行。载荷首先检测系统是否处于俄语环境（若命中则退出以规避波及关联区域），随后通过查询 Solana 区块链上的硬编码钱包地址读取加密存储的 C2 URL，并从远端下载 Node.js 静默安装至用户目录作为后门通信中转节点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内权限申请或命令行输出的具体逐字文案。

#### 阶段 3：实时捕屏代理劫持与假 macOS 密码弹窗提权

* **行为序列与强迫交互**：
  1. **案例 A（PixRevolution · 2026-03-13）**：获得无障碍权限的木马持续捕获受害者手机屏幕内容，精准监控用户与正版移动金融及支付应用的交互状态；当检测到受害者发起巴西 PIX 即时支付时，木马在界面上启动高危覆盖层（`T1447`）并向交易流程注入伪造界面元素（`T1426`），同时配合后台人工操作员或 AI 代理在线实时接管支付操作。
  2. **案例 B（Vibe Coding 投毒 · 2026-03-25）**：静默部署 Node.js 中转后门后，载荷在受感染的 macOS 开发工作站上弹出伪造的 macOS 系统密码输入框，以系统授权或开发依赖配置等名义诱骗开发者输入本机管理员密码，从而获取 `root` 高级权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 移动端 PixRevolution 在用户发起 PIX 转账时通过无障碍覆盖层展示伪造的 PIX 支付确认界面（隐蔽篡改收款人参数）；桌面端 Vibe Coding 载荷则在 macOS 端侧弹窗伪造系统密码验证框骗取开发者交出 `root` 权限。原文未披露弹窗或假确认界面的具体逐字英文/葡文文案。

#### 阶段 4：即时收款账户篡改盗刷与正版钱包替换收割

* **行为序列与强迫交互**：
  1. **案例 A（PixRevolution · 2026-03-13）**：在受害者毫无察觉的情况下，远程操作员或 AI 代理借助覆盖层界面将原定收款人的 PIX 密钥（账号）实时替换为攻击者控制的收款账户，并利用无障碍模拟点击确认完成转账，利用 PIX 即时清算特性直接造成不可逆资金损失。
  2. **案例 B（Vibe Coding 投毒 · 2026-03-25）**：取得 `root` 权限后，恶意程序批量收割开发者终端上的浏览器数据、SSH/AWS 云凭证、加密钱包数据以及 GitHub/NPM Token（并利用窃得的新 Token 对更多开发者仓库执行自动化二次投毒扩散）；若检测到机器上安装有正版硬件钱包客户端 `Ledger Live` 或 `Trezor Suite`，载荷直接卸载正版软件并替换为内置后门的仿冒版本，窃取开发者管理的加密货币资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **PixRevolution 代理级实时交易劫持模型**：
  * **两阶段投递**：仿冒 Google Play 落地页分发初始 Dropper，再静默释放 RAT 载荷；
  * **交互式在线篡改**：突破传统静态网页钓鱼模板，采用“无障碍实时捕屏 + C2 通道回传 + 人工/AI 代理实时覆盖注入 PIX 收款密钥与模拟点击确认”的动态劫持链路。
* **Vibe Coding 供应链投毒多阶段对抗技术**：
  * **隐蔽代码注入**：利用被盗 GitHub/NPM Token 对目标仓库执行 `force-push`，在 `app.py` / `setup.py` 文件末尾追加 `Base64 + zlib + XOR` 三层混淆载荷，并调用 `exec(compile)` 在内存解密执行；
  * **环境规避与链上 C2 寻址**：执行前检查俄语系统环境实现主动退出；不硬编码明文 C2 域名，而是查询 **Solana 区块链**硬编码钱包交易数据提取加密 C2 URL，再静默安装 Node.js 至用户目录建立隐蔽通信节点；
  * **应用层后门替换**：针对开发者群体精准检测 `Ledger Live` 与 `Trezor Suite`，执行正版卸载与木马化仿冒客户端覆盖安装。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [金融行业网络安全监测月报(202603) - 360 Netlab Blog](https://blog.netlab.360.com/jin-rong-xing-ye-wang-luo-an-quan-jian-ce-yue-bao-202603)
  * 月报内引关联专题一手链接：[Zimperium - PixRevolution: The Agent-Operated Android Trojan Hijacking Brazil's PIX Payments in Real-Time](https://zimperium.com/blog/pixrevolution-the-agent-operated-android-trojan-hijacking-brazils-pix-payments-in-real-time) · [腾讯安全威胁情报 / 科恩实验室 - Vibe Coding 供应链投毒分析](https://mp.weixin.qq.com/s?__biz=MzI5ODk3OTM1Ng==&mid=2247511496&idx=1&sn=62f573b1b87cbe92708cebbc20891236)
