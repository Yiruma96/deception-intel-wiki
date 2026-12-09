# [APT] Lazarus组织NukeSped后门借职场猎头假Offer与木马化加密应用诱导手动绕过Gatekeeper提权驻留案

* **攻击类型**：APT 社会工程学诱导与供应链投毒（假冒职场招聘/技术评估、木马化加密货币应用及恶意 npm 依赖投毒，诱导绕过 macOS Gatekeeper 或 `sudo` 提权驻留）
* **活跃时间与地区**：2022 年前后起持续活跃，近期延伸至 Axios npm 供应链投毒事件 · 全球范围（源自朝鲜 DPRK / Lazarus Group，目标主要为开发人员、科技及区块链/加密货币从业者；原文未披露具体感染数量或涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：NukeSped（C++ 与 Python 模块化 macOS 后门框架）
  * **诱骗载体与供应链投毒包**：木马化加密货币应用（trojanized cryptocurrency applications）、假冒高薪职位技术评估软件、`axios@1.14.1`、`axios@0.30.4`、预埋恶意依赖 `plain-crypto-js@4.2.1`（伪装为合法 `crypto-js` 并指向真实 `brix/crypto-js` GitHub 仓库）、释放脚本 `setup.js`
  * **落盘路径与伪装名称**：`/tmp/6202033`（AppleScript 载荷）、`/Library/Caches/com.apple.act.mond`（仿冒 Apple 反向 DNS 守护进程命名）、`.FlashUpdateCheck`（点前缀隐藏文件）、`~/Library/WifiPreference/`、`~/Library/LaunchAgents/` 与 `/Library/LaunchAgents/`（`.plist` 持久化项）
  * **C2 与伪装通信特征**：`sfrclak.com:8000`；跨平台二阶段载荷（macOS / Windows / Linux）使用 POST 请求体标识 `packages.npm.org/product0`、`product1`、`product2` 伪装为正常 npm 仓库流量

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（社交工程假职位邀约 / 供应链依赖投毒）

* **行为序列与强迫交互**：
  1. **社会工程渠道投递**：攻击者在职场社交平台向目标人员发送虚假高薪工作邀约（fake job offers on professional networking sites）或通过社交沟通渠道发送未经请求的技术评估/测试软件（unsolicited technical assessments or software），亦在过往行动中直接投递木马化的加密货币应用。
  2. **npm 供应链协同投毒（Axios 攻击变体）**：攻击者劫持维护者账号，在发布被投毒的 `axios@1.14.1` 与 `axios@0.30.4` 版本前 18 小时，预先上架恶意依赖包 `plain-crypto-js@4.2.1`；该包复用合法 `crypto-js` 的包描述并指向真实的 `brix/crypto-js` GitHub 仓库，诱使开发者在正常升级或安装依赖时拉取恶意包。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者在职场社交平台以高薪招聘机会为由发送虚假工作邀约（"fake job offers on professional networking sites"），或通过社交渠道投递未经请求的技术评估程序与木马化加密货币应用。
> * 在 Axios 供应链事件中，恶意包 `plain-crypto-js@4.2.1` 冒充合法加密库 `crypto-js`，使用完全一致的描述文案并链接至真实的 `brix/crypto-js` GitHub 仓库，以规避开发者核查。

#### 阶段 2：诱导下载、绕过 Gatekeeper 与触发执行

* **行为序列与强迫交互**：
  1. **手动绕过安全拦截或 `sudo` 执行**：针对通过社交渠道落地的未公证二进制文件，受害者在系统拦截下手动绕过 macOS Gatekeeper 校验，或在 `/tmp/` 目录下通过 `sudo` 提权直接执行载荷（系统日志中留存 Gatekeeper 绕过及 `/tmp/` 下 `sudo` 执行记录）。
  2. **安装钩子自动触发（供应链路径）**：当开发者在终端执行 `npm install` 安装被投毒的 Axios 版本时，`plain-crypto-js@4.2.1` 的 `postinstall` 钩子自动触发执行 RAT 释放脚本 `setup.js`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：隐蔽落盘、持久化驻留与痕迹销毁

* **行为序列与强迫交互**：
  1. **释放 AppleScript 与伪装系统进程**：在 Axios 攻击链中，macOS 载荷通过写入 `/tmp/6202033` 的 AppleScript 发起执行，连接 C2 服务器 `sfrclak.com:8000` 下载二阶段二进制文件并保存至 `/Library/Caches/com.apple.act.mond`，借用 Apple 反向 DNS 系统缓存命名混淆视听。
  2. **提权赋权与 LaunchAgent 驻留**：恶意程序对下载载荷执行 `chmod 770` 赋予执行权限并通过 `/bin/zsh` 启动；同时在 `~/Library/LaunchAgents/` 或 `/Library/LaunchAgents/` 写入包含 `RunAtLoad` 键的 `.plist` 文件实现开机自启，并将部分组件以 `.FlashUpdateCheck` 等点前缀命名隐藏于 `~/Library/WifiPreference/` 等路径（macOS Finder 默认不显示）。
  3. **主动销毁安装痕迹**：`setup.js` 在载荷投递完成后立即自我删除，移除恶意 `package.json` 并替换为伪造的干净存根（版本号回写为 `4.2.0` 而非 `4.2.1`），导致 `npm list` 等常规核查命令无法发现异常。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：后台常驻远控与敏感凭据窃密

* **行为序列与强迫交互**：
  1. **无关联可见窗口后台运行**：`node`、`python` 或 `osascript` 等进程在无对应前台应用窗口的情况下持续后台运行。
  2. **C2 回连与远程 Shell 控制**：后门向 `sfrclak.com:8000` 等远控端发送带伪装标识（macOS 端 POST 数据体含 `packages.npm.org/product0`）的信标流量，通过 `/bin/zsh` 等原生工具执行任意远程 Shell 命令及追加载荷下发。
  3. **全盘凭据与加密资产窃取**：系统性提取受害主机上的浏览器 Cookie、已保存密码以及加密货币钱包私钥。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键路径、系统日志与驻留特征**：
  * **持久化路径**：`~/Library/LaunchAgents/*.plist`、`/Library/LaunchAgents/*.plist`（启用 `RunAtLoad` 自启键）。
  * **隐藏文件与伪装命名**：
    * `/tmp/6202033`（AppleScript 临时投放载体）
    * `/Library/Caches/com.apple.act.mond`（仿冒 Apple 反向 DNS 守护进程）
    * `~/Library/WifiPreference/` 与点前缀隐藏文件 `.FlashUpdateCheck`
  * **核心取证与日志信号**：系统日志记录 macOS Gatekeeper 绕过事件及从 `/tmp/` 目录使用 `sudo` 执行二进制的行为；后台出现无对应打开应用的持久 `node`、`python` 或 `osascript` 进程。
* **供应链投毒与反取证逻辑（Axios 事件）**：
  * 投毒入口：`axios@1.14.1`、`axios@0.30.4` 引入预埋包 `plain-crypto-js@4.2.1`，利用 `package.json` 中的 `postinstall` 钩子在 `npm install` 时执行 `setup.js`。
  * 载荷执行与清理：对下载的二进制执行 `chmod 770` 后由 `/bin/zsh` 启动；`setup.js` 随即删除自身并重写 `package.json` 为无害的 `4.2.0` 存根以欺骗 `npm list`。
  * 跨平台 C2 流量伪装：macOS、Windows、Linux 二阶段载荷分别在发往 `sfrclak.com:8000` 的 POST 请求体中携带 `packages.npm.org/product0`、`product1`、`product2` 伪装正常 npm 流量。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [NukeSped macOS Backdoor Social Engineering and Gatekeeper Bypass Technical Breakdown](https://www.iru.com/threats/nukesped)
